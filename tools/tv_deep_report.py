#!/usr/bin/env python3
"""Deep diagnostic collector for the Android 11 TV port.

Read-only. Standard library only. Collects the static system state, then (optionally)
records a live playback window to catch video freezes and hangs.

    adb connect <TV_IP>:5555
    python tv_deep_report.py <TV_IP>:5555                    # static snapshot
    python tv_deep_report.py <TV_IP>:5555 --playback 90      # + 90 s video recording

Options:
    --playback N   record N seconds while a video is playing (asks when to start)
    --no-redact    keep MAC/IP/SSID/serial values
    --quick        skip the heaviest commands (media codec xml, full logcat buffer)

Output: TV_Deep_<date>/raw/*.txt, playback/*.csv, report.txt and TV_Deep_<date>.zip
"""
import csv
import re
import shutil
import subprocess
import sys
import time
import zipfile
from datetime import datetime
from pathlib import Path

ADB = shutil.which("adb")
if not ADB:
    sys.exit("adb not found in PATH. Install Android SDK Platform Tools and reopen the terminal.")

# Commands that need root: sysfs sizes, kernel ring buffer, /data internals.
ROOT_ONLY = {
    "part_sizes", "emmc_stats", "dmesg", "anr", "tombstones", "dropbox",
    "recovery_logs", "pstore", "mali_debug",
}

