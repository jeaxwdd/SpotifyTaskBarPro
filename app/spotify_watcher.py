"""
Spotify Mini Bar - Auto Watcher
Tiny background process (ctypes only, no Qt -> a few MB RAM).
When "Auto: follow Spotify" is enabled it runs at Windows login and launches
the mini bar whenever Spotify starts. The bar closes itself when Spotify exits.
Exits on its own as soon as the option is turned off.
"""

import ctypes
import json
import os
import sys
import time
from ctypes import wintypes

APP_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_FILE = os.path.join(APP_DIR, "config.json")
BAR_SCRIPT = os.path.join(APP_DIR, "spotify_bar.py")
BAR_MUTEX = "SpotifyMiniBar_Global_Mutex"
WATCHER_MUTEX = "SpotifyMiniBar_Watcher_Mutex"
RUN_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"
RUN_NAME = "SpotifyMiniBarAuto"

kernel32 = ctypes.windll.kernel32
shell32 = ctypes.windll.shell32
kernel32.CreateToolhelp32Snapshot.restype = wintypes.HANDLE
kernel32.OpenMutexW.restype = wintypes.HANDLE
kernel32.CreateMutexW.restype = wintypes.HANDLE
INVALID_HANDLE = wintypes.HANDLE(-1).value


class PROCESSENTRY32W(ctypes.Structure):
    _fields_ = [
        ("dwSize", wintypes.DWORD), ("cntUsage", wintypes.DWORD),
        ("th32ProcessID", wintypes.DWORD), ("th32DefaultHeapID", ctypes.c_size_t),
        ("th32ModuleID", wintypes.DWORD), ("cntThreads", wintypes.DWORD),
        ("th32ParentProcessID", wintypes.DWORD), ("pcPriClassBase", ctypes.c_long),
        ("dwFlags", wintypes.DWORD), ("szExeFile", ctypes.c_wchar * 260),
    ]


def spotify_running(exe="spotify.exe"):
    snap = kernel32.CreateToolhelp32Snapshot(0x00000002, 0)  # TH32CS_SNAPPROCESS
    if not snap or snap == INVALID_HANDLE:
        return False
    try:
        entry = PROCESSENTRY32W()
        entry.dwSize = ctypes.sizeof(PROCESSENTRY32W)
        ok = kernel32.Process32FirstW(snap, ctypes.byref(entry))
        while ok:
            if entry.szExeFile.lower() == exe:
                return True
            ok = kernel32.Process32NextW(snap, ctypes.byref(entry))
        return False
    finally:
        kernel32.CloseHandle(snap)


def mutex_exists(name):
    h = kernel32.OpenMutexW(0x00100000, False, name)  # SYNCHRONIZE
    if h:
        kernel32.CloseHandle(h)
        return True
    return False


def pythonw_exe():
    exe_dir = os.path.dirname(sys.executable)
    candidate = os.path.join(exe_dir, "pythonw.exe")
    return candidate if os.path.exists(candidate) else sys.executable


def start_hidden(script):
    shell32.ShellExecuteW(None, "open", pythonw_exe(), f'"{script}"', APP_DIR, 0)


def auto_enabled():
    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            return bool(json.load(f).get("auto_spotify", False))
    except Exception:
        return False


def set_autostart(enabled):
    """Registers / removes the watcher in HKCU Run (no admin needed)."""
    import winreg
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_KEY, 0, winreg.KEY_SET_VALUE) as key:
        if enabled:
            cmd = f'"{pythonw_exe()}" "{os.path.abspath(__file__)}"'
            winreg.SetValueEx(key, RUN_NAME, 0, winreg.REG_SZ, cmd)
        else:
            try:
                winreg.DeleteValue(key, RUN_NAME)
            except FileNotFoundError:
                pass


def ensure_watcher():
    if not mutex_exists(WATCHER_MUTEX):
        start_hidden(os.path.abspath(__file__))


def main():
    mutex = kernel32.CreateMutexW(None, False, WATCHER_MUTEX)
    if kernel32.GetLastError() == 183:  # ERROR_ALREADY_EXISTS
        return
    was_running = False  # Spotify already open at login counts as "just started"
    try:
        while auto_enabled():
            running = spotify_running()
            # Launch only on the Spotify start edge, so quitting the bar manually is respected
            if running and not was_running and not mutex_exists(BAR_MUTEX):
                start_hidden(BAR_SCRIPT)
            was_running = running
            time.sleep(2.0)
    finally:
        if mutex:
            kernel32.CloseHandle(mutex)


if __name__ == "__main__":
    main()
