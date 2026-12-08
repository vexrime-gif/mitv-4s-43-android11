#!/usr/bin/env python3
"""Capture what a Bluetooth remote actually sends to the TV.

Run on the PC that has ADB access to the TV:

    adb connect <TV_IP>:5555
    python tv_remote_probe.py <TV_IP>:5555

The script reads only. It lists every input device, dumps the input framework state,
then records `getevent -lt` while it asks you to press the buttons one by one.
At the end it writes TV_Remote_<date>.zip with everything; send that archive back.

Useful options:
    --seconds 60   length of the capture (default 60)
    --no-redact    keep MAC/IP/SSID values (masked by default)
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

BUTTONS = [
    ("ВВЕРХ", "DPAD_UP"), ("ВНИЗ", "DPAD_DOWN"), ("ВЛЕВО", "DPAD_LEFT"),
    ("ВПРАВО", "DPAD_RIGHT"), ("ОК", "ENTER/OK"), ("НАЗАД", "BACK"),
    ("ДОМОЙ", "HOME"), ("МЕНЮ", "MENU"), ("ГРОМКОСТЬ +", "VOLUME_UP"),
    ("ГРОМКОСТЬ −", "VOLUME_DOWN"), ("ВЫКЛ", "POWER"), ("ГОЛОС", "MIC"),
]

MAC = re.compile(r"\b([0-9a-fA-F]{2}[:.-]){5}[0-9a-fA-F]{2}\b")
IPV4 = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
EMAIL = re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b")


def redact(text):
    text = MAC.sub("02:00:00:00:00:00", text)
    text = IPV4.sub("0.0.0.0", text)
    text = EMAIL.sub("user@example.invalid", text)
    return text


def run(args, timeout=180):
    p = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout)
    return p.returncode, p.stdout.decode("utf-8", "replace")


def main():
    argv = [a for a in sys.argv[1:] if not a.startswith("--")]
    serial = argv[0] if argv else ""
    seconds = 60
    if "--seconds" in sys.argv:
        seconds = int(sys.argv[sys.argv.index("--seconds") + 1])
    do_redact = "--no-redact" not in sys.argv

    if not serial:
        _, out = run([ADB, "devices"])
        devs = [l.split()[0] for l in out.splitlines()[1:] if l.strip().endswith("\tdevice")]
        if not devs:
            sys.exit("No device in 'adb devices'. Run: adb connect <TV_IP>:5555")
        serial = devs[0]
    print("device:", serial)

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_dir = Path("TV_Remote_%s" % stamp)
    raw = out_dir / "raw"
    raw.mkdir(parents=True, exist_ok=True)

    def grab(name, cmd, root=False):
        try:
            if root:
                rc, text = run([ADB, "-s", serial, "shell",
                                "/sbin/su -c \"%s\"" % cmd.replace('"', '\\"'), ], timeout=180)
            else:
                rc, text = run([ADB, "-s", serial, "shell", cmd], timeout=180)
        except Exception as exc:  # noqa: BLE001
            rc, text = 1, "EXCEPTION: %r" % exc
        if do_redact:
            text = redact(text)
        (raw / ("%s.txt" % name)).write_text("$ %s\n(rc=%s)\n%s" % (cmd, rc, text), encoding="utf-8")
        print("  %-20s %d bytes" % (name, len(text)))

    print("collecting devices and input state ...")
    grab("input_devices", "cat /proc/bus/input/devices", root=True)
    grab("getevent_pl", "getevent -pl", root=True)
    grab("dumpsys_input", "dumpsys input", root=True)
    grab("dumpsys_bluetooth", "dumpsys bluetooth_manager")
    grab("hid_devices", "ls -l /sys/bus/hid/devices 2>/dev/null; "
                        "for d in /sys/bus/hid/devices/*; do echo \"== $d\"; cat $d/uevent 2>/dev/null; "
                        "echo '-- report descriptor'; od -An -tx1 $d/rdesc 2>/dev/null | head -20; done; "
                        "ls -l /dev/uhid", root=True)
    grab("keylayouts", "ls -l /system/usr/keylayout | head -60")
    grab("keylayout_used", "dumpsys input | grep -A6 -i 'KeyLayoutFile' | head -80", root=True)
    grab("bt_paired", "settings get secure bluetooth_address; dumpsys bluetooth_manager | grep -i -E "
                      "'enabled|state|bonded|name' | head -40")

    print("\nТеперь возьмите пульт и нажимайте кнопки по подсказкам.")
    print("Запись %d секунд.\n" % seconds)

    proc = subprocess.Popen([ADB, "-s", serial, "shell", "getevent -lt"],
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    chunks = []

    def reader():
        for line in proc.stdout:
            chunks.append(line.decode("utf-8", "replace"))

    t = threading.Thread(target=reader, daemon=True)
    t.start()

    per = max(2, seconds // len(BUTTONS))
    for i, (ru, en) in enumerate(BUTTONS):
        print("  [%2d/%d] %-12s (%s) — нажмите 2-3 раза" % (i + 1, len(BUTTONS), ru, en), flush=True)
        time.sleep(per)
    print("  ... и просто подвигайте пультом в воздухе\n", flush=True)
    time.sleep(2)
    proc.terminate()
    try:
        proc.wait(timeout=5)
    except subprocess.TimeoutExpired:
        proc.kill()
    t.join(timeout=3)

    capture = "".join(chunks)
    if do_redact:
        capture = redact(capture)
    (raw / "getevent_capture.txt").write_text(capture, encoding="utf-8")
    print("  getevent_capture     %d bytes, %d events" % (len(capture), capture.count("0001")))

    summary = [
        "Remote probe for the Android 11 TV port",
        "collected: %s" % stamp,
        "",
        "Buttons requested: " + ", ".join(b[0] for b in BUTTONS),
        "",
        "== input devices",
        (raw / "input_devices.txt").read_text(encoding="utf-8", errors="replace")[:4000],
        "",
        "== keylayout files",
        (raw / "keylayouts.txt").read_text(encoding="utf-8", errors="replace")[:2000],
    ]
    (out_dir / "report.txt").write_text("\n".join(summary) + "\n", encoding="utf-8")

    zip_path = out_dir.with_suffix(".zip")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(out_dir.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(out_dir))
    print("\ndone:", zip_path.resolve())


if __name__ == "__main__":
    main()