COMMANDS = [
    # ---- identity
    ("props", "getprop"),
    ("cmdline", "cat /proc/cmdline"),
    ("uname", "uname -a"),
    ("uptime", "uptime"),
    ("build_info", "getprop ro.build.fingerprint; getprop ro.build.version.release; "
                   "getprop ro.build.version.incremental; getprop ro.build.date; "
                   "getprop ro.product.model; getprop ro.product.device; "
                   "getprop ro.boot.hardware_version"),
    ("boot_state", "getprop sys.boot_completed; getprop ro.boot.verifiedbootstate; "
                   "getprop ro.boot.bootreason; getprop persist.sys.boot.reason"),
    # ---- storage and partitions
    ("partitions", "cat /proc/partitions"),
    ("by_name", "ls -l /dev/block/by-name"),
    ("part_sizes", "for p in /dev/block/by-name/*; do n=${p##*/}; d=$(readlink -f $p); b=${d##*/}; "
                   "s=$(cat /sys/class/block/$b/size 2>/dev/null); echo \"$n $b $((s*512))\"; done"),
    ("mounts", "cat /proc/mounts"),
    ("mountinfo", "cat /proc/self/mountinfo"),
    ("df", "df -h"),
    ("fstab", "cat /fstab.* 2>/dev/null; cat /vendor/etc/fstab.* 2>/dev/null"),
    ("diskstats", "cat /proc/diskstats; dumpsys diskstats 2>/dev/null | head -40"),
    # ---- eMMC
    ("emmc_attrs", "for f in name manfid oemid serial cid csd fwrev hwrev date life_time pre_eol_info; "
                   "do echo -n \"$f: \"; cat /sys/block/mmcblk0/device/$f 2>/dev/null; done"),
    ("emmc_stats", "cat /sys/block/mmcblk0/size; cat /sys/block/mmcblk0/stat; "
                   "cat /sys/block/mmcblk0/queue/read_ahead_kb 2>/dev/null; "
                   "cat /sys/kernel/debug/mmc0/ios 2>/dev/null"),
    # ---- time and locale
    ("time_settings", "settings get global auto_time; settings get global auto_time_zone; "
                      "settings get global time_zone; getprop persist.sys.timezone; date"),
    ("timezone_state", "dumpsys time_zone_detector 2>/dev/null | head -40"),
    # ---- port specifics
    ("nino_pkg", "dumpsys package org.nino.home | grep -E "
                 "'versionName|versionCode|codePath|firstInstallTime|lastUpdateTime'"),
    ("nino_files", "ls -lZ /system/priv-app/NinoHome 2>/dev/null; ls -l /system/etc/init/tzfix.rc "
                   "2>/dev/null; ls -l /system/etc/tzfix.dex 2>/dev/null"),
    ("tzfix_state", "getprop | grep -i tzfix; ps -A | grep -i -E 'tzfix|app_process'; "
                    "logcat -d -b all | grep -i -E 'TzFix|tzfix' | tail -40"),
    # ---- root and magisk
    ("su_check", "id; command -v su; ls -l /sbin/su /system/bin/su 2>/dev/null; "
                 "/sbin/su -c id 2>&1; su -c id 2>&1; true"),
    ("magisk", "ls -l /sbin/magisk /data/adb/magisk 2>/dev/null; "
               "grep -m2 -E 'MAGISK_VER=|MAGISK_VER_CODE=' /data/adb/magisk/util_functions.sh 2>/dev/null; "
               "ls /data/adb/modules 2>/dev/null; /sbin/magisk -v 2>&1"),
    ("selinux", "getenforce; ls -Z /system/priv-app/NinoHome/NinoHome.apk 2>/dev/null"),
    # ---- processes and load
    ("init_services", "getprop | grep init.svc"),
    ("ps", "ps -A"),
    ("top_threads", "top -b -n 1 -H -m 25"),
    ("cpuinfo", "dumpsys cpuinfo | head -50"),
    ("meminfo", "cat /proc/meminfo; dumpsys meminfo | head -80"),
    ("vmstat", "cat /proc/vmstat"),
    ("buddyinfo", "cat /proc/buddyinfo"),
    ("zoneinfo", "head -60 /proc/zoneinfo"),
    ("loadavg", "cat /proc/loadavg; cat /proc/uptime"),
    ("pressure", "cat /proc/pressure/cpu /proc/pressure/io /proc/pressure/memory 2>/dev/null"),
    ("thermal", "for z in /sys/class/thermal/thermal_zone*/temp; do echo -n \"$z \"; cat $z 2>/dev/null; done; "
                "dumpsys thermalservice 2>/dev/null | head -60"),
    ("power", "dumpsys power | head -80; dumpsys battery | head -30"),
    # ---- display and graphics
    ("display", "wm size; wm density; getprop ro.sf.lcd_density; dumpsys display | head -120"),
    ("sf_list", "dumpsys SurfaceFlinger --list"),
    ("surfaceflinger", "dumpsys SurfaceFlinger | head -80"),
    ("sf_timestats", "dumpsys SurfaceFlinger --timestats -dump 2>/dev/null | head -100"),
    ("gfxinfo", "dumpsys gfxinfo | head -140"),
    ("hdmi", "getprop | grep -i -E 'hdmi|hdr|panel|dolby|dv_'; dumpsys display | grep -i -E 'hdr|mode' | head -30"),
    ("mali", "cat /sys/class/misc/mali0/device/utilization 2>/dev/null; "
             "cat /sys/class/misc/mali0/device/gpuinfo 2>/dev/null; "
             "cat /sys/devices/platform/*mali*/utilisation 2>/dev/null"),
    ("mali_debug", "ls /sys/kernel/debug/mali 2>/dev/null; head -40 /sys/kernel/debug/mali/utilization 2>/dev/null"),
    # ---- media stack (the usual suspect for freezes)
    ("media_codec", "dumpsys media.codec"),
    ("media_extractor", "dumpsys media.extractor | head -100"),
    ("media_player", "dumpsys media.player | head -100"),
    ("media_drm", "dumpsys media.drm 2>/dev/null | head -40"),
    ("media_audio", "dumpsys audio | head -140"),
    ("codec_xml", "for f in /vendor/etc/media_codecs*.xml /system/etc/media_codecs*.xml; do echo \"== $f\"; cat $f; done"),
    ("codec_props", "getprop | grep -i -E 'codec|decoder|encoder|omx|c2\\.|media'"),
    # ---- input
    ("input_devices", "cat /proc/bus/input/devices"),
    ("getevent_pl", "getevent -pl"),
    ("dumpsys_input", "dumpsys input"),
    # ---- network and bluetooth
    ("network", "ip addr; ip route"),
    ("wifi_state", "dumpsys wifi | head -40; settings get global wifi_on"),
    ("connectivity", "dumpsys connectivity | head -40"),
    ("bluetooth", "dumpsys bluetooth_manager | head -80; ls /sys/bus/hid/devices 2>/dev/null"),
    # ---- packages
    ("packages_third", "pm list packages -3"),
    ("packages_system", "pm list packages -s"),
    ("packages_disabled", "pm list packages -d"),
    ("packages_files", "cmd package list packages -f | head -200"),
    ("home_app", "cmd package resolve-activity --brief -a android.intent.action.MAIN "
                 "-c android.intent.category.HOME"),
    # ---- settings and exits
    ("settings_global", "settings list global"),
    ("settings_secure", "settings list secure | head -120"),
    ("settings_system", "settings list system | head -160"),
    ("activity_exits", "dumpsys activity exit-info | head -200"),
    ("alarm", "dumpsys alarm | head -60"),
    # ---- logs
    ("dmesg", "dmesg"),
    ("logcat", "logcat -b all -d -v threadtime"),
    ("logcat_crash", "logcat -b crash -d -v threadtime"),
    ("dropbox", "dumpsys dropbox --print"),
    ("anr", "ls -l /data/anr 2>/dev/null; for f in /data/anr/*; do echo \"== $f\"; tail -300 $f; done"),
    ("tombstones", "ls -l /data/tombstones 2>/dev/null | tail -20"),
    ("pstore", "ls -l /sys/fs/pstore 2>/dev/null; for f in /sys/fs/pstore/*; do echo \"== $f\"; "
               "head -120 $f; done"),
    ("recovery_logs", "ls -l /cache/recovery 2>/dev/null; tail -200 /cache/recovery/last_log 2>/dev/null"),
]

