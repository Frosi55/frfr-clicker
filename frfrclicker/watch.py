import ctypes
import threading
from ctypes import wintypes as W

from . import keys, native
from .native import gdi32, kernel32, user32

WH_KEYBOARD_LL = 13
WH_MOUSE_LL = 14
WM_KEYDOWN, WM_KEYUP, WM_SYSKEYDOWN, WM_SYSKEYUP = 0x100, 0x101, 0x104, 0x105
WM_MOUSEMOVE = 0x200
WM_LBUTTONDOWN, WM_LBUTTONUP = 0x201, 0x202
WM_RBUTTONDOWN, WM_RBUTTONUP = 0x204, 0x205
WM_MBUTTONDOWN, WM_MBUTTONUP = 0x207, 0x208
WM_XBUTTONDOWN, WM_XBUTTONUP = 0x20B, 0x20C
WM_PAINT = 0x0F
WM_TIMER = 0x113
WM_QUIT = 0x12
WM_APP_UPDATE = 0x8001
LLKHF_ALTDOWN = 0x20
VK_TAB, VK_ESCAPE = 0x09, 0x1B

WS_POPUP = 0x80000000
EX_STYLE = 0x8 | 0x80 | 0x80000 | 0x20 | 0x08000000
HWND_TOPMOST = W.HWND(-1)
SWP_NOACTIVATE, SWP_SHOWWINDOW, SWP_HIDEWINDOW = 0x10, 0x40, 0x80
SPI_GETWORKAREA = 0x30
DT_FLAGS = 0x1 | 0x4 | 0x20

GREEN = 0x5AA31F
RED = 0x3A3AC8
CORNER = 3


