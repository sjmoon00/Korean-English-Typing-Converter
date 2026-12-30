import ctypes
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import keyboard


class KeyboardTest(unittest.TestCase):
    def test_input_struct_size(self):
        self.assertEqual(ctypes.sizeof(keyboard.INPUT), 40 if ctypes.sizeof(ctypes.c_void_p) == 8 else 28)

    def test_is_ready(self):
        cases = [
            ("notepad.exe", 0, True),
            ("", 0, True),
            (None, 0, False),
            ("powertoys.powerlauncher.exe", 0, False),
            ("notepad.exe", -0x8000, False),  # 키가 눌려 있음
        ]
        for name, state, expected in cases:
            with self.subTest(name=name, state=state), mock.patch.object(
                keyboard, "foreground_process_name", return_value=name
            ), mock.patch.object(keyboard, "user32") as user32:
                user32.GetAsyncKeyState.return_value = state
                self.assertEqual(keyboard.is_ready(), expected)

    def test_wait_until_ready_times_out(self):
        with mock.patch.object(keyboard, "is_ready", return_value=False):
            self.assertFalse(keyboard.wait_until_ready(timeout=0.02))


if __name__ == "__main__":
    unittest.main()
