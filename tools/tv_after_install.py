#!/usr/bin/env python3
"""Collect a full post-install diagnostic bundle from the Android 11 TV port.

Single file, standard library only. Run it on the PC that can reach the TV over ADB:

    adb connect 192.168.1.50:5555
    python tv_after_install.py                # auto-detect the only device
    python tv_after_install.py 192.168.1.50:5555

The script only reads. It never flashes, wipes or changes settings. Output:

    TV_PostA11_<date>_<time>/raw/*.txt   raw command output
    TV_PostA11_<date>_<time>/report.txt  short human summary
    TV_PostA11_<date>_<time>.zip         archive to send back

Identifiers (MAC, IP, SSID, serial, Android ID, e-mail) are masked by default;
pass --no-redact to keep them.
"""
import os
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

# Commands that need root on this image: sysfs partition sizes and package internals are
# SELinux-restricted for the shell user, so they go through /sbin/su.
ROOT_ONLY = {"part_sizes", "emmc_stats", "dropbox", "recovery_logs", "tombstones", "pstore"}

# name -> shell command (run as root when possible)
COMMANDS = [
    # identity and build
    ("props", "getprop"),
    ("cmdline", "cat /proc/cmdline"),
    ("uname", "uname -a"),
    ("uptime", "uptime"),
    ("build_info", "getprop ro.build.fingerprint; getprop ro.build.version.release; "
                   "getprop ro.build.version.incremental; getprop ro.build.date; "
                   "getprop ro.product.model; getprop ro.product.device; getprop ro.boot.hardware_version"),
    ("boot_state", "getprop sys.boot_completed; getprop ro.boot.verifiedbootstate; "
                   "getprop ro.boot.bootreason; getprop persist.sys.boot.reason"),
    # partitions and storage
    ("partitions", "cat /proc/partitions"),
    ("by_name", "ls -l /dev/block/by-name"),
    ("part_sizes", "for p in /dev/block/by-name/*; do n=${p##*/}; d=$(readlink -f $p); b=${d##*/}; "
                   "s=$(cat /sys/class/block/$b/size 2>/dev/null); echo \"$n $b $((s*512))\"; done"),
    ("mounts", "cat /proc/mounts"),
    ("mountinfo", "cat /proc/self/mountinfo"),
    ("df", "df -h"),
    ("filesystems", "cat /proc/filesystems"),
    ("fstab", "cat /fstab.* 2>/dev/null; cat /vendor/etc/fstab.* 2>/dev/null"),
    # eMMC health
    ("emmc_attrs", "for f in name manfid oemid serial cid csd fwrev hwrev date life_time pre_eol_info "
                   "enhanced_area_size; do echo -n \"$f: \"; cat /sys/block/mmcblk0/device/$f 2>/dev/null; done"),
    ("emmc_size", "cat /sys/block/mmcblk0/size 2>/dev/null; cat /sys/block/mmcblk0/stat 2>/dev/null; "
                  "cat /sys/block/mmcblk0/queue/read_ahead_kb 2>/dev/null"),
    ("emmc_stats", "cat /sys/block/mmcblk0/device/*/stat 2>/dev/null | head -40; "
                   "cat /sys/kernel/debug/mmc0/ios 2>/dev/null; cat /sys/kernel/debug/mmc0/err_stats 2>/dev/null"),
    # time and locale
    ("time_settings", "settings get global auto_time; settings get global auto_time_zone; "
                      "settings get global time_zone; getprop persist.sys.timezone; date"),
    ("timezone_state", "dumpsys time_zone_detector 2>/dev/null | head -40; "
                       "dumpsys time_detector 2>/dev/null | head -30"),
    # launcher and port specifics
    ("nino_pkg", "dumpsys package org.nino.home | grep -E 'versionName|versionCode|codePath|firstInstallTime|lastUpdateTime'"),
    ("nino_files", "ls -lZ /system/priv-app/NinoHome 2>/dev/null; ls -l /system/etc/init/tzfix.rc 2>/dev/null; "
                   "ls -l /system/etc/tzfix.dex 2>/dev/null; ls -l /system/etc/init/*.rc | head -30"),
    ("tzfix_state", "getprop | grep -i tzfix; ps -A | grep -i -E 'tzfix|app_process' ; "
                    "logcat -d -b all | grep -i -E 'TzFix|tzfix' | tail -30"),
    # magisk and root
    ("su_check", "id; command -v su; ls -l /sbin/su /system/bin/su 2>/dev/null; "
                 "/sbin/su -c id 2>&1; su -c id 2>&1; true"),
    ("magisk", "ls -l /sbin/magisk /data/adb/magisk 2>/dev/null; "
               "grep -m2 -E 'MAGISK_VER=|MAGISK_VER_CODE=' /data/adb/magisk/util_functions.sh 2>/dev/null; "
               "ls /data/adb/modules 2>/dev/null; /sbin/magisk -v 2>&1"),
    ("selinux", "getenforce; ls -Z /system/priv-app/NinoHome/NinoHome.apk 2>/dev/null"),
    # services, processes, load
    ("init_services", "getprop | grep init.svc"),
    ("ps", "ps -A"),
    ("top", "top -b -n 1 -m 20"),
    ("meminfo", "cat /proc/meminfo"),
    ("loadavg", "cat /proc/loadavg; cat /proc/uptime"),
    ("thermal", "for z in /sys/class/thermal/thermal_zone*/temp; do echo -n \"$z \"; cat $z; done"),
    # display and output
    ("display", "wm size; wm density; dumpsys display | head -60"),
    ("surfaceflinger", "dumpsys SurfaceFlinger | head -40"),
    ("audio", "dumpsys media.audio_flinger | head -40"),
    ("hdmi", "getprop | grep -i -E 'hdmi|hdr|panel'"),
    ("current_focus", "dumpsys window | grep -E 'mCurrentFocus|mFocusedApp'"),
    # network (needed later for Wake-on-WLAN)
    ("network", "ip addr; ip route"),
    ("wifi_state", "dumpsys wifi | head -40; settings get global wifi_on; "
                   "settings get global wifi_sleep_policy"),
    ("connectivity", "dumpsys connectivity | head -40"),
    # packages
    ("settings_global", "settings list global"),
    ("settings_secure", "settings list secure | head -120"),
    ("settings_system", "settings list system | head -160"),
    ("activity_exits", "dumpsys activity exit-info | head -200"),
    ("power", "dumpsys power | head -80"),
    ("input", "dumpsys input | head -80"),
    ("alarm", "dumpsys alarm | head -60"),
    ("interrupts", "cat /proc/interrupts"),
    ("buddyinfo", "cat /proc/buddyinfo"),
    ("zoneinfo", "head -60 /proc/zoneinfo"),
    ("packages_files", "cmd package list packages -f | head -200"),
    ("storaged", "dumpsys storaged | head -40"),
    ("packages_third", "pm list packages -3"),
    ("packages_system", "pm list packages -s"),
    ("packages_disabled", "pm list packages -d"),
    ("webview", "dumpsys webviewupdate | head -20; getprop | grep -i webview"),
    ("home_app", "cmd package resolve-activity --brief -a android.intent.action.MAIN "
                 "-c android.intent.category.HOME"),
    # logs
    ("logcat", "logcat -b all -d -v threadtime"),
    ("logcat_crash", "logcat -b crash -d -v threadtime"),
    ("dropbox", "dumpsys dropbox --print"),
    ("recovery_logs", "ls -l /cache/recovery 2>/dev/null; cat /cache/recovery/last_log 2>/dev/null | tail -200"),
    ("tombstones", "ls -l /data/tombstones 2>/dev/null | tail -20"),
    ("pstore", "ls -l /sys/fs/pstore 2>/dev/null; for f in /sys/fs/pstore/*; do echo \"== $f\"; "
               "cat $f 2>/dev/null | head -100; done"),
    ("bootstat", "dumpsys bootstat 2>/dev/null | head -40; ls -l /data/misc/bootstat 2>/dev/null"),
]

