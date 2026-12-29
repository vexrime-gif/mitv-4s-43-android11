"""Offline gate tests. No network or TV access."""

import contextlib
import io
import tempfile
import unittest
import unittest.mock
from pathlib import Path

import check_update as c


def device(**edits):
    sample = {name: str(size // 512) for name, size in c.PARTS.items()}
    sample.update(
        platform="m7322", sdk="30", release="nino 1.7.3", life="0x03 0x00", reserve="01"
    )
    sample.update(edits)
    return "\n".join(f"{key}={value}" for key, value in sample.items())


class Preflight(unittest.TestCase):
    def test_layout(self):
        self.assertEqual(len(c.PARTS), 37)
        with contextlib.redirect_stdout(io.StringIO()):
            c.check_device_output(device(), "keepdata")
            c.check_device_output(device(sdk="28", release=""), "wipedata")

    def test_device_rejections(self):
        for changes in (
            {"sdk": "28"},
            {"platform": "other"},
            {"system": "1"},
            {"3rd_a": "204800"},
            {"factory_a": "2048"},
            {"reserve": "03"},
            {"life": "0x0a 0x00"},
            {"life": "0x01 0x0B"},
            {"life": "0x00 0x00"},
            {"life": ""},
            {"release": ""},
        ):
            with (
                self.subTest(changes=changes),
                contextlib.redirect_stdout(io.StringIO()),
                self.assertRaises(ValueError),
            ):
                c.check_device_output(device(**changes), "keepdata")

    def test_file_rejections(self):
        with tempfile.TemporaryDirectory() as tmp:
            package = Path(tmp) / "MiTVUpgrade_6886.bin"
            package.write_bytes(b"partial")
            with self.assertRaisesRegex(ValueError, "complete"):
                c.check_package(package)
            with unittest.mock.patch.dict(c.PACKAGES, {7: ("wipedata", "0" * 64)}):
                with self.assertRaisesRegex(ValueError, "Expected keepdata"):
                    c.check_package(package, "keepdata")
                with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
                    c.check_package(package, "wipedata")


if __name__ == "__main__":
    unittest.main()
