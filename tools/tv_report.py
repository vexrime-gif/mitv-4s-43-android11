#!/usr/bin/env python3
"""Full diagnostic report for the Android 11 TV port, focused on video playback.

One run, one archive. Python standard library and ADB.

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
    --self-test    run bundled 720p AVC, HEVC and VP9 clips through MediaCodec
    --playback N   seconds of playback recording (default 90, 0 disables)
    --remote       also record the remote buttons (45 s)
    --after-boot   reboot first, then collect: logcat keeps the boot-time HAL messages
    --quick        skip the heaviest static commands
    --full         temporarily push VideoInventory.dex for MediaCodecList and pull kernel log, VD driver nodes and HAL/MI3/utopia strings
    --auto         no Enter prompts (5 s pauses)
    --no-redact    keep MAC/IP/SSID values

Output: TV_Report_<date>/{raw,playback,remote}/, report.txt and TV_Report_<date>.zip
"""
import re
import argparse
import shlex
from collections import Counter
from contextlib import contextmanager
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
                   "s=$(cat /sys/class/block/$b/size 2>/dev/null); [ -n \"$s\" ] && printf '%s %s %s\\n' \"$n\" \"$b\" \"$s\"; done | awk '{printf \"%s %s %.0f\\n\",$1,$2,$3*512}' "),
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
                  "[ -f $f ] || continue; echo \"== $f\"; cat $f; done"),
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
    ("kmsg", "dmesg 2>/dev/null"),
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

EXTRA = {
    "block_map": """
for p in /sys/class/block/*; do
    [ -r "$p/size" ] || continue
    name=${p##*/}
    start=$(cat "$p/start" 2>/dev/null || echo 0)
    sectors=$(cat "$p/size")
    printf '%s start=%s sectors=%s ro=%s bytes=' "$name" "$start" "$sectors" "$(cat "$p/ro")"
    awk '{printf "%.0f\\n",$1*512}' "$p/size"
done
ls -l /dev/block/by-name
if [ -d /dev/block/mapper ]; then ls -l /dev/block/mapper; fi
""",
    "filesystem": "df -k; cat /proc/diskstats; cat /proc/filesystems; cat /proc/swaps",
    "recovery_logs": """for f in /cache/recovery/last_log /cache/recovery/log /cache/recovery/last_install /cache/recovery/last_kmsg; do
        if [ -r "$f" ]; then echo "== $f"; cat "$f"; fi
    done""",
    "kernel_warnings": "dmesg -r",
    "services": "service list; getprop | grep -E 'init.svc|ro.boottime'",
    "buffers": "logcat -b all -g",
    "memory_pressure": "cat /proc/vmstat; for f in /proc/pressure/*; do [ -f $f ] || continue; echo $f; cat $f; done",
    "picture": "settings list global | grep -Ei '^(tv_picture|picture_|hdr_|hdmi_|display_color)'",
    "video_files": "sha256sum /vendor/etc/media_codecs*.xml /apex/com.android.media.swcodec/etc/media_codecs.xml /product/config/PQ_BIN/pq_H10/*.bin /vendor/tvconfig/config/PQ_general/gammatable_H10.ini",
    "hdmi_control": "dumpsys hdmi_control",
    "tv_inputs": "dumpsys tv_input",
    "audio_policy": "dumpsys media.audio_policy",
    "audio_flinger": "dumpsys media.audio_flinger",
    "media_metrics": "dumpsys media.metrics",
    "display_full": "dumpsys display; dumpsys SurfaceFlinger",
    "activity_errors": "dumpsys activity lastanr; dumpsys activity exit-info",
    "webview": "dumpsys webviewupdate",
    "power": "dumpsys power; dumpsys thermalservice",
}
COMMANDS.extend(EXTRA.items())
FULL_ONLY.update(EXTRA)
ROOT_ONLY.update({"cmdline", "emmc_attrs", "input_devices", "filesystem", "memory_pressure", "magisk", "block_map", "kernel_warnings", "video_files", "partitions"})


