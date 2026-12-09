#!/usr/bin/env python3
"""Full diagnostic report for the Android 11 TV port, focused on video playback.

One run, one archive. Read-only, standard library only.

    adb connect <TV_IP>:5555
    python tv_report.py <TV_IP>:5555

What it does:
  1. Static snapshot: build, partitions, eMMC, memory, thermal, media stack, packages, logs.
  2. Codec audit: full decoder list with hardware flags and ranks, OMX HAL state,
     vendor codec XMLs, keylayouts and Bluetooth input devices, plus the HAL -> VD
     chain reconstructed from logcat and kernel log (published components, codec mask,
     refused indexes, hashkey/TEE state).
  3. Playback probe: records 90 s while the failing video plays and answers why the
     decoder is hardware or software (HAL process, /dev/mma denials, frame gaps).

Options:
    --playback N   seconds of playback recording (default 90, 0 disables)
    --remote       also record the remote buttons (45 s)
    --after-boot   reboot first, then collect: logcat keeps the boot-time HAL messages
    --quick        skip the heaviest static commands
    --full         also pull kernel log, VD driver nodes and HAL/MI3/utopia strings
    --auto         no Enter prompts (5 s pauses)
    --no-redact    keep MAC/IP/SSID values

Output: TV_Report_<date>/{raw,playback,remote}/, report.txt and TV_Report_<date>.zip
"""
import re
import shutil
import subprocess
import sys
import threading
import time
import zipfile
from datetime import datetime
from pathlib import Path

ADB = shutil.which("adb")
if not ADB:
    sys.exit("adb not found in PATH. Install Android SDK Platform Tools and reopen the terminal.")

ROOT_ONLY = {
    "part_sizes", "emmc_stats", "dmesg", "dropbox", "anr", "tombstones", "pstore",
    "recovery_logs", "hid_devices", "omx_state", "codec_hal_check",
    "kernel_cmdline", "kmsg", "vdec_nodes", "dma_heap", "modules", "dmesg_errors",
    "codec_libs", "hal_live",
}

