# SPDX-License-Identifier: GPL-3.0-or-later

"""Pruebas de tools/update-py-words.py: el Python con que corre el
tools/update.py del repositorio de F-Droid, que pide el 3.14 o posterior,
aunque este script corra con el 3.13 de py-words."""

from __future__ import annotations

import importlib.util
import os
import shutil
import stat
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

TOOLS = Path(__file__).resolve().parent.parent / "tools"
# store_notes está junto al script
sys.path.insert(0, str(TOOLS))
_spec = importlib.util.spec_from_file_location("update_py_words", TOOLS / "update-py-words.py")
update = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(update)


def fake_python(folder: Path, name: str, new: bool) -> None:
    """A stand-in for a Python in FOLDER: new enough or not."""
    path = folder / name
    path.write_text(f"#!/bin/sh\nexit {0 if new else 1}\n")
    path.chmod(path.stat().st_mode | stat.S_IXUSR)


@unittest.skipIf(sys.platform == "win32", "shell stand-ins")
class FdroidPythonTests(unittest.TestCase):
    def setUp(self):
        self.bin = Path(tempfile.mkdtemp(prefix="fdroid-python-"))
        self.addCleanup(shutil.rmtree, self.bin, True)

    def choose(self, version=(3, 13, 0)):
        # solo los Python de mentira en el PATH
        with mock.patch.object(update.sys, "version_info", version), \
                mock.patch.dict(os.environ, {"PATH": str(self.bin)}):
            return update.fdroid_python()

    def test_this_one_when_new_enough(self):
        self.assertEqual(self.choose((3, 14, 0)), sys.executable)

    def test_the_system_python3(self):
        fake_python(self.bin, "python3", new=True)
        self.assertEqual(self.choose(), str(self.bin / "python3"))

    def test_a_newer_one_when_python3_is_old(self):
        # python3 is the old one: python3.14 is taken
        fake_python(self.bin, "python3", new=False)
        fake_python(self.bin, "python3.14", new=True)
        self.assertEqual(self.choose(), str(self.bin / "python3.14"))

    def test_none(self):
        fake_python(self.bin, "python3", new=False)
        self.assertIsNone(self.choose())


if __name__ == "__main__":
    unittest.main()
