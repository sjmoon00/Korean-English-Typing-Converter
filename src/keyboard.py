"""Windows 키 입력. 시작 시간을 줄이기 위해 외부 라이브러리 없이 Win32 API를 직접 호출한다."""
import ctypes
import time
from ctypes import wintypes

VK_CONTROL = 0x11
# 눌린 채로 Ctrl+C를 보내면 다른 단축키가 되거나 선택 영역이 지워질 수 있는 키
# (Enter, Shift, Ctrl, Alt, 왼쪽/오른쪽 Win)
BLOCKING_KEYS = (0x0D, 0x10, VK_CONTROL, 0x12, 0x5B, 0x5C)
# 실행 직후 아직 포커스를 갖고 있을 수 있는 PowerToys Run / 명령 팔레트
LAUNCHERS = ("powertoys.powerlauncher.exe", "microsoft.cmdpal.ui.exe")

INPUT_KEYBOARD = 1
KEYEVENTF_KEYUP = 0x0002
PROCESS_QUERY_LIMITED_INFORMATION = 0x1000

user32 = ctypes.WinDLL("user32", use_last_error=True)
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)


class KEYBDINPUT(ctypes.Structure):
    _fields_ = [
        ("wVk", wintypes.WORD),
        ("wScan", wintypes.WORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ctypes.c_size_t),
    ]


class MOUSEINPUT(ctypes.Structure):  # 사용하지 않지만 INPUT 구조체의 크기를 맞추는 데 필요
    _fields_ = [
        ("dx", wintypes.LONG),
        ("dy", wintypes.LONG),
        ("mouseData", wintypes.DWORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ctypes.c_size_t),
    ]


class INPUTUNION(ctypes.Union):
    _fields_ = [("ki", KEYBDINPUT), ("mi", MOUSEINPUT)]


class INPUT(ctypes.Structure):
    _fields_ = [("type", wintypes.DWORD), ("u", INPUTUNION)]


user32.SendInput.argtypes = [wintypes.UINT, ctypes.POINTER(INPUT), ctypes.c_int]
user32.SendInput.restype = wintypes.UINT
user32.MapVirtualKeyW.argtypes = [wintypes.UINT, wintypes.UINT]
user32.MapVirtualKeyW.restype = wintypes.UINT
user32.GetAsyncKeyState.argtypes = [ctypes.c_int]
user32.GetAsyncKeyState.restype = wintypes.SHORT
user32.GetForegroundWindow.argtypes = []
user32.GetForegroundWindow.restype = wintypes.HWND
user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
user32.GetWindowThreadProcessId.restype = wintypes.DWORD
kernel32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
kernel32.OpenProcess.restype = wintypes.HANDLE
kernel32.QueryFullProcessImageNameW.argtypes = [
    wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR, ctypes.POINTER(wintypes.DWORD)
]
kernel32.QueryFullProcessImageNameW.restype = wintypes.BOOL
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.CloseHandle.restype = wintypes.BOOL


def send_keys(events):
    """(가상 키 코드, 플래그) 목록을 한 번에 전송"""
    inputs = (INPUT * len(events))(*(
        INPUT(INPUT_KEYBOARD, INPUTUNION(ki=KEYBDINPUT(vk, user32.MapVirtualKeyW(vk, 0), flags, 0, 0)))
        for vk, flags in events
    ))
    if user32.SendInput(len(inputs), inputs, ctypes.sizeof(INPUT)) != len(inputs):
        raise ctypes.WinError(ctypes.get_last_error())


def press_ctrl(key):
    """Ctrl+key 입력"""
    vk = ord(key.upper())
    send_keys([(VK_CONTROL, 0), (vk, 0), (vk, KEYEVENTF_KEYUP), (VK_CONTROL, KEYEVENTF_KEYUP)])


def foreground_window():
    """포커스를 가진 창의 핸들"""
    return user32.GetForegroundWindow()


def foreground_process_name():
    """포커스를 가진 창의 실행 파일 이름(소문자). 포커스를 가진 창이 없으면 None, 알 수 없으면 빈 문자열"""
    hwnd = foreground_window()
    if not hwnd:
        return None
    pid = wintypes.DWORD()
    user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
    handle = kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
    if not handle:
        return ""
    try:
        path = ctypes.create_unicode_buffer(1024)
        size = wintypes.DWORD(len(path))
        if not kernel32.QueryFullProcessImageNameW(handle, 0, path, ctypes.byref(size)):
            return ""
        return path.value.rsplit("\\", 1)[-1].lower()
    finally:
        kernel32.CloseHandle(handle)


def is_ready():
    """원래 앱으로 포커스가 돌아왔고, 방해되는 키가 눌려 있지 않은지 확인"""
    if any(user32.GetAsyncKeyState(vk) & 0x8000 for vk in BLOCKING_KEYS):
        return False
    name = foreground_process_name()
    return name is not None and name not in LAUNCHERS


def wait_until_ready(timeout=2.0, interval=0.01):
    """입력을 보내도 될 때까지 대기. 시간 안에 준비되지 않으면 False 반환"""
    deadline = time.monotonic() + timeout
    while not is_ready():
        if time.monotonic() >= deadline:
            return False
        time.sleep(interval)
    return True
