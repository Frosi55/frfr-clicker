import ctypes
import os
from ctypes import wintypes as W

user32 = ctypes.WinDLL("user32", use_last_error=True)
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
gdi32 = ctypes.WinDLL("gdi32", use_last_error=True)
winmm = ctypes.WinDLL("winmm")

ULONG_PTR = ctypes.c_size_t
LRESULT = ctypes.c_ssize_t
MARK = 0x46724672

INPUT_MOUSE = 0
INPUT_KEYBOARD = 1
KEYEVENTF_EXTENDEDKEY = 0x1
KEYEVENTF_KEYUP = 0x2

MOUSE_FLAGS = {
    "left": (0x2, 0x4),
    "right": (0x8, 0x10),
    "middle": (0x20, 0x40),
}

EXTENDED = {0x21, 0x22, 0x23, 0x24, 0x25, 0x26, 0x27, 0x28, 0x2D, 0x2E, 0x6F, 0x90, 0xA3, 0xA5}


class MOUSEINPUT(ctypes.Structure):
    _fields_ = [("dx", W.LONG), ("dy", W.LONG), ("mouseData", W.DWORD), ("dwFlags", W.DWORD), ("time", W.DWORD), ("dwExtraInfo", ULONG_PTR)]


class KEYBDINPUT(ctypes.Structure):
    _fields_ = [("wVk", W.WORD), ("wScan", W.WORD), ("dwFlags", W.DWORD), ("time", W.DWORD), ("dwExtraInfo", ULONG_PTR)]


class HARDWAREINPUT(ctypes.Structure):
    _fields_ = [("uMsg", W.DWORD), ("wParamL", W.WORD), ("wParamH", W.WORD)]


class _INPUTUNION(ctypes.Union):
    _fields_ = [("mi", MOUSEINPUT), ("ki", KEYBDINPUT), ("hi", HARDWAREINPUT)]


class INPUT(ctypes.Structure):
    _fields_ = [("type", W.DWORD), ("u", _INPUTUNION)]


class KBDLLHOOKSTRUCT(ctypes.Structure):
    _fields_ = [("vkCode", W.DWORD), ("scanCode", W.DWORD), ("flags", W.DWORD), ("time", W.DWORD), ("dwExtraInfo", ULONG_PTR)]


class MSLLHOOKSTRUCT(ctypes.Structure):
    _fields_ = [("pt", W.POINT), ("mouseData", W.DWORD), ("flags", W.DWORD), ("time", W.DWORD), ("dwExtraInfo", ULONG_PTR)]


class PAINTSTRUCT(ctypes.Structure):
    _fields_ = [("hdc", W.HDC), ("fErase", W.BOOL), ("rcPaint", W.RECT), ("fRestore", W.BOOL), ("fIncUpdate", W.BOOL), ("rgbReserved", ctypes.c_byte * 32)]


HOOKPROC = ctypes.WINFUNCTYPE(LRESULT, ctypes.c_int, W.WPARAM, W.LPARAM)
WNDPROC = ctypes.WINFUNCTYPE(LRESULT, W.HWND, W.UINT, W.WPARAM, W.LPARAM)


class WNDCLASSW(ctypes.Structure):
    _fields_ = [
        ("style", W.UINT), ("lpfnWndProc", WNDPROC), ("cbClsExtra", ctypes.c_int), ("cbWndExtra", ctypes.c_int),
        ("hInstance", W.HINSTANCE), ("hIcon", W.HICON), ("hCursor", W.HANDLE), ("hbrBackground", W.HBRUSH),
        ("lpszMenuName", W.LPCWSTR), ("lpszClassName", W.LPCWSTR),
    ]