@contextmanager
def capture_stream(serial, folder, clean):
    """Drain the device ring buffers continuously, including during slow dumpsys calls."""
    stop = threading.Event()
    def record():
        with (folder / "live.log").open("w", encoding="utf-8") as dest:
            while not stop.is_set():
                proc = subprocess.Popen([ADB, "-s", serial, "logcat", "-b", "all", "-v", "threadtime", "-T", "1"],
                                        stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
                def drain():
                    for data in proc.stdout:
                        line = data.decode("utf-8", "replace")
                        dest.write(redact(line) if clean else line)
                worker = threading.Thread(target=drain, daemon=True)
                worker.start()
                while proc.poll() is None and not stop.wait(0.5):
                    dest.flush()
                if proc.poll() is None:
                    proc.terminate()
                    try:
                        proc.wait(timeout=4)
                    except subprocess.TimeoutExpired:
                        proc.kill()
                        proc.wait()
                worker.join()
                if not stop.is_set():
                    dest.write("\n[ADB stream interrupted, retry in 3s]\n")
                    stop.wait(3)
    thread = threading.Thread(target=record, daemon=True)
    thread.start()
    try:
        yield
    finally:
        stop.set()
        thread.join()


def summarize(folder):
    counts = Counter()
    tags = Counter()
    interrupted = False
    with (folder / "warnings-errors.txt").open("w", encoding="utf-8") as dest:
        for path in [folder / "raw/logcat.txt", folder / "live.log", folder / "raw/kernel_warnings.txt",
                     folder / "raw/recovery_logs.txt", folder / "playback/kernel_after.txt"]:
            if not path.exists():
                continue
            dest.write("\n== " + path.name + "\n")
            with path.open(encoding="utf-8", errors="replace") as stream:
                for line in stream:
                    if "[ADB stream interrupted" in line:
                        interrupted = True
                    match = re.search(r"^\d\d-\d\d\s+[\d:.]+\s+\d+\s+\d+\s+([WEFA])\s+([^:]+):", line)
                    if match:
                        level, tag = match.groups()
                        tags[tag.strip()[:60] or "(untagged)"] += 1
                    elif path.name.endswith(".txt") and path.name != "logcat.txt":
                        if not re.search(r"^<[0-4]>|^E:|\b(?:failed|error|warning|panic|denied|timeout|I/O error)\b", line, re.I):
                            continue
                        level = "kernel/recovery"
                    else:
                        continue
                    counts[path.name, level] += 1
                    dest.write(line)
    lines = ["== Warnings and errors by source (snapshots can overlap)"]
    lines.extend(f"  {name} {level}: {n}" for (name, level), n in sorted(counts.items()))
    lines.extend(f"  {name}: {n}" for name, n in tags.most_common(12))
    if interrupted:
        lines.append("  WARNING: gaps in live ADB stream")
    return lines + [""]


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
                         r"GetFullDecodeCaps|CheckIpHashKey|ioctl_wrapper|MtkTvFApi|Load PQ|color-(?:range|standard|transfer))", re.I)


def redact(text):
    text = MAC.sub("02:00:00:00:00:00", text)
    text = IPV4.sub("0.0.0.0", text)
    text = IPV6.sub("::", text)
    text = re.sub(r"android\.hardware\.media\.omx@\d+\.\d+-service[\w.-]*\b", "android.hardware.media.omx-service", text)
    text = EMAIL.sub("user@example.invalid", text)
    text = SERIAL_PROPS.sub(r"\1=<redacted>", text)
    text = SSID.sub(r'\1"<redacted>"', text)
    text = re.sub(r"(?i)\b(?:https?|rtsp|rtmp)://[^\s<>]+", "<url>", text)
    text = re.sub(r"(?im)(\b(?:authorization|cookie|set-cookie|password|access_token|refresh_token|android_id|serialno|serial_number|ro\.boot\.serialno|ro\.serialno|androidboot\.serialno|ssid|ime[i]|device_id)\b[\] \t]*[:=][ \t]*).*", r"\1<redacted>", text)
    text = re.sub(r"(?i)\bBearer +[a-z0-9._~+/=-]+", "Bearer <redacted>", text)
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
    _, text = adb(serial, "shell", 'dumpsys SurfaceFlinger --latency ' + shlex.quote(layer))
    return len(parse_latency(text))


def pick_layer(serial, focus_hint):
    """Pick the layer that is actually producing frames (the video surface, not its background)."""
    _, out = adb(serial, "shell", "dumpsys SurfaceFlinger --list")
    layers = [l.strip() for l in out.splitlines() if l.strip()]
    if not layers:
        return "", layers
    candidates = [l for l in layers if "SurfaceView" in l]
    if not candidates:
        return "", layers
    if focus_hint:
        preferred = [l for l in candidates if focus_hint in l]
        if preferred:
            candidates = preferred
    best, best_frames = "", 0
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