class Watcher:
    def __init__(self, engine, settings_ref):
        self.engine = engine
        self._settings = settings_ref
        self._thread = None
        self._tid = 0
        self._hooks = []
        self._procs = []
        self._hwnd = None
        self._held = set()
        self._swallow_up = set()
        self.capture = None
        self.captured = None
        self.picking = False
        self.picked = None
        self._ready = threading.Event()
        self._size = None
        self._font = None

    def start(self):
        self._thread = threading.Thread(target=self._loop, daemon=True)
        self._thread.start()
        self._ready.wait(3)

    def close(self):
        if self._tid:
            user32.PostThreadMessageW(self._tid, WM_QUIT, 0, 0)

    def refresh(self):
        if self._hwnd:
            user32.PostMessageW(self._hwnd, WM_APP_UPDATE, 0, 0)

    def begin_capture(self, target):
        self.captured = None
        self.picking = False
        self.capture = target

    def cancel_capture(self):
        self.capture = None

    def begin_pick(self):
        self.picked = None
        self.capture = None
        self.picking = True

    def cancel_pick(self):
        self.picking = False

    def _hotkey(self, code, down):
        s = self._settings()
        if code != s["hotkey"]:
            return False
        if down:
            if code in self._held:
                return True
            self._held.add(code)
            if s["hotkey_mode"] == "hold":
                self.engine.start()
            else:
                self.engine.toggle("hotkey")
        else:
            self._held.discard(code)
            if s["hotkey_mode"] == "hold":
                self.engine.stop("released")
        return True

    def _on_key(self, n, wparam, lparam):
        if n == 0:
            info = ctypes.cast(lparam, ctypes.POINTER(native.KBDLLHOOKSTRUCT)).contents
            if info.dwExtraInfo != native.MARK:
                down = wparam in (WM_KEYDOWN, WM_SYSKEYDOWN)
                code = f"k{info.vkCode}"
                if down and info.vkCode == VK_TAB and info.flags & LLKHF_ALTDOWN:
                    self.engine.stop("alttab")
                if self.capture:
                    if down:
                        if info.vkCode == VK_ESCAPE:
                            self.captured = {"target": self.capture, "code": None}
                            self.capture = None
                        elif keys.valid(code, self.capture == "hotkey"):
                            self.captured = {"target": self.capture, "code": code}
                            self.capture = None
                        self._swallow_up.add(code)
                        return 1
                elif self.picking and down and info.vkCode == VK_ESCAPE:
                    self.picking = False
                    self._swallow_up.add(code)
                    return 1
                elif not down and code in self._swallow_up:
                    self._swallow_up.discard(code)
                    return 1
                elif self._hotkey(code, down):
                    return 1
        return user32.CallNextHookEx(None, n, wparam, lparam)

    def _on_mouse(self, n, wparam, lparam):
        if n == 0:
            info = ctypes.cast(lparam, ctypes.POINTER(native.MSLLHOOKSTRUCT)).contents
            if info.dwExtraInfo != native.MARK:
                if wparam == WM_MOUSEMOVE:
                    if 0 <= info.pt.x <= CORNER and 0 <= info.pt.y <= CORNER and self.engine.running():
                        self.engine.stop("corner")
                    return user32.CallNextHookEx(None, n, wparam, lparam)
                button = None
                down = wparam in (WM_LBUTTONDOWN, WM_RBUTTONDOWN, WM_MBUTTONDOWN, WM_XBUTTONDOWN)
                if wparam in (WM_MBUTTONDOWN, WM_MBUTTONUP):
                    button = "mmiddle"
                elif wparam in (WM_XBUTTONDOWN, WM_XBUTTONUP):
                    button = "mx1" if (info.mouseData >> 16) & 0xFFFF == 1 else "mx2"
                elif wparam in (WM_LBUTTONDOWN, WM_LBUTTONUP):
                    button = "mleft"
                elif wparam in (WM_RBUTTONDOWN, WM_RBUTTONUP):
                    button = "mright"
                if button:
                    if self.picking and down:
                        if button == "mleft":
                            self.picked = {"x": info.pt.x, "y": info.pt.y}
                        self.picking = False
                        self._swallow_up.add(button)
                        return 1
                    if self.capture == "hotkey" and down and button in ("mmiddle", "mx1", "mx2"):
                        self.captured = {"target": "hotkey", "code": button}
                        self.capture = None
                        self._swallow_up.add(button)
                        return 1
                    if not down and button in self._swallow_up:
                        self._swallow_up.discard(button)
                        return 1
                    if button in ("mmiddle", "mx1", "mx2") and not self.capture and self._hotkey(button, down):
                        return 1
        return user32.CallNextHookEx(None, n, wparam, lparam)

    def _place(self):
        s = self._settings()
        if not s["overlay"]:
            user32.SetWindowPos(self._hwnd, HWND_TOPMOST, 0, 0, 0, 0, SWP_NOACTIVATE | SWP_HIDEWINDOW | 0x1 | 0x2)
            return
        area = W.RECT()
        user32.SystemParametersInfoW(SPI_GETWORKAREA, 0, ctypes.byref(area), 0)
        k = native.scale()
        w, h, m = int(92 * k), int(30 * k), int(12 * k)
        x = area.left + m if s["corner"] in ("tl", "bl") else area.right - w - m
        y = area.top + m if s["corner"] in ("tl", "tr") else area.bottom - h - m
        if s["corner"] == "tl":
            y += int(10 * k)
        if (w, h) != self._size:
            self._size = (w, h)
            user32.SetWindowRgn(self._hwnd, gdi32.CreateRoundRectRgn(0, 0, w + 1, h + 1, int(10 * k), int(10 * k)), True)
            if self._font:
                gdi32.DeleteObject(self._font)
            self._font = gdi32.CreateFontW(-int(13 * k), 0, 0, 0, 700, 0, 0, 0, 0, 0, 0, 5, 0, "Segoe UI")
        user32.SetWindowPos(self._hwnd, HWND_TOPMOST, x, y, w, h, SWP_NOACTIVATE | SWP_SHOWWINDOW)

    def _paint(self, hwnd):
        ps = native.PAINTSTRUCT()
        hdc = user32.BeginPaint(hwnd, ctypes.byref(ps))
        if not self._size:
            user32.EndPaint(hwnd, ctypes.byref(ps))
            return
        active = self.engine.phase == "running"
        rect = W.RECT(0, 0, *self._size)
        brush = gdi32.CreateSolidBrush(GREEN if active else RED)
        user32.FillRect(hdc, ctypes.byref(rect), brush)
        gdi32.DeleteObject(brush)
        old = gdi32.SelectObject(hdc, self._font)
        gdi32.SetBkMode(hdc, 1)
        gdi32.SetTextColor(hdc, 0xFFFFFF)
        user32.DrawTextW(hdc, "ACTIVE" if active else "OFF", -1, ctypes.byref(rect), DT_FLAGS)
        gdi32.SelectObject(hdc, old)
        user32.EndPaint(hwnd, ctypes.byref(ps))

    def _wndproc(self, hwnd, msg, wparam, lparam):
        if msg == WM_PAINT:
            self._paint(hwnd)
            return 0
        if msg == WM_APP_UPDATE or msg == WM_TIMER:
            self._place()
            user32.InvalidateRect(hwnd, None, False)
            return 0
        return user32.DefWindowProcW(hwnd, msg, wparam, lparam)

    def _loop(self):
        self._tid = kernel32.GetCurrentThreadId()
        module = kernel32.GetModuleHandleW(None)
        key_proc = native.HOOKPROC(self._on_key)
        mouse_proc = native.HOOKPROC(self._on_mouse)
        wnd_proc = native.WNDPROC(self._wndproc)
        self._procs = [key_proc, mouse_proc, wnd_proc]
        self._hooks = [
            user32.SetWindowsHookExW(WH_KEYBOARD_LL, key_proc, module, 0),
            user32.SetWindowsHookExW(WH_MOUSE_LL, mouse_proc, module, 0),
        ]
        cls = native.WNDCLASSW()
        cls.lpfnWndProc = wnd_proc
        cls.hInstance = module
        cls.lpszClassName = "FrFrClickerState"
        user32.RegisterClassW(ctypes.byref(cls))
        self._hwnd = user32.CreateWindowExW(EX_STYLE, cls.lpszClassName, "FrFr Clicker state", WS_POPUP, 0, 0, 92, 30, None, None, module, None)
        user32.SetLayeredWindowAttributes(self._hwnd, 0, 235, 2)
        self._place()
        user32.SetTimer(self._hwnd, 1, 1000, None)
        self._ready.set()
        msg = W.MSG()
        while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
            user32.TranslateMessage(ctypes.byref(msg))
            user32.DispatchMessageW(ctypes.byref(msg))
        for hook in self._hooks:
            if hook:
                user32.UnhookWindowsHookEx(hook)
        if self._hwnd:
            user32.DestroyWindow(self._hwnd)
