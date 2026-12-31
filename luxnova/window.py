"""Visible Windows game client, in physical screen pixels."""

import ctypes
from pathlib import PureWindowsPath

from PIL import ImageGrab
import win32api
import win32con
import win32gui
import win32process

from .login import SIZE


class GameWindow:
    def __init__(self):
        # Use physical coordinates even on displays with different scaling.
        if not ctypes.windll.user32.SetThreadDpiAwarenessContext(ctypes.c_void_p(-4)):
            raise RuntimeError("Could not enable per-monitor DPI awareness.")
        self.handle = win32gui.GetForegroundWindow()
        if not self.handle:
            raise RuntimeError("Focus GamesPlayAssist before starting.")
        _, pid = win32process.GetWindowThreadProcessId(self.handle)
        access = win32con.PROCESS_QUERY_INFORMATION | win32con.PROCESS_VM_READ
        process = win32api.OpenProcess(access, False, pid)
        try:
            name = PureWindowsPath(win32process.GetModuleFileNameEx(process, 0)).name
        finally:
            process.Close()
        if name.lower() != "gamesplayassist.exe":
            raise RuntimeError(f"Expected GamesPlayAssist.exe in focus, found {name}.")
        self.bounds = self.client_bounds()

    def client_bounds(self):
        if win32gui.GetForegroundWindow() != self.handle or win32gui.IsIconic(self.handle):
            raise RuntimeError("Game window lost focus.")
        _, _, width, height = win32gui.GetClientRect(self.handle)
        left, top = win32gui.ClientToScreen(self.handle, (0, 0))
        return left, top, left + width, top + height

    def capture(self):
        if self.client_bounds() != self.bounds:
            raise RuntimeError("Game window moved or resized.")
        return ImageGrab.grab(bbox=self.bounds, all_screens=True)

    def click(self, x, y):
        left, top, right, bottom = self.bounds
        point = (left + round(x * (right - left) / SIZE[0]),
                 top + round(y * (bottom - top) / SIZE[1]))
        if self.client_bounds() != self.bounds or win32gui.WindowFromPoint(point) != self.handle:
            raise RuntimeError("Game window moved or the click target is covered.")
        win32api.SetCursorPos(point)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0)
