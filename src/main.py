import ctypes
import time

import pyperclip

from convert import convert
from keyboard import foreground_window, press_ctrl, wait_until_ready

COPY_TIMEOUT = 1.0  # 선택 텍스트가 클립보드에 복사되기를 기다리는 최대 시간(초)
POLL_INTERVAL = 0.01
PASTE_DELAY = 0.3  # 대상 앱이 붙여넣기를 끝낼 때까지 기다리는 시간(초)


def clipboard_sequence():
    """클립보드 내용이 바뀔 때마다 증가하는 Windows 일련번호"""
    return ctypes.windll.user32.GetClipboardSequenceNumber()


def copy_selected_text():
    """선택된 텍스트를 복사해 반환. 선택된 텍스트가 없으면 빈 문자열 반환"""
    before = clipboard_sequence()
    press_ctrl('c')

    deadline = time.monotonic() + COPY_TIMEOUT
    while True:
        # 일련번호가 그대로면 아직 복사되지 않은 것이므로 기존 내용을 읽지 않는다
        if clipboard_sequence() != before:
            text = pyperclip.paste()
            if text:
                return text
        if time.monotonic() >= deadline:
            return ""
        time.sleep(POLL_INTERVAL)


def get_selected_text_and_replace_with_converted():
    """선택된 텍스트를 변환된 텍스트로 대체. 선택된 텍스트가 없으면 False 반환"""
    if not wait_until_ready():
        print("입력할 창이 준비되지 않았습니다.")
        return False

    window = foreground_window()
    original_clipboard = pyperclip.paste()
    before = clipboard_sequence()

    try:
        selected_text = copy_selected_text()
        if not selected_text:
            print("선택된 텍스트가 없습니다.")
            return False

        converted_text = convert(selected_text)
        if converted_text != selected_text:
            # 복사하는 동안 다른 창으로 옮겨 갔다면 붙여넣지 않는다
            if not wait_until_ready() or foreground_window() != window:
                print("창이 바뀌어 변환을 취소했습니다.")
                return False
            pyperclip.copy(converted_text)
            press_ctrl('v')
            time.sleep(PASTE_DELAY)
        return True
    finally:
        # 클립보드를 건드린 경우에만 복원 (이미지 등을 불필요하게 지우지 않도록)
        if clipboard_sequence() != before:
            pyperclip.copy(original_clipboard)


def main():
    try:
        if get_selected_text_and_replace_with_converted():
            print("텍스트가 성공적으로 변환되었습니다.")
    except Exception as e:
        print(f"오류가 발생했습니다: {e}")


if __name__ == "__main__":
    main()