COMMANDS = [
    # identity
    ("props", "getprop"),
    ("cmdline", "cat /proc/cmdline"),
    ("uname", "uname -a"),
    ("build_info", "getprop ro.build.fingerprint; getprop ro.build.version.release; "
                   "getprop ro.build.version.incremental; getprop ro.product.model; "
                   "getprop ro.product.device; getprop ro.boot.hardware_version"),
    ("boot_state", "getprop sys.boot_completed; getprop ro.boot.bootreason; date"),
    # storage
    ("partitions", "cat /proc/partitions"),
    ("part_sizes", "for p in /dev/block/by-name/*; do n=${p##*/}; d=$(readlink -f $p); b=${d##*/}; "
                   "s=$(cat /sys/class/block/$b/size 2>/dev/null); echo \"$n $b $((s*512))\"; done"),
    ("mounts", "cat /proc/mounts; df -h"),
    ("emmc_attrs", "for f in name manfid date life_time pre_eol_info; do echo -n \"$f: \"; "
                   "cat /sys/block/mmcblk0/device/$f 2>/dev/null; done"),
    ("emmc_stats", "cat /sys/block/mmcblk0/stat; cat /sys/kernel/debug/mmc0/ios 2>/dev/null"),
    # time / port
    ("time_settings", "settings get global auto_time; settings get global auto_time_zone; "
                      "settings get global time_zone; getprop persist.sys.timezone; date"),
    ("nino_pkg", "dumpsys package org.nino.home | grep -E "
                 "'versionName|versionCode|codePath|lastUpdateTime'"),
    ("tzfix_state", "getprop | grep -i tzfix; logcat -d -b all | grep -i -E 'TzFix|tzfix' | tail -20"),
    # root
    ("su_check", "id; command -v su; ls -l /sbin/su 2>/dev/null; /sbin/su -c id 2>&1; true"),
    ("magisk", "ls -l /sbin/magisk 2>/dev/null; /sbin/magisk -v 2>&1; ls /data/adb/modules 2>/dev/null"),
    # load
    ("ps", "ps -A"),
    ("top_threads", "top -b -n 1 -H -m 25"),
    ("cpuinfo", "dumpsys cpuinfo | head -40"),
    ("meminfo", "cat /proc/meminfo; dumpsys meminfo | head -60"),
    ("loadavg", "cat /proc/loadavg; cat /proc/uptime"),
    ("thermal", "for z in /sys/class/thermal/thermal_zone*/temp; do echo -n \"$z \"; cat $z 2>/dev/null; done; "
                "dumpsys thermalservice 2>/dev/null | head -40"),
    # video: HAL, codecs, vendor configs
    ("omx_state", "getprop init.svc.vendor.media.omx; getprop ro.boottime.vendor.media.omx; "
                  "ps -A -o PID,USER,NAME,ARGS | grep -i -E 'omx|media.codec'"),
    ("codec_hal_check", "ls -lZ /vendor/bin/hw/*omx* 2>/dev/null; "
                        "ls -lZ /vendor/etc/init/*omx* 2>/dev/null; "
                        "ls -lZ /vendor/etc/media_codecs*.xml 2>/dev/null; "
                        "ls -lZ /vendor/usr/keylayout/ 2>/dev/null | head -20"),
    ("omx_init", "getprop init.svc.nino_codec_refresh; getprop init.svc.nino_media_refresh; "
                 "getprop init.svc.vendor.media.omx; cat /vendor/etc/init/init.nino_omx.rc 2>/dev/null; "
                 "ls -lZ /vendor/etc/init/init.nino_omx.rc 2>/dev/null"),
    ("media_player_list", "dumpsys media.player"),
    ("media_codec", "dumpsys media.codec 2>/dev/null | head -40"),
    ("codec_props", "getprop | grep -i -E 'codec|decoder|omx|c2\\.|vdec|media.codec'"),
    ("codec_xml", "for f in /vendor/etc/media_codecs*.xml /system/etc/media_codecs*.xml; do "
                  "echo \"== $f\"; cat $f; done"),
    ("codec_libs", "for f in /vendor/lib/libOMX.MStar.so /vendor/lib/libmi3.so /vendor/lib/libutopia.so "
                   "/vendor/lib/libhashkey_ca.so /vendor/lib64/libOMX.MStar.so /vendor/bin/hw/*media.omx*; do "
                   "[ -f \"$f\" ] || continue; echo \"== $f\"; ls -lZ \"$f\"; sha256sum \"$f\" 2>/dev/null; "
                   "strings -a \"$f\" | grep -E '^OMX\\.MS\\.|^video_decoder\\.|hashkey|Hashkey|Not Support vdec' "
                   "| sort -u | head -120; done"),
    ("hal_live", "dmesg 2>/dev/null | tail -600 | grep -i -E 'vdec|codec|MI_|mstar' ; "
                 "logcat -d -b all | grep -E 'MS_OMX_CORE|OMX_WRAPPER_MI3|MSTAR_VDEC|Component List' | tail -120"),
    # display
    ("display", "wm size; wm density; dumpsys display | head -100"),
    ("surfaceflinger", "dumpsys SurfaceFlinger | head -60"),
    ("sf_list", "dumpsys SurfaceFlinger --list"),
    ("hdmi", "getprop | grep -i -E 'hdmi|hdr|panel|dolby'"),
    # input and bluetooth
    ("input_devices", "cat /proc/bus/input/devices"),
    ("getevent_pl", "getevent -pl"),
    ("dumpsys_input", "dumpsys input"),
    ("keylayouts", "ls -l /vendor/usr/keylayout /system/usr/keylayout 2>/dev/null | head -40"),
    ("hid_devices", "ls -l /sys/bus/hid/devices 2>/dev/null; for d in /sys/bus/hid/devices/*; do "
                    "echo \"== $d\"; cat $d/uevent 2>/dev/null; done"),
    ("bluetooth", "dumpsys bluetooth_manager | head -60"),
    # network, packages
    ("network", "ip addr; ip route"),
    ("wifi_state", "dumpsys wifi | head -30; settings get global wifi_on"),
    ("packages_third", "pm list packages -3"),
    ("home_app", "cmd package resolve-activity --brief -a android.intent.action.MAIN "
                 "-c android.intent.category.HOME"),
    ("settings_global", "settings list global"),
    # kernel and drivers: what the VD reports to the HAL
    ("kernel_cmdline", "cat /proc/cmdline; tr '\\0' '\\n' < /proc/device-tree/chosen/bootargs 2>/dev/null; "
                       "for f in /proc/device-tree/*/mi_platform_id /proc/device-tree/*/hardware_version; do "
                       "echo -n \"$f \"; tr '\\0' ' ' < $f; echo; done; true"),
    ("kmsg", "cat /proc/kmsg 2>/dev/null | head -c 200000; dmesg 2>/dev/null; true"),
    ("dmesg_errors", "dmesg 2>/dev/null | grep -i -E 'vdec|codec|hashkey|tee|optee|vdecomx|mma|MI_|mstar|error|fail' "
                     "| head -400; true"),
    ("vdec_nodes", "ls -lZ /dev/vdecomx /dev/mma /dev/mik 2>&1; ls /sys/module | grep -i -E 'vd|mi|mdrv|mik' | head -40; "
                   "for f in /sys/module/mik/parameters/*; do echo -n \"$f=\"; cat $f 2>/dev/null; done; true"),
    ("dma_heap", "ls -l /dev/dma_heap 2>/dev/null; for f in /proc/mi_modules/mi_vdec/*/info /proc/mi_modules/*/info; do "
                 "echo \"== $f\"; head -60 $f 2>/dev/null; done; true"),
    ("modules", "cat /proc/modules 2>/dev/null; lsmod 2>/dev/null; true"),
    # logs
    ("dmesg", "dmesg"),
    ("logcat", "logcat -b all -d -v threadtime"),
    ("logcat_crash", "logcat -b crash -d"),
    ("dropbox", "dumpsys dropbox --print"),
    ("anr", "ls -l /data/anr 2>/dev/null; for f in /data/anr/*; do echo \"== $f\"; tail -200 $f; done; true"),
    ("tombstones", "ls -l /data/tombstones 2>/dev/null | tail -10"),
    ("pstore", "ls -l /sys/fs/pstore 2>/dev/null; for f in /sys/fs/pstore/*; do echo \"== $f\"; "
               "head -80 $f; done; true"),
]