user32.SendInput.argtypes = (W.UINT, ctypes.POINTER(INPUT), ctypes.c_int)
user32.SendInput.restype = W.UINT
user32.GetCursorPos.argtypes = (ctypes.POINTER(W.POINT),)
user32.SetCursorPos.argtypes = (ctypes.c_int, ctypes.c_int)
user32.MapVirtualKeyW.argtypes = (W.UINT, W.UINT)
user32.MapVirtualKeyW.restype = W.UINT
user32.SetWindowsHookExW.argtypes = (ctypes.c_int, HOOKPROC, W.HINSTANCE, W.DWORD)
user32.SetWindowsHookExW.restype = W.HHOOK
user32.CallNextHookEx.argtypes = (W.HHOOK, ctypes.c_int, W.WPARAM, W.LPARAM)
user32.CallNextHookEx.restype = LRESULT
user32.UnhookWindowsHookEx.argtypes = (W.HHOOK,)
user32.GetMessageW.argtypes = (ctypes.POINTER(W.MSG), W.HWND, W.UINT, W.UINT)
user32.TranslateMessage.argtypes = (ctypes.POINTER(W.MSG),)
user32.DispatchMessageW.argtypes = (ctypes.POINTER(W.MSG),)
user32.DispatchMessageW.restype = LRESULT
user32.PostThreadMessageW.argtypes = (W.DWORD, W.UINT, W.WPARAM, W.LPARAM)
user32.PostMessageW.argtypes = (W.HWND, W.UINT, W.WPARAM, W.LPARAM)
user32.DefWindowProcW.argtypes = (W.HWND, W.UINT, W.WPARAM, W.LPARAM)
user32.DefWindowProcW.restype = LRESULT
user32.RegisterClassW.argtypes = (ctypes.POINTER(WNDCLASSW),)
user32.RegisterClassW.restype = W.ATOM
user32.CreateWindowExW.argtypes = (W.DWORD, W.LPCWSTR, W.LPCWSTR, W.DWORD, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, W.HWND, W.HMENU, W.HINSTANCE, W.LPVOID)
user32.CreateWindowExW.restype = W.HWND
user32.ShowWindow.argtypes = (W.HWND, ctypes.c_int)
user32.SetWindowPos.argtypes = (W.HWND, W.HWND, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, W.UINT)
user32.SetLayeredWindowAttributes.argtypes = (W.HWND, W.COLORREF, ctypes.c_ubyte, W.DWORD)
user32.SetWindowRgn.argtypes = (W.HWND, W.HRGN, W.BOOL)
user32.BeginPaint.argtypes = (W.HWND, ctypes.POINTER(PAINTSTRUCT))
user32.BeginPaint.restype = W.HDC
user32.EndPaint.argtypes = (W.HWND, ctypes.POINTER(PAINTSTRUCT))
user32.FillRect.argtypes = (W.HDC, ctypes.POINTER(W.RECT), W.HBRUSH)
user32.DrawTextW.argtypes = (W.HDC, W.LPCWSTR, ctypes.c_int, ctypes.POINTER(W.RECT), W.UINT)
user32.InvalidateRect.argtypes = (W.HWND, ctypes.POINTER(W.RECT), W.BOOL)
user32.SetTimer.argtypes = (W.HWND, ULONG_PTR, W.UINT, W.LPVOID)
user32.SystemParametersInfoW.argtypes = (W.UINT, W.UINT, W.LPVOID, W.UINT)
user32.DestroyWindow.argtypes = (W.HWND,)
user32.GetDpiForSystem.restype = W.UINT
kernel32.GetModuleHandleW.argtypes = (W.LPCWSTR,)
kernel32.GetModuleHandleW.restype = W.HMODULE
kernel32.GetCurrentThreadId.restype = W.DWORD
gdi32.CreateSolidBrush.argtypes = (W.COLORREF,)
gdi32.CreateSolidBrush.restype = W.HBRUSH
gdi32.DeleteObject.argtypes = (W.HGDIOBJ,)
gdi32.CreateRoundRectRgn.argtypes = (ctypes.c_int,) * 6
gdi32.CreateRoundRectRgn.restype = W.HRGN
gdi32.CreateFontW.argtypes = (ctypes.c_int,) * 5 + (W.DWORD,) * 8 + (W.LPCWSTR,)
gdi32.CreateFontW.restype = W.HFONT
gdi32.SelectObject.argtypes = (W.HDC, W.HGDIOBJ)
gdi32.SelectObject.restype = W.HGDIOBJ
gdi32.SetBkMode.argtypes = (W.HDC, ctypes.c_int)
gdi32.SetTextColor.argtypes = (W.HDC, W.COLORREF)