HEAVY = {"codec_xml", "logcat", "media_codec", "gfxinfo", "vmstat", "ps"}

MAC = re.compile(r"\b([0-9a-fA-F]{2}[:.-]){5}[0-9a-fA-F]{2}\b")
IPV4 = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
IPV6 = re.compile(r"\b(?:[0-9a-fA-F]{1,4}:){3,7}[0-9a-fA-F]{1,4}\b")
EMAIL = re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b")
SERIAL_PROPS = re.compile(r"(ro\.serialno|ro\.boot\.serialno|net\.hostname|ro\.boot\.mac)[=: ]+(\S+)")
SSID = re.compile(r'(SSID[=: ]+"?)([^",\n]+)')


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
    """True when the shell itself says the su binary is not there (not a denial from su)."""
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


def sf_latency(serial, layer):
    _, out = adb(serial, "shell", 'dumpsys SurfaceFlinger --latency "%s"' % layer.replace('"', '\\"'))
    return out


def parse_latency(text):
    """Return (refresh_ns, [frame timestamps ns]) from a SurfaceFlinger --latency dump."""
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    if not lines:
        return 0, []
    try:
        refresh = int(lines[0])
    except ValueError:
        refresh = 0
    frames = []
    for line in lines[1:]:
        parts = line.split()
        if len(parts) == 3:
            try:
                a, b, c = (int(x) for x in parts)
            except ValueError:
                continue
            if b > 0:
                frames.append(b)
    return refresh, frames