FULL_ONLY = {"kmsg", "codec_libs", "hal_live", "modules", "dma_heap", "kernel_cmdline", "vdec_nodes"}
HEAVY = {"codec_xml", "logcat", "ps", "getevent_pl", "dumpsys_input",
         "kmsg", "dmesg_errors", "codec_libs", "hal_live", "modules"}

MAC = re.compile(r"\b([0-9a-fA-F]{2}[:.-]){5}[0-9a-fA-F]{2}\b")
IPV4 = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
IPV6 = re.compile(r"\b(?:[0-9a-fA-F]{1,4}:){3,7}[0-9a-fA-F]{1,4}\b")
EMAIL = re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[A-Za-z]{2,})+\b")
SERIAL_PROPS = re.compile(r"(ro\.serialno|ro\.boot\.serialno|net\.hostname|ro\.boot\.mac)[=: ]+(\S+)")
SSID = re.compile(r'(SSID[=: ]+"?)([^",\n]+)')

CODEC_HINTS = re.compile(r"(allocate\(|makeComponentInstance|OMXClient|ACodec|CCodec|Codec2Client|"
                         r"OMX\.MS|OMXMaster|starboard_media|ExoPlayer|/dev/mma|mstar_mma|"
                         r"MS_OMX_CORE|OMX_WRAPPER|MSTAR_VDEC|MS_OMX_Plugin|Component List|"
                         r"hashkey|Hashkey|HashKey|MI_VIDEO|mi_video|vdec|VDEC|VdecOpen|"
                         r"GetFullDecodeCaps|CheckIpHashKey|ioctl_wrapper|MtkTvFApi)", re.I)