# Commands that only make sense with root: mark their raw file, do not fail the run.


def run(args, timeout=120):
    try:
        p = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                           timeout=timeout)
        return p.returncode, p.stdout.decode("utf-8", "replace")
    except subprocess.TimeoutExpired:
        return 124, "TIMEOUT after %ss" % timeout


def adb(serial, *args, timeout=120):
    base = [ADB] + (["-s", serial] if serial else [])
    return run(base + list(args), timeout)


def quote(cmd):
    return cmd.replace("'", "'\\''")


def shell(serial, cmd, root=False, timeout=120):
    if root:
        for prefix in ("su -c ", "/sbin/su -c "):
            rc, out = adb(serial, "shell", prefix + "'" + quote(cmd) + "'", timeout=timeout)
            if "not found" not in out and "inaccessible" not in out:
                return rc, out
        rc, out = adb(serial, "shell", "su 0 sh -c '" + quote(cmd) + "'", timeout=timeout)
        if "not found" not in out:
            return rc, out
    return adb(serial, "shell", cmd, timeout=timeout)


MAC = re.compile(r"\b([0-9a-fA-F]{2}[:.-]){5}[0-9a-fA-F]{2}\b")
IPV4 = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
IPV6 = re.compile(r"\b(?:[0-9a-fA-F]{1,4}:){3,7}[0-9a-fA-F]{1,4}\b")
EMAIL = re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b")
SERIAL_PROPS = re.compile(r"(ro\.serialno|ro\.boot\.serialno|net\.hostname|ro\.boot\.mac)[=: ]+(\S+)")
SSID = re.compile(r'(SSID[=: ]+"?)([^",\n]+)')
ANDROID_ID = re.compile(r"\bandroid_id[=: ]+([0-9a-f]{16})\b", re.I)
UUID = re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.I)


