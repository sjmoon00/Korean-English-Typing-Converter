import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import main


class FakeDesktop:
    """실제 키 입력과 클립보드를 대신하는 가짜 환경"""

    def __init__(self, clipboard, selection, copy_delay=0, paste_error=None, ready=True, windows=(1, 1)):
        self.windows = iter(windows)
        self.ready = ready
        self.clipboard = clipboard
        self.selection = selection
        self.copy_delay = copy_delay
        self.paste_error = paste_error
        self.seq = 1
        self.now = 0.0
        self.pending_at = None
        self.pasted = []

    def set_clipboard(self, text):
        self.clipboard = text
        self.seq += 1

    def press_ctrl(self, key):
        if key == "c" and self.selection:
            self.pending_at = self.now + self.copy_delay
        elif key == "v":
            if self.paste_error:
                raise self.paste_error
            self.pasted.append(self.clipboard)

    def sequence(self):
        if self.pending_at is not None and self.now >= self.pending_at:
            self.pending_at = None
            self.set_clipboard(self.selection)
        return self.seq

    def sleep(self, seconds):
        self.now += seconds

    def run(self):
        with mock.patch.multiple(
            main, clipboard_sequence=self.sequence, press_ctrl=self.press_ctrl,
            wait_until_ready=lambda: self.ready,
            foreground_window=lambda: next(self.windows), print=mock.Mock(), create=True
        ), mock.patch.multiple(
            main.pyperclip, paste=lambda: self.clipboard, copy=self.set_clipboard
        ), mock.patch.multiple(main.time, sleep=self.sleep, monotonic=lambda: self.now):
            return main.get_selected_text_and_replace_with_converted()


class MainTest(unittest.TestCase):
    def test_replaces_selection_and_restores_clipboard(self):
        desktop = FakeDesktop("기존", "dkssud")
        self.assertTrue(desktop.run())
        self.assertEqual(desktop.pasted, ["안녕"])
        self.assertEqual(desktop.clipboard, "기존")

    def test_waits_for_slow_copy(self):
        desktop = FakeDesktop("기존", "dkssud", copy_delay=0.5)
        self.assertTrue(desktop.run())
        self.assertEqual(desktop.pasted, ["안녕"])

    def test_no_selection_leaves_everything_untouched(self):
        desktop = FakeDesktop("dkssud", "")
        self.assertFalse(desktop.run())
        self.assertEqual(desktop.pasted, [])
        self.assertEqual(desktop.seq, 1)

    def test_does_nothing_when_target_is_not_ready(self):
        desktop = FakeDesktop("기존", "dkssud", ready=False)
        self.assertFalse(desktop.run())
        self.assertEqual(desktop.pasted, [])
        self.assertEqual(desktop.seq, 1)

    def test_does_not_paste_into_another_window(self):
        desktop = FakeDesktop("기존", "dkssud", windows=(1, 2))
        self.assertFalse(desktop.run())
        self.assertEqual(desktop.pasted, [])
        self.assertEqual(desktop.clipboard, "기존")

    def test_does_not_paste_when_nothing_to_convert(self):
        desktop = FakeDesktop("기존", "123")
        self.assertTrue(desktop.run())
        self.assertEqual(desktop.pasted, [])
        self.assertEqual(desktop.clipboard, "기존")

    def test_restores_clipboard_when_paste_fails(self):
        desktop = FakeDesktop("기존", "dkssud", paste_error=RuntimeError("fail"))
        with self.assertRaises(RuntimeError):
            desktop.run()
        self.assertEqual(desktop.clipboard, "기존")


if __name__ == "__main__":
    unittest.main()