def redact(text):
    text = MAC.sub("02:00:00:00:00:00", text)
    text = IPV4.sub("0.0.0.0", text)
    text = IPV6.sub("::", text)
    text = EMAIL.sub("user@example.invalid", text)
    text = SERIAL_PROPS.sub(r"\1=<redacted>", text)
    text = SSID.sub(r'\1"<redacted>"', text)
    return text


def run(args, timeout=180):
    try:
        p = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout)
        return p.returncode, p.stdout.decode("utf-8", "replace")
    except subprocess.TimeoutExpired:
        return 124, "TIMEOUT after %ss" % timeout


def adb(serial, *args, timeout=180):
    return run([ADB] + (["-s", serial] if serial else []) + list(args), timeout)


def su_missing(out):
    head = out[:400]
    return "su: inaccessible" in head or "su: not found" in head or "No such file or directory" in head


def shell(serial, cmd, root=False, timeout=180):
    quoted = "'" + cmd.replace("'", "'\\''") + "'"
    if root:
        rc, out = adb(serial, "shell", "/sbin/su -c " + quoted, timeout=timeout)
        if not su_missing(out):
            return rc, out
        rc, out = adb(serial, "shell", "su -c " + quoted, timeout=timeout)
        if not su_missing(out):
            return rc, out
    return adb(serial, "shell", cmd, timeout=timeout)


def pause(auto, message, seconds=5):
    if auto or not sys.stdin.isatty():
        print("  ... %s (старт через %d с)" % (message, seconds), flush=True)
        time.sleep(seconds)
    else:
        input("  %s — нажмите Enter... " % message)


def parse_codec_list(text):
    """Return {mime: [{name, hw, vendor, rank}]} from dumpsys media.player."""
    out = {}
    mime = None
    cur = None
    for line in text.splitlines():
        m = re.match(r"Media type '([^']+)'", line.strip())
        if m:
            mime = m.group(1)
            continue
        m = re.match(r'(Decoder|Encoder) "([^"]+)" supports', line.strip())
        if m and mime:
            cur = {"name": m.group(2), "enc": m.group(1) == "Encoder", "hw": 0, "vendor": 0, "rank": None}
            out.setdefault(mime, []).append(cur)
            continue
        if cur is not None:
            s = line.strip()
            num = re.search(r"-?\d+", s.split(":", 1)[1]) if ":" in s else None
            if s.startswith("hw-accelerated:") and num:
                cur["hw"] = int(num.group(0))
            elif s.startswith("vendor:") and num:
                cur["vendor"] = int(num.group(0))
            elif s.startswith("rank:") and num:
                cur["rank"] = int(num.group(0))
            elif s.startswith("owner:"):
                cur["owner"] = s.split(":", 1)[1].strip().strip('"')
    return out


def layer_frames(serial, layer):
    _, text = adb(serial, "shell", 'dumpsys SurfaceFlinger --latency "%s"' % layer.replace('"', '\\"'))
    return len(parse_latency(text))


def pick_layer(serial, focus_hint):
    """Pick the layer that is actually producing frames (the video surface, not its background)."""
    _, out = adb(serial, "shell", "dumpsys SurfaceFlinger --list")
    layers = [l.strip() for l in out.splitlines() if l.strip()]
    if not layers:
        return "", layers
    candidates = [l for l in layers if "SurfaceView" in l] or layers
    if focus_hint:
        preferred = [l for l in candidates if focus_hint in l]
        if preferred:
            candidates = preferred + [l for l in candidates if l not in preferred]
    best, best_frames = candidates[0], -1
    for l in candidates[:4]:
        n = layer_frames(serial, l)
        if n > best_frames:
            best, best_frames = l, n
    return best, layers


def parse_latency(text):
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    if not lines:
        return []
    frames = []
    for line in lines[1:]:
        parts = line.split()
        if len(parts) == 3:
            try:
                _, b, _ = (int(x) for x in parts)
            except ValueError:
                continue
            if b > 0:
                frames.append(b)
    return frames