def playback_probe(serial, seconds, raw, redact_text):
    print("\n=== воспроизведение ===")
    print("Откройте видео, на котором фризит (4K, HDR, тот же сервис), и не трогайте пульт.")
    if sys.stdin.isatty():
        input("Когда видео пошло — нажмите Enter... ")
    else:
        print("(не интерактивный запуск: старт через 5 секунд)")
        time.sleep(5)

    _, out = adb(serial, "shell", "dumpsys SurfaceFlinger --list")
    layers = [l.strip() for l in out.splitlines() if l.strip()]
    _, focus0 = adb(serial, "shell", "dumpsys window | grep -m1 mCurrentFocus")
    pkg_hint = ""
    m = re.search(r"u0 ([\w.]+)/", focus0)
    if m:
        pkg_hint = m.group(1)
    video_layer = next((l for l in layers if "SurfaceView" in l), "")
    if not video_layer and pkg_hint:
        video_layer = next((l for l in layers if pkg_hint in l), "")

    rows = []
    latency_dumps = []
    start = time.time()
    tick = 0
    while time.time() - start < seconds:
        ts = datetime.now().strftime("%H:%M:%S")
        _, la = adb(serial, "shell", "cat /proc/loadavg")
        _, mem = adb(serial, "shell", "grep -E 'MemAvailable|SwapFree' /proc/meminfo")
        _, th = adb(serial, "shell", "for z in /sys/class/thermal/thermal_zone*/temp; do echo -n \"$(cat $z) \"; done")
        _, foc = adb(serial, "shell", "dumpsys window | grep -m1 mCurrentFocus")
        focus_line = foc.strip().splitlines()[0][:120] if foc.strip() else ""
        avail = re.search(r"MemAvailable:\s+(\d+)", mem)
        row = {
            "time": ts,
            "load": la.split()[0] if la.strip() else "",
            "mem_available_kb": avail.group(1) if avail else "",
            "thermal": th.strip(),
            "focus": focus_line,
            "layer": video_layer,
        }
        if tick % 5 == 0 and video_layer:
            text = sf_latency(serial, video_layer)
            if redact_text:
                text = redact(text)
            latency_dumps.append("### %s %s\n%s" % (ts, video_layer, text))
            _, frames = parse_latency(text)
            row["frames"] = len(frames)
            if len(frames) > 1:
                gaps = [(frames[i + 1] - frames[i]) / 1e6 for i in range(len(frames) - 1)]
                row["max_gap_ms"] = round(max(gaps), 1)
                row["avg_gap_ms"] = round(sum(gaps) / len(gaps), 1)
        rows.append(row)
        tick += 1
        time.sleep(2)

    pb = raw.parent / "playback"
    pb.mkdir(exist_ok=True)
    with open(pb / "timeline.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=sorted({k for r in rows for k in r}))
        w.writeheader()
        w.writerows(rows)
    (pb / "sf_latency.txt").write_text("\n\n".join(latency_dumps), encoding="utf-8")

    # post-playback snapshots: stuck codecs and the tail of the log
    _, codec = adb(serial, "shell", "dumpsys media.codec | head -200")
    (pb / "media_codec_after.txt").write_text(redact(codec) if redact_text else codec, encoding="utf-8")
    _, tail = adb(serial, "shell", "logcat -d -v threadtime -t 400")
    (pb / "logcat_tail.txt").write_text(redact(tail) if redact_text else tail, encoding="utf-8")

    gaps = [r["max_gap_ms"] for r in rows if "max_gap_ms" in r]
    print("  samples: %d, замеров кадров: %d, макс. пауза: %s мс"
          % (len(rows), len(latency_dumps), max(gaps) if gaps else "n/a"))
    return rows


def main():
    argv = [a for a in sys.argv[1:] if not a.startswith("--")]
    serial = argv[0] if argv else ""
    playback = int(sys.argv[sys.argv.index("--playback") + 1]) if "--playback" in sys.argv else 0
    do_redact = "--no-redact" not in sys.argv
    quick = "--quick" in sys.argv

    if not serial:
        _, out = run([ADB, "devices"])
        devs = [l.split()[0] for l in out.splitlines()[1:] if l.strip().endswith("\tdevice")]
        if not devs:
            sys.exit("No device in 'adb devices'. Run: adb connect <TV_IP>:5555")
        serial = devs[0]
    print("device:", serial)
    _, out = adb(serial, "shell", "id")
    print(out.strip())

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_dir = Path("TV_Deep_%s" % stamp)
    raw = out_dir / "raw"
    raw.mkdir(parents=True, exist_ok=True)

    for name, cmd in COMMANDS:
        if quick and name in HEAVY:
            continue
        rc, text = shell(serial, cmd, root=name in ROOT_ONLY, timeout=240)
        if do_redact:
            text = redact(text)
        (raw / ("%s.txt" % name)).write_text("$ %s\n(rc=%s)\n%s" % (cmd, rc, text), encoding="utf-8")
        print("  %-18s rc=%-3s %8d bytes" % (name, rc, len(text)), flush=True)

    rows = playback_probe(serial, playback, raw, do_redact) if playback else []

    report = [
        "Deep diagnostics for the Android 11 TV port",
        "collected: %s" % stamp,
        "playback window: %s s" % (playback or 0),
        "",
        "== build",
        (raw / "build_info.txt").read_text(encoding="utf-8", errors="replace").strip(),
        "",
        "== partitions",
        (raw / "part_sizes.txt").read_text(encoding="utf-8", errors="replace").strip()[:4000],
        "",
        "== eMMC",
        (raw / "emmc_attrs.txt").read_text(encoding="utf-8", errors="replace").strip(),
        "",
        "== time",
        (raw / "time_settings.txt").read_text(encoding="utf-8", errors="replace").strip(),
    ]
    if rows:
        gaps = [r["max_gap_ms"] for r in rows if "max_gap_ms" in r]
        report += ["", "== playback",
                   "samples: %d" % len(rows),
                   "max frame gap: %s ms" % (max(gaps) if gaps else "n/a"),
                   "see playback/timeline.csv and playback/sf_latency.txt"]
    (out_dir / "report.txt").write_text("\n".join(report) + "\n", encoding="utf-8")

    zip_path = out_dir.with_suffix(".zip")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(out_dir.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(out_dir))
    print("\ndone:", zip_path.resolve())


if __name__ == "__main__":
    main()