def redact(text):
    text = MAC.sub("02:00:00:00:00:00", text)
    text = IPV4.sub("0.0.0.0", text)
    text = IPV6.sub("::", text)
    text = EMAIL.sub("user@example.invalid", text)
    text = SERIAL_PROPS.sub(r"\1=<redacted>", text)
    text = SSID.sub(r'\1"<redacted>"', text)
    text = ANDROID_ID.sub("android_id=<redacted>", text)
    text = UUID.sub("<uuid>", text)
    return text


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    do_redact = "--no-redact" not in sys.argv
    serial = args[0] if args else ""

    if not serial:
        rc, out = run([ADB, "devices"])
        devs = [l.split()[0] for l in out.splitlines()[1:] if l.strip().endswith("\tdevice")]
        if not devs:
            sys.exit("No device in 'adb devices'. Connect the TV first: adb connect IP:5555")
        serial = devs[0]
    print("device:", serial, flush=True)

    rc, out = adb(serial, "shell", "id")
    print(out.strip())

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_dir = Path("TV_PostA11_%s" % stamp)
    raw = out_dir / "raw"
    raw.mkdir(parents=True, exist_ok=True)

    for name, cmd in COMMANDS:
        root = name in ROOT_ONLY
        try:
            rc, text = shell(serial, cmd, root=root, timeout=180)
        except Exception as exc:  # noqa: BLE001 - keep going, one command must not kill the run
            rc, text = 1, "EXCEPTION: %r" % exc
        if do_redact:
            text = redact(text)
        (raw / ("%s.txt" % name)).write_text("$ %s\n(rc=%s)\n%s" % (cmd, rc, text), encoding="utf-8")
        print("  %-18s rc=%s %d bytes" % (name, rc, len(text)), flush=True)

    # short summary assembled from the collected files
    def grab(name):
        p = raw / ("%s.txt" % name)
        return p.read_text(encoding="utf-8", errors="replace") if p.exists() else ""

    props = grab("props")
    build = grab("build_info")
    parts = grab("part_sizes")
    emmc = grab("emmc_attrs")
    time_s = grab("time_settings")
    nino = grab("nino_pkg")
    lines = [
        "Post-install diagnostics for the Android 11 TV port",
        "collected: %s" % stamp,
        "",
        "== build",
        build.strip(),
        "",
        "== partitions (by-name, bytes)",
        parts.strip(),
        "",
        "== eMMC",
        emmc.strip(),
        "",
        "== time",
        time_s.strip(),
        "",
        "== launcher",
        nino.strip(),
        "",
        "== counts",
    ]
    for name in ("packages_third", "packages_disabled", "logcat_crash"):
        text = grab(name)
        lines.append("%s: %d lines" % (name, len(text.splitlines())))
    (out_dir / "report.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

    zip_path = out_dir.with_suffix(".zip")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(out_dir.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(out_dir))
    print("\ndone:", zip_path.resolve())
    print("send this archive back, it contains every raw log")


if __name__ == "__main__":
    main()
