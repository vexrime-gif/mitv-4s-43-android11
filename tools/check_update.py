#!/usr/bin/env python3
"""Read-only checks for nino Android 11 v1.7.5. Python 3.9+, no packages required.

    python check_update.py MiTVUpgrade_6886.bin --expect keepdata
    python check_update.py MiTVUpgrade_6886.bin --expect keepdata --device

The optional device check needs a connected TV and an authorized ADB shell
with /sbin/su. It never writes partitions or changes Android settings.
"""

import argparse
import hashlib
import re
import shutil
import stat
import subprocess
import sys
from pathlib import Path

PACKAGES = {
    # Release-specific allowlist, independent of the filename on disk.
    1889906720: (
        "keepdata",
        "aa3f51e9a32ab288d6544e18632745ab5e16736b7e7107d7e99b36633ac22d0f",
    ),
    1890959392: (
        "wipedata",
        "acb34b02afecd043f3c4a5c2ae9f7fba321156cf02d35fc31fb0c83aec0e4936",
    ),
}
PARTS = {
    "3rd_a": 125829120,
    "3rd_rw": 157286400,
    "MBOOT": 5242880,
    "MBOOTB": 5242880,
    "MPOOL": 3145728,
    "MPOOLB": 3145728,
    "RTPM": 262144,
    "armfw": 131072,
    "basic_a": 1048576,
    "boot": 33554432,
    "cache": 104857600,
    "cha": 1048576,
    "chb": 1048576,
    "ciplus": 1048576,
    "dtb": 1048576,
    "dtbo": 8388608,
    "dvbsdb_a": 1048576,
    "eeprom_a": 1048576,
    "factory_a": 5242880,
    "frc": 1048576,
    "ipanic": 2097152,
    "linux_rootfs_a": 89128960,
    "misc": 524288,
    "odm_a": 1048576,
    "optee": 6291456,
    "product": 314572800,
    "recovery": 33554432,
    "schedpvr": 1048576,
    "system": 1782579200,
    "tvcertificate": 33554432,
    "tvconfig": 33554432,
    "tvservice": 136314880,
    "upgrade": 117440512,
    "userdata": 4540334080,
    "vbmeta": 131072,
    "vbmeta_a": 131072,
    "vendor": 262144000,
}


def check_package(path, expected=None):
    info = path.stat()
    if not stat.S_ISREG(info.st_mode) or info.st_size not in PACKAGES:
        raise ValueError("Expected a complete v1.7.5 MiTVUpgrade_6886.bin file")
    variant, target = PACKAGES[info.st_size]
    if expected and expected != variant:
        raise ValueError(
            f"Expected {expected}, size matches {variant}. Stop and check the download."
        )
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(4 << 20), b""):
            digest.update(chunk)
    if digest.hexdigest() != target:
        raise ValueError("SHA-256 mismatch. Do not install this file.")
    return variant, target


def check_device_output(data, variant):
    fields = {}
    for line in data.splitlines():
        key, sep, value = line.partition("=")
        if not sep or key in fields:
            raise ValueError(
                "Unexpected device output. Verify the ADB connection and root access."
            )
        fields[key] = value.strip()
    if fields.get("platform") != "m7322" or fields.get("sdk") not in {"28", "30"}:
        raise ValueError("Expected M7322 with Android 9 or 11.")
    if variant == "keepdata" and (
        fields["sdk"] != "30" or not fields.get("release", "").startswith("nino ")
    ):
        raise ValueError("keepdata requires an existing nino Android 11 port.")
    different = [p for p, size in PARTS.items() if fields.get(p) != str(size // 512)]
    if different:
        raise ValueError(
            "Partition size mismatch or unreadable partition: " + ", ".join(different)
        )
    print("PASS  All 37 partition sizes match. Verify L43M5-5ARUM on the rear label.")
    health = fields.get("life", "").split()
    reserve = fields.get("reserve", "")
    if len(health) != 2 or not all(
        re.fullmatch(r"(?:0x)?[0-9A-Fa-f]{2}", h) for h in [*health, reserve]
    ):
        raise ValueError("Cannot read eMMC health. No device recommendation.")
    a, b = (int(s, 16) for s in health)
    print(f"eMMC  lifetime A=0x{a:02X}, B=0x{b:02X}, PRE_EOL=0x{int(reserve, 16):02X}")
    if not a or max(a, b) > 11 or int(reserve, 16) != 1:
        raise ValueError("Missing or abnormal eMMC indicators. Avoid flashing.")
    if max(a, b) >= 10:
        raise ValueError(
            "High estimated eMMC wear. Back up your data and avoid flashing."
        )


def check_device(variant):
    adb = shutil.which("adb")
    if not adb:
        raise ValueError("Add Android SDK platform-tools to PATH.")
    # All commands are constant. No untrusted filenames are sent to the shell.
    command = (
        """
        set -e
        echo platform=$(getprop ro.board.platform)
        echo sdk=$(getprop ro.build.version.sdk)
        echo release=$(cat /system/etc/nino-release 2>/dev/null || true)
        for part in """
        + " ".join(PARTS)
        + """; do
            node=$(readlink -f "/dev/block/by-name/$part")
            size=$(cat "/sys/class/block/${node##*/}/size")
            echo "$part=$size"
        done
        echo life=$(cat /sys/block/mmcblk0/device/life_time)
        echo reserve=$(cat /sys/block/mmcblk0/device/pre_eol_info)
    """
    )
    result = subprocess.run(
        [adb, "shell", "/sbin/su -c '" + command + "'"],
        capture_output=True,
        timeout=25,
        check=False,
    )
    if result.returncode:
        raise ValueError(
            "ADB/root read failed. Select one authorized TV via ANDROID_SERIAL."
        )
    check_device_output(result.stdout.decode("ascii"), variant)


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("package", type=Path)
    parser.add_argument("--expect", choices=["keepdata", "wipedata"])
    parser.add_argument(
        "--device",
        action="store_true",
        help="also read partition sizes and wear via ADB root",
    )
    args = parser.parse_args()
    try:
        variant, digest = check_package(args.package, args.expect)
        print(f"PASS  v1.7.5 {variant} SHA-256 {digest}")
        print(
            "WARNING  This image erases userdata."
            if variant == "wipedata"
            else "Only for this Android 11 port."
        )
        if args.device:
            check_device(variant)
        print(
            "These checks cannot establish panel compatibility or guarantee a successful boot."
        )
    except (ValueError, OSError, subprocess.TimeoutExpired) as exc:
        sys.stdout.flush()
        print(f"STOP  {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