def omx_owners(text, processes):
    codec_pids = set(re.findall(r"^\s*mediacodec\s+(\d+)\s+.*\smedia\.codec\s*$", processes, re.M))
    owners = {}
    for line in text.splitlines():
        match = re.search(r"makeComponentInstance\(([^)]+)\)(.*)", line)
        if not match:
            continue
        name, process = match.groups()
        pid = re.search(r"OMXMaster\s*\(\s*(\d+)\)", line)
        if pid and pid.group(1) in codec_pids:
            owner = "media.codec"
        elif "android.hardware.media.omx" in process:
            owner = "OMX HAL"
        elif "android.hardwar process" in process:
            owner = "android.hardwar (truncated)"
        elif "application process" in process or "app process" in process:
            owner = "app"
        else:
            owner = "unknown process"
        owners.setdefault(owner, set()).add(name)
    return {owner: sorted(names) for owner, names in owners.items()}


def video_probe(serial, seconds, out_dir, do_redact, auto):
    print("\n=== видео ===")
    _, focus0 = adb(serial, "shell", "dumpsys window | grep -m1 mCurrentFocus")
    pkg = ""
    m = re.search(r"u0 ([\w.]+)/", focus0)
    if m:
        pkg = m.group(1)
    print("  сейчас на экране: %s" % (pkg or "неизвестно"))
    print("2. Сейчас откройте проблемное видео с начала в Иви или TizenTube. Выберите 1080p.", flush=True)
    rc, timestamp = adb(serial, "shell", "date '+%m-%d %H:%M:%S.000'")
    start_ts = timestamp.strip()
    if rc or not re.fullmatch(r"\d\d-\d\d \d\d:\d\d:\d\d\.000", start_ts):
        raise RuntimeError("Cannot read TV clock for playback log")
    pause(auto, "Когда пойдёт картинка или проявится ошибка, начните замер на %d с" % seconds)
    print("Идёт запись. Оставьте видео играть без перемотки и пауз.", flush=True)

    _, focus = adb(serial, "shell", "dumpsys window | grep -m1 mCurrentFocus")
    current = re.search(r"u0 ([\w.]+)/", focus)
    layer, layers = pick_layer(serial, current.group(1) if current else pkg)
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
        row = {"time": ts, "load": la.split()[0] if re.match(r"^\s*\d+\.\d+", la) else "",
               "mem_available_kb": avail.group(1) if avail else "", "focus": focus_line, "layer": layer}
        if tick % 5 == 0:
            match = re.search(r"u0 ([\w.]+)/", focus_line)
            if not layer or (match and match.group(1) not in layer):
                layer, _ = pick_layer(serial, match.group(1) if match else "")
            row["layer"] = layer
            print("  Осталось %d с • %s" % (max(0, seconds - (time.time() - start)), layer or "ищу видеослой"), flush=True)
        if do_redact:
            row["focus"], row["layer"] = redact(focus_line), redact(layer)
        if tick % 5 == 0 and layer:
            _, text = adb(serial, "shell",
                          'dumpsys SurfaceFlinger --latency ' + shlex.quote(layer))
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
        time.sleep(max(0, min(2, seconds - (time.time() - start))))

    pb = out_dir / "playback"
    pb.mkdir(exist_ok=True)
    import csv
    with open(pb / "timeline.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=sorted({k for r in rows for k in r}))
        w.writeheader()
        w.writerows(rows)
    latency_text = "\n\n".join(latency)
    (pb / "sf_latency.txt").write_text(redact(latency_text) if do_redact else latency_text, encoding="utf-8")

    rc, log = adb(serial, "shell", f"logcat -d -b all -v brief -T '{start_ts}'", timeout=240)
    if rc:
        print("Playback log unavailable:", rc)
    (pb / "logcat.txt").write_text(redact(log) if do_redact else log, encoding="utf-8")
    text = "\n".join(line for line in log.splitlines() if CODEC_HINTS.search(line))
    if do_redact:
        text = redact(text)
    (pb / "codec_log.txt").write_text(text, encoding="utf-8")

    # what the app actually asked for
    allocs = {}
    for m in re.finditer(r"allocate\(([^)]+)\)", text):
        allocs[m.group(1)] = allocs.get(m.group(1), 0) + 1
    owners = omx_owners(text, read_text(out_dir / "raw" / "ps.txt"))
    mma = [line for line in text.splitlines() if "/dev/mma" in line and "denied" in line.lower()]

    gaps = [r["max_gap_ms"] for r in rows if "max_gap_ms" in r]
    verdict = []
    for owner, names in owners.items():
        verdict.append(owner + ": " + ", ".join(names))
    if allocs:
        verdict.append("создавались кодеки: " + ", ".join("%s ×%d" % (k, v) for k, v in sorted(allocs.items())))
    if mma:
        verdict.append("отказы доступа к /dev/mma: %d" % len(mma))
    if gaps:
        verdict.append("макс. пауза между кадрами: %s мс" % max(gaps))
    if not (owners or allocs):
        verdict.append("в логе нет создания кодеков")
    print("  " + ("; ".join(verdict) if verdict else "кодеков в логе не видно"))
    return {"rows": rows, "allocs": allocs, "owners": owners,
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
    else:
        sys.exit("ТВ не завершил загрузку за 5 минут")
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


def collect_inventory(serial, raw):
    dex = Path(__file__).resolve().parent / "tv/omxprobe/VideoInventory.dex"
    if not dex.is_file():
        print("VideoInventory.dex missing, using dumpsys only")
        return
    remote = "/data/local/tmp/tv-inventory-%d.dex" % time.time_ns()
    try:
        rc, output = adb(serial, "push", str(dex), remote)
        if not rc:
            rc, output = adb(serial, "shell", f"chmod 444 {remote} && CLASSPATH={remote} app_process /system/bin VideoInventory")
        entries = sorted(set(re.findall(r"^video/[\w.+-]+ [\w.-]+$", output, re.M)))
        if rc or not entries:
            print("MediaCodecList unavailable, using dumpsys only", rc)
            return
        (raw / "video_inventory.txt").write_text("\n".join(entries) + "\n", encoding="utf-8")
    finally:
        adb(serial, "shell", "rm -f " + remote)


def video_summary(raw, codecs):
    video = {d["name"] for mime, entries in codecs.items() if mime.startswith("video/")
             for d in entries if not d["enc"]}
    lines = ["== video decoders (rank: lower = higher priority)"]
    inventory = read_text(raw / "video_inventory.txt").splitlines()
    if inventory:
        lines.append("  MediaCodecList (includes secure decoders):")
        lines.extend("    " + entry for entry in inventory)
    if video:
        names = sorted(name for name in video if name.startswith("OMX.MS."))
        lines.append("  OMX.MS video decoders listed: %d" % len(names))
        if not names:
            lines.append("  No OMX.MS video decoder in media.player inventory")
    else:
        lines.append("  Video inventory unavailable in media.player")
    playback = read_text(raw.parent / "playback" / "codec_log.txt")
    running = set(re.findall(r"\[(OMX\.MS\.[\w.]+\.Decoder)\] Now Executing", playback))
    for name in sorted(running):
        lines.append("  Executing during playback: " + name)
    lines.append("== Picture settings (saved values)")
    settings = read_text(raw / "settings_global.txt")
    for key in ("mode", "backlight", "brightness", "contrast", "saturation", "gamma",
                "white_balance11_enable", "white_balance11_gain"):
        value = re.search(r"^picture_" + key + r"=(-?\d+)\s*$", settings, re.M)
        if value:
            lines.append("  " + key + "=" + value.group(1))
    log = read_text(raw / "logcat.txt") + "\n" + playback
    for panel, source in sorted(set(re.findall(r"Load PQ\] Panel index=(\d+), Source index=(\d+)", log))):
        lines.append("  PQ panel=" + panel + " source=" + source)
    for event in ("Parsing Panel ini Gamma Failed", "Write PQ Gamma AutoDownload FAILED"):
        if event in log:
            lines.append("  Observed in logcat: " + event)
    return lines + ["", "== Decoder ranks"]


def decoder_test(serial, raw):
    base = Path(__file__).resolve().parent / "tv/omxprobe"
    samples = {"avc": "libx264.mp4", "hevc": "libx265.mp4", "vp9": "test.webm"}
    files = [base / "DecodeCheck.dex"] + [base / "samples" / f for f in samples.values()]
    if not all(path.is_file() for path in files):
        return ["Missing test files. Extract the entire diagnostics ZIP."]
    remote = "/data/local/tmp/mitv-check-%d" % time.time_ns()
    if adb(serial, "shell", "mkdir " + remote, timeout=10)[0]:
        return ["Cannot create test directory"]
    results = []
    try:
        for path in files:
            if adb(serial, "push", str(path), remote + "/" + path.name, timeout=30)[0]:
                return ["Failed to copy " + path.name]
        for codec, file in samples.items():
            print("  Тест 720p • " + codec.upper(), flush=True)
            cmd = (f"cd {remote} && chmod 444 DecodeCheck.dex && "
                   f"CLASSPATH={remote}/DecodeCheck.dex app_process /system/bin DecodeCheck "
                   f"{file} auto {file} c2.android.{codec}.decoder")
            rc, text = adb(serial, "shell", cmd, timeout=45)
            (raw / ("test_" + codec + ".txt")).write_text(redact(text), encoding="utf-8")
            for name in ("auto", f"c2.android.{codec}.decoder"):
                found = re.search(r"^" + re.escape(name) + r" -> ([\w.-]+) frames=(\d+) elapsed_ms=(\d+)", text, re.M)
                if found:
                    decoder, frames, elapsed = found.groups()
                    status = "OK" if frames == "50" else "INCOMPLETE"
                    results.append(f"{codec} {name}: {decoder} {frames}/50 frames {elapsed} ms {status}")
                else:
                    results.append(f"{codec} {name}: no completed decode (see test_{codec}.txt, rc={rc})")
    finally:
        names = " ".join(remote + "/" + path.name for path in files)
        if adb(serial, "shell", f"rm -f {names}; rmdir {remote}", timeout=10)[0]:
            print("Проверьте удаление тестовых файлов в " + remote)
    return results


def main():
    parser = argparse.ArgumentParser(description="Mi TV • диагностика Android 9/11")
    parser.add_argument("serial", nargs="?", help="ADB ID или IP:5555")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--full", action="store_true", help="полный отчёт с MediaCodecList и логами")
    modes.add_argument("--quick", action="store_true", help="облегчённый снимок")
    parser.add_argument("--playback", type=int, default=90, help="секунд видео, 0 для пропуска")
    parser.add_argument("--self-test", action="store_true", help="проверить AVC, HEVC и VP9 на тестовых роликах 720p")
    parser.add_argument("--remote", action="store_true", help="добавить тест пульта")
    parser.add_argument("--remote-seconds", type=int, default=45)
    parser.add_argument("--after-boot", action="store_true", help="перезагрузить телевизор перед сбором")
    parser.add_argument("--auto", action="store_true", help="без ожидания Enter")
    parser.add_argument("--no-redact", action="store_true", help="сохранить личные данные в логах")
    opts = parser.parse_args()
    if opts.playback < 0 or opts.remote_seconds < 1:
        parser.error("Проверьте длительность записи")
    serial, playback, remote_seconds = opts.serial, opts.playback, opts.remote_seconds
    do_remote, do_redact, quick, auto = opts.remote, not opts.no_redact, opts.quick, opts.auto
    full = opts.full
    if not serial:
        _, out = run([ADB, "devices"])
        devs = [l.split()[0] for l in out.splitlines()[1:] if l.strip().endswith("\tdevice")
            and not l.split()[0].startswith("0.0.0.0:")]
        if not devs:
            sys.exit("No device in 'adb devices'. Run: adb connect <TV_IP>:5555")
        if len(devs) != 1:
            parser.error("Несколько устройств. Укажите ADB ID нужного телевизора.")
        serial = devs[0]
    print("device:", serial)

    if serial.startswith("-"):
        parser.error("Некорректный идентификатор ADB")
    if adb(serial, "get-state", timeout=10)[0]:
        sys.exit("ТВ недоступен. Проверьте adb devices и разрешение на экране ТВ.")
    print("1. Оставьте ТВ на главном экране." + (" Дождитесь подсказки перед запуском видео." if playback else ""), flush=True)

    if opts.after_boot:
        reboot_and_wait(serial, 40)

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_dir = Path("TV_Report_%s" % stamp)
    raw = out_dir / "raw"
    raw.mkdir(parents=True, exist_ok=False)
    (out_dir / "playback").mkdir(exist_ok=True)

    tests = []
    status = []
    result, cap = None, ""
    codecs, omx_state = {}, ""
    interrupted = False
    try:
        with capture_stream(serial, out_dir, do_redact):
            if full:
                collect_inventory(serial, raw)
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
                rc, text = shell(serial, cmd, root=name in ROOT_ONLY, timeout=60)
                status.append((name, rc, len(text)))
                if do_redact:
                    text = redact(text)
                (raw / ("%s.txt" % name)).write_text("$ %s\n(rc=%s)\n%s" % (cmd, rc, text), encoding="utf-8")
                print("  %-18s rc=%-3s %8d" % (name, rc, len(text)), flush=True)

            codecs = parse_codec_list((raw / "media_player_list.txt").read_text(encoding="utf-8", errors="replace")) \
                if (raw / "media_player_list.txt").exists() else {}
            omx_state = (raw / "omx_state.txt").read_text(encoding="utf-8", errors="replace") \
                if (raw / "omx_state.txt").exists() else ""

            if opts.self_test:
                tests = decoder_test(serial, raw)
                print("\n".join(tests), flush=True)
            result = video_probe(serial, playback, out_dir, do_redact, auto) if playback else None

            if playback:
                print("3. Видео можно остановить. Сохраняю состояние системы и ошибки.", flush=True)
                for name, cmd in (("kernel_after", "dmesg -r"), ("metrics_after", "dumpsys media.metrics"),
                                  ("display_after", "dumpsys SurfaceFlinger"), ("memory_after", "cat /proc/meminfo; cat /proc/diskstats")):
                    rc, text = shell(serial, cmd, root=name in ("kernel_after", "memory_after"), timeout=20)
                    status.append((name, rc, len(text)))
                    (out_dir / "playback" / (name + ".txt")).write_text(redact(text) if do_redact else text, encoding="utf-8")
            if do_remote:
                cap = remote_probe(serial, remote_seconds, out_dir, do_redact, auto)
    except (KeyboardInterrupt, EOFError, RuntimeError) as error:
        interrupted = True
        print("Сбор прерван. Упаковываю доступные данные.", error)
    (out_dir / "commands.tsv").write_text("probe\trc\tchars\n" + "".join(
        f"{name}\t{rc}\t{size}\n" for name, rc, size in status), encoding="utf-8")
    lines = ["Diagnostic report for the Android 11 TV port", "collected: %s" % stamp, ""]
    if interrupted:
        lines.append("INCOMPLETE: collection interrupted")
    lines += ["== build", read_text(raw / "build_info.txt").strip(), ""]
    if tests:
        lines += ["== Synthetic video 720p, no display"] + tests
    lines += summarize(out_dir)
    lines.append("Nonzero exit codes: " + ", ".join(name for name, rc, size in status if rc))
    omx_lines = [l for l in omx_state.splitlines() if "media.codec hw" in l or "media.omx" in l
                 or l.startswith("running") or l.startswith("stopped") or l.strip().isdigit()]
    lines += ["== OMX HAL", "\n".join(omx_lines).strip(), ""]
    omx_init = (raw / "omx_init.txt").read_text(encoding="utf-8", errors="replace") \
        if (raw / "omx_init.txt").exists() else ""
    lines += ["== OMX init script", omx_init.strip(), ""]

    chain = codec_chain(raw)
    lines += video_summary(raw, codecs)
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
    for l in list(dict.fromkeys(chain["hashkey"]))[:5]:
        lines.append("  hashkey: " + l[-160:])
    for l in dict.fromkeys(chain["errors"][:8]):
        lines.append("  diagnostic: " + l[-160:])
    lines.append("")

    vdec = [l for l in read_text(raw / "vdec_nodes.txt").splitlines() if l.strip()][:12]
    if vdec:
        lines += ["== VD nodes / drivers"] + ["  " + l for l in vdec] + [""]
    if result:
        lines += ["== playback"]
        if not result["gaps"]:
            lines.append("No frame intervals measured. Check playback and SurfaceView availability.")
        if not result["allocs"] and not result["owners"]:
            lines.append("No codec creation recorded. Restart the clip at the video prompt.")
        for owner, names in result["owners"].items():
            lines.append("  OMX created in " + owner + ": " + ", ".join(names))
        if result["allocs"]:
            lines.append("  codecs created: " + ", ".join("%s x%d" % (k, v) for k, v in result["allocs"].items()))
        lines.append("  /dev/mma denials: %d" % result["mma"])
        if result["gaps"]:
            lines.append("  max frame gap: %.1f ms" % max(result["gaps"]))
        lines.append("  layer: %s" % result["layer"])
        lines.append("")

    if cap:
        lines += ["== remote", "events: %d" % cap.count("0001")]

    if do_redact:
        lines = [redact(line) for line in lines]
    (out_dir / "report.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

    zip_path = out_dir.with_suffix(".zip")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(out_dir.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(out_dir))
    print("\nreport:", (out_dir / "report.txt").resolve())
    with zipfile.ZipFile(zip_path) as archive:
        if archive.testzip() is not None:
            raise RuntimeError("Ошибка проверки ZIP")
    print("archive:", zip_path.resolve())
    print("Проверьте архив на личные данные перед отправкой. Сводка в report.txt, ошибки в warnings-errors.txt.")


if __name__ == "__main__":
    main()