def video_probe(serial, seconds, out_dir, do_redact, auto):
    print("\n=== видео ===")
    _, focus0 = adb(serial, "shell", "dumpsys window | grep -m1 mCurrentFocus")
    pkg = ""
    m = re.search(r"u0 ([\w.]+)/", focus0)
    if m:
        pkg = m.group(1)
    print("  сейчас на экране: %s" % (pkg or "неизвестно"))
    print("  откройте видео, на котором фризит (YouTube 1080p / TiViMate) и не трогайте пульт.")
    shell(serial, "logcat -b all -c 2>/dev/null; logcat -c 2>/dev/null", root=True)
    start_ts = datetime.now().strftime("%m-%d %H:%M:%S")
    pause(auto, "стартуем запись %d с" % seconds)

    layer, layers = pick_layer(serial, pkg)
    print("  слой: %s" % (layer or "нет"))

    rows, latency = [], []
    start = time.time()
    tick = 0
    while time.time() - start < seconds:
        ts = datetime.now().strftime("%H:%M:%S")
        _, la = adb(serial, "shell", "cat /proc/loadavg")
        _, mem = adb(serial, "shell", "grep -E 'MemAvailable' /proc/meminfo")
        _, foc = adb(serial, "shell", "dumpsys window | grep -m1 mCurrentFocus")
        focus_line = foc.strip().splitlines()[0][:120] if foc.strip() else ""
        avail = re.search(r"MemAvailable:\s+(\d+)", mem)
        row = {"time": ts, "load": la.split()[0] if la.strip() else "",
               "mem_available_kb": avail.group(1) if avail else "", "focus": focus_line, "layer": layer}
        if tick % 5 == 0 and layer:
            _, text = adb(serial, "shell",
                          'dumpsys SurfaceFlinger --latency "%s"' % layer.replace('"', '\\"'))
            latency.append("### %s\n%s" % (ts, text))
            frames = parse_latency(text)
            row["frames"] = len(frames)
            if len(frames) > 1:
                gaps = [(frames[i + 1] - frames[i]) / 1e6 for i in range(len(frames) - 1)]
                gaps = [g for g in gaps if 0 < g < 5000]
                if gaps:
                    row["max_gap_ms"] = round(max(gaps), 1)
                    row["avg_gap_ms"] = round(sum(gaps) / len(gaps), 1)
        rows.append(row)
        tick += 1
        time.sleep(2)

    pb = out_dir / "playback"
    pb.mkdir(exist_ok=True)
    import csv
    with open(pb / "timeline.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=sorted({k for r in rows for k in r}))
        w.writeheader()
        w.writerows(rows)
    (pb / "sf_latency.txt").write_text("\n\n".join(latency), encoding="utf-8")

    _, log = adb(serial, "shell", "logcat -d -b all -v brief", timeout=240)
    hits = []
    for l in log.splitlines():
        m = re.match(r"(\d\d-\d\d \d\d:\d\d:\d\d)", l)
        if m and m.group(1) < start_ts:
            continue
        if CODEC_HINTS.search(l):
            hits.append(l)
    text = "\n".join(hits)
    if do_redact:
        text = redact(text)
    (pb / "codec_log.txt").write_text(text, encoding="utf-8")

    # what the app actually asked for
    allocs = {}
    for m in re.finditer(r"allocate\(([^)]+)\)", text):
        allocs[m.group(1)] = allocs.get(m.group(1), 0) + 1
    hal, inproc = [], []
    for m in re.finditer(r"makeComponentInstance\(([^)]+)\)\s*(in android\.hardwar\w* process)?", text):
        (hal if m.group(2) else inproc).append(m.group(1))
    mma = [l for l in text.splitlines() if "mma" in l.lower() and "denied" in l.lower()]

    gaps = [r["max_gap_ms"] for r in rows if "max_gap_ms" in r]
    verdict = []
    if hal and not inproc:
        verdict.append("видео идёт через аппаратный декодер в HAL: " + ", ".join(sorted(set(hal))))
    elif hal and inproc:
        verdict.append("смешанно: HAL " + ", ".join(sorted(set(hal))) + " / в процессе " + ", ".join(sorted(set(inproc))))
    if allocs:
        verdict.append("создавались кодеки: " + ", ".join("%s ×%d" % (k, v) for k, v in sorted(allocs.items())))
    if inproc and not hal:
        verdict.append("OMX поднимается внутри процесса приложения: " + ", ".join(sorted(set(inproc))))
    if mma and inproc and not hal:
        verdict.append("SELinux блокирует /dev/mma (%d строк) — аппаратный путь недоступен, только софт" % len(mma))
    if gaps:
        verdict.append("макс. пауза между кадрами: %s мс" % max(gaps))
    if not hal and not allocs:
        verdict.append("кодеков не видно: видео не перезапускали во время записи")
    print("  " + ("; ".join(verdict) if verdict else "кодеков в логе не видно"))
    return {"rows": rows, "allocs": allocs, "hal": sorted(set(hal)), "inproc": sorted(set(inproc)),
            "mma": len(mma), "gaps": gaps, "layer": layer}


def remote_probe(serial, seconds, out_dir, do_redact, auto):
    print("\n=== пульт ===")
    pause(auto, "нажимайте кнопки по подсказкам (%d с)" % seconds)
    proc = subprocess.Popen([ADB, "-s", serial, "shell", "getevent -lt"],
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    chunks = []

    def reader():
        for line in proc.stdout:
            chunks.append(line.decode("utf-8", "replace"))

    t = threading.Thread(target=reader, daemon=True)
    t.start()
    buttons = ["ВВЕРХ", "ВНИЗ", "ВЛЕВО", "ВПРАВО", "ОК", "НАЗАД", "ДОМОЙ", "МЕНЮ",
               "ГРОМКОСТЬ +", "ГРОМКОСТЬ −"]
    per = max(2, seconds // len(buttons))
    for i, b in enumerate(buttons):
        print("  [%d/%d] %s" % (i + 1, len(buttons), b), flush=True)
        time.sleep(per)
    proc.terminate()
    try:
        proc.wait(timeout=5)
    except subprocess.TimeoutExpired:
        proc.kill()
    t.join(timeout=3)
    cap = "".join(chunks)
    if do_redact:
        cap = redact(cap)
    rd = out_dir / "remote"
    rd.mkdir(exist_ok=True)
    (rd / "getevent_capture.txt").write_text(cap, encoding="utf-8")
    return cap


def reboot_and_wait(serial, extra):
    print("  перезагружаю ТВ и жду загрузку...", flush=True)
    adb(serial, "reboot")
    time.sleep(15)
    deadline = time.time() + 300
    while time.time() < deadline:
        if ":" in serial:
            run([ADB, "connect", serial], timeout=30)
        rc, out = adb(serial, "shell", "getprop sys.boot_completed", timeout=20)
        if out.strip() == "1":
            break
        time.sleep(5)
    print("  система загрузилась, жду %d с до перезапуска кодеков" % extra, flush=True)
    time.sleep(extra)


VDEC_CODE = re.compile(r"(MS_OMX_CORE|OMX_WRAPPER_MI3|MSTAR_VDEC|Component List|hashkey|MI_VIDEO|"
                       r"vdec|VdecOpen|GetFullDecodeCaps|CheckIpHashKey)", re.I)


def codec_chain(raw):
    """Reconstruct the HAL -> VD chain from logcat and dmesg: which components were published,
    what mask the kernel returned and why the rest were rejected."""
    logcat = read_text(raw / "logcat.txt")
    kernel = read_text(raw / "kmsg.txt") + read_text(raw / "dmesg_errors.txt")
    lines = logcat.splitlines() + kernel.splitlines()
    out = {"list": [], "refused": [], "mask": None, "hashkey": [], "errors": []}
    for l in lines:
        if l.lstrip().startswith("$ ") or "(rc=" in l:
            continue
        if "MS OMX Component List Begin" in l:
            out["list"] = []
            out["_in_list"] = True
            continue
        if "MS OMX Component List End" in l:
            out["_in_list"] = False
            continue
        if out.get("_in_list"):
            m = re.search(r"\[(\d+)\](\w+):([A-Za-z0-9._]+):", l)
            if m:
                out["list"].append((m.group(2), m.group(3)))
            continue
        m = re.search(r"Codec\[(\d+)\] not support, 0x([0-9a-fA-F]+)", l)
        if m:
            out["refused"].append((int(m.group(1)), int(m.group(2), 16)))
        m = re.search(r"(?:mask|Mask)\D{0,12}(0x[0-9a-fA-F]+)", l)
        if m and out["mask"] is None:
            out["mask"] = m.group(1)
        if re.search(r"hash.?key", l, re.I) and ("fail" in l.lower() or "error" in l.lower()
                                                 or "not init" in l.lower() or "v1.0" in l or "v2.0" in l):
            out["hashkey"].append(l.strip())
        if "Codec[" in l and "not support" in l:
            continue
        if "CCodecConfig" in l or "BAD_INDEX" in l:
            continue
        if re.search(r"(vdec|codec|hashkey).{0,60}(error|fail|unsupport|not support|not init)", l, re.I) \
                and "libminijail" not in l and "chatty" not in l:
            out["errors"].append(l.strip())
    out.pop("_in_list", None)
    if out["refused"]:
        counts = {}
        for _, v in out["refused"]:
            counts[v] = counts.get(v, 0) + 1
        mask = max(counts, key=counts.get)
        out["mask"] = "0x%x" % mask
        out["mask_bits"] = [i for i in range(32) if mask >> i & 1]
    return out


def read_text(path):
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def main():
    argv = [a for a in sys.argv[1:] if not a.startswith("--")]
    serial = argv[0] if argv else ""
    playback = int(sys.argv[sys.argv.index("--playback") + 1]) if "--playback" in sys.argv else 90
    remote_seconds = int(sys.argv[sys.argv.index("--remote-seconds") + 1]) \
        if "--remote-seconds" in sys.argv else 45
    do_remote = "--remote" in sys.argv
    do_redact = "--no-redact" not in sys.argv
    quick = "--quick" in sys.argv
    auto = "--auto" in sys.argv

    if not serial:
        _, out = run([ADB, "devices"])
        devs = [l.split()[0] for l in out.splitlines()[1:] if l.strip().endswith("\tdevice")
            and not l.split()[0].startswith("0.0.0.0:")]
        if not devs:
            sys.exit("No device in 'adb devices'. Run: adb connect <TV_IP>:5555")
        serial = devs[0]
    print("device:", serial)

    full = "--full" in sys.argv

    if "--after-boot" in sys.argv:
        reboot_and_wait(serial, 40)

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_dir = Path("TV_Report_%s" % stamp)
    raw = out_dir / "raw"
    raw.mkdir(parents=True, exist_ok=True)

    if full:
        libdir = raw / "libs"
        libdir.mkdir(exist_ok=True)
        for remote in ("/vendor/lib/libOMX.MStar.so", "/vendor/lib/libmi3.so",
                       "/vendor/lib/libhashkey_ca.so"):
            dest = libdir / Path(remote).name
            rc, out = adb(serial, "pull", remote, str(dest), timeout=120)
            print("  %-28s rc=%s" % ("pull " + Path(remote).name, rc), flush=True)

    print("\n=== система ===")
    for name, cmd in COMMANDS:
        if quick and name in HEAVY:
            continue
        if not full and name in FULL_ONLY:
            continue
        rc, text = shell(serial, cmd, root=name in ROOT_ONLY, timeout=240)
        if do_redact:
            text = redact(text)
        (raw / ("%s.txt" % name)).write_text("$ %s\n(rc=%s)\n%s" % (cmd, rc, text), encoding="utf-8")
        print("  %-18s rc=%-3s %8d" % (name, rc, len(text)), flush=True)

    codecs = parse_codec_list((raw / "media_player_list.txt").read_text(encoding="utf-8", errors="replace")) \
        if (raw / "media_player_list.txt").exists() else {}
    omx_state = (raw / "omx_state.txt").read_text(encoding="utf-8", errors="replace") \
        if (raw / "omx_state.txt").exists() else ""

    result = video_probe(serial, playback, out_dir, do_redact, auto) if playback else None
    cap = remote_probe(serial, remote_seconds, out_dir, do_redact, auto) if do_remote else ""

    lines = ["Diagnostic report for the Android 11 TV port", "collected: %s" % stamp, ""]
    lines += ["== build", (raw / "build_info.txt").read_text(encoding="utf-8", errors="replace").strip(), ""]
    omx_lines = [l for l in omx_state.splitlines() if "media.codec hw" in l or "media.omx" in l
                 or l.startswith("running") or l.startswith("stopped") or l.strip().isdigit()]
    lines += ["== OMX HAL", "\n".join(omx_lines).strip(), ""]
    omx_init = (raw / "omx_init.txt").read_text(encoding="utf-8", errors="replace") \
        if (raw / "omx_init.txt").exists() else ""
    lines += ["== OMX init script", omx_init.strip(), ""]

    chain = codec_chain(raw)
    omx_ms = sum(1 for mime, decs in codecs.items() for d in decs
                 if not d["enc"] and d["name"].startswith("OMX.MS."))
    lines += ["== video decoders (rank: lower = higher priority)",
              "  hardware OMX.MS decoders: %d" % omx_ms]
    if omx_ms < 5:
        lines.append("  WARNING: HAL did not register the video decoders, apps fall back to software")
        if chain["list"]:
            lines.append("  cause: HAL enumerated only %d components, the video ones were rejected by VD"
                         % len(chain["list"]))
    for mime in ("video/avc", "video/hevc", "video/x-vnd.on2.vp9", "video/av01", "video/x-vnd.on2.vp8"):
        decs = [d for d in codecs.get(mime, []) if not d["enc"]]
        if not decs:
            continue
        lines.append("  %s:" % mime)
        for d in sorted(decs, key=lambda x: (x.get("rank") or 9999)):
            lines.append("    %-28s hw=%s rank=%s" % (d["name"], d.get("hw"), d.get("rank")))
    lines.append("")


    lines += ["== codec chain (HAL -> VD)"]
    if chain["list"]:
        lines.append("  HAL published %d components:" % len(chain["list"]))
        for kind, name in chain["list"]:
            lines.append("    %-6s %s" % (kind, name))
    else:
        lines.append("  HAL component list not found in logcat/kmsg")
    if chain["mask"]:
        bits = chain.get("mask_bits") or []
        lines.append("  VD codec mask: %s (bits %s)" % (chain["mask"], ", ".join(map(str, bits)) or "-"))
    if chain["refused"]:
        idx = sorted({i for i, _ in chain["refused"]})
        lines.append("  refused codec indexes: %s" % ", ".join(map(str, idx)))
    for l in dict.fromkeys(chain["hashkey"])[:5]:
        lines.append("  hashkey: " + l[-160:])
    for l in dict.fromkeys(chain["errors"][:8]):
        lines.append("  kernel: " + l[-160:])
    lines.append("")

    vdec = [l for l in read_text(raw / "vdec_nodes.txt").splitlines() if l.strip()][:12]
    if vdec:
        lines += ["== VD nodes / drivers"] + ["  " + l for l in vdec] + [""]
    if result:
        lines += ["== playback"]
        if result["hal"]:
            lines.append("  hardware via HAL: " + ", ".join(result["hal"]))
        if result["inproc"]:
            lines.append("  OMX in app process: " + ", ".join(result["inproc"]))
        if result["allocs"]:
            lines.append("  codecs created: " + ", ".join("%s x%d" % (k, v) for k, v in result["allocs"].items()))
        lines.append("  /dev/mma denials: %d" % result["mma"])
        if result["gaps"]:
            lines.append("  max frame gap: %.1f ms" % max(result["gaps"]))
        lines.append("  layer: %s" % result["layer"])
        lines.append("")

    if cap:
        lines += ["== remote", "events: %d" % cap.count("0001")]

    (out_dir / "report.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

    zip_path = out_dir.with_suffix(".zip")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(out_dir.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(out_dir))
    print("\nreport:", (out_dir / "report.txt").resolve())
    print("archive:", zip_path.resolve())


if __name__ == "__main__":
    main()