user32.WindowFromPoint.argtypes = (W.POINT,)
user32.WindowFromPoint.restype = W.HWND
user32.GetAncestor.argtypes = (W.HWND, W.UINT)
user32.GetAncestor.restype = W.HWND
user32.GetForegroundWindow.restype = W.HWND
user32.GetWindowThreadProcessId.argtypes = (W.HWND, ctypes.POINTER(W.DWORD))


def _ours(hwnd):
    if not hwnd:
        return False
    root = user32.GetAncestor(hwnd, 2) or hwnd
    pid = W.DWORD()
    user32.GetWindowThreadProcessId(root, ctypes.byref(pid))
    return pid.value == os.getpid()


def own_at(x, y):
    return _ours(user32.WindowFromPoint(W.POINT(int(x), int(y))))


def own_focus():
    return _ours(user32.GetForegroundWindow())


EnumProc = ctypes.WINFUNCTYPE(W.BOOL, W.HWND, W.LPARAM)
user32.EnumWindows.argtypes = (EnumProc, W.LPARAM)
user32.GetWindowTextW.argtypes = (W.HWND, W.LPWSTR, ctypes.c_int)
user32.IsWindowVisible.argtypes = (W.HWND,)


def own_window(title):
    found = []

    def check(hwnd, _):
        pid = W.DWORD()
        user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
        if pid.value == os.getpid() and user32.IsWindowVisible(hwnd):
            buf = ctypes.create_unicode_buffer(256)
            user32.GetWindowTextW(hwnd, buf, 256)
            if buf.value == title:
                found.append(hwnd)
                return False
        return True

    user32.EnumWindows(EnumProc(check), 0)
    return found[0] if found else None


def topmost(hwnd, on):
    after = W.HWND(-1 if on else -2)
    user32.SetWindowPos(hwnd, after, 0, 0, 0, 0, 0x1 | 0x2 | 0x10)


def dpi_aware():
    try:
        user32.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))
    except (AttributeError, OSError):
        pass


def scale():
    try:
        return user32.GetDpiForSystem() / 96
    except (AttributeError, OSError):
        return 1.0


def cursor():
    pt = W.POINT()
    user32.GetCursorPos(ctypes.byref(pt))
    return pt.x, pt.y


def move(x, y):
    user32.SetCursorPos(int(x), int(y))


def _send(items):
    arr = (INPUT * len(items))(*items)
    return user32.SendInput(len(items), arr, ctypes.sizeof(INPUT))


def _mouse(flag):
    item = INPUT(type=INPUT_MOUSE)
    item.u.mi = MOUSEINPUT(0, 0, 0, flag, 0, MARK)
    return item


def _key(vk, up):
    flags = KEYEVENTF_KEYUP if up else 0
    if vk in EXTENDED:
        flags |= KEYEVENTF_EXTENDEDKEY
    item = INPUT(type=INPUT_KEYBOARD)
    item.u.ki = KEYBDINPUT(vk, user32.MapVirtualKeyW(vk, 0), flags, 0, MARK)
    return item


def click(button, times=1):
    down, up = MOUSE_FLAGS[button]
    items = []
    for _ in range(times):
        items += [_mouse(down), _mouse(up)]
    return _send(items)


def press(vk):
    return _send([_key(vk, False), _key(vk, True)])


def timer_resolution(on):
    try:
        (winmm.timeBeginPeriod if on else winmm.timeEndPeriod)(1)
    except OSError:
        pass
