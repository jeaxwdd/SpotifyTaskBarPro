"""
Spotify Mini Bar
Sleek, compact, floating Spotify mini player for Windows.
Features:
- Global Hotkey: Alt + N to toggle visibility (show / hide)
- Draggable anywhere on screen with position memory
- Transparency toggle button (normal glass mode / ghost mode with hover reveal)
- Album artwork display (live thumbnail from Spotify)
- Track info with smooth marquee for long titles
- Native media controls: Previous, Play/Pause, Next, Seek on progress bar
- System tray icon with quick actions
"""

import sys
import os
import json
import time
import math
import queue
from collections import deque
import ctypes
from ctypes import wintypes
import asyncio
import gc
import threading
import subprocess
import urllib.parse
from datetime import datetime, timezone

from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QHBoxLayout, QVBoxLayout,
    QSystemTrayIcon, QMenu, QScrollArea, QFrame
)
from PyQt6.QtCore import (
    Qt, QThread, pyqtSignal, QPoint, QPointF, QRect, QRectF,
    QPropertyAnimation, QParallelAnimationGroup, QVariantAnimation, QEasingCurve, QTimer
)
import spotify_watcher as sw

from PyQt6.QtGui import (
    QPainter, QColor, QPen, QBrush, QPixmap, QPainterPath,
    QFont, QFontMetrics, QIcon, QPolygonF, QLinearGradient, QRadialGradient
)

SPOTIFY_GREEN = QColor("#1DB954")


def mix_color(a, b, t):
    """Linear blend between two QColors (t: 0 -> a, 1 -> b)."""
    t = max(0.0, min(1.0, t))
    return QColor(
        int(a.red() + (b.red() - a.red()) * t),
        int(a.green() + (b.green() - a.green()) * t),
        int(a.blue() + (b.blue() - a.blue()) * t),
        int(a.alpha() + (b.alpha() - a.alpha()) * t),
    )


def with_alpha(c, a):
    return QColor(c.red(), c.green(), c.blue(), max(0, min(255, int(a))))

# Windows Media Transport Controls (Native winrt with winsdk fallback)
try:
    import winrt.windows.media.control as _wmc
    import winrt.windows.storage.streams as _wss
    GlobalSystemMediaTransportControlsSessionManager = _wmc.GlobalSystemMediaTransportControlsSessionManager
    GlobalSystemMediaTransportControlsSessionPlaybackStatus = _wmc.GlobalSystemMediaTransportControlsSessionPlaybackStatus
    DataReader = _wss.DataReader
except ImportError:
    from winsdk.windows.media.control import (
        GlobalSystemMediaTransportControlsSessionManager,
        GlobalSystemMediaTransportControlsSessionPlaybackStatus
    )
    from winsdk.windows.storage.streams import DataReader

# Windows API constants for Global Hotkey
user32 = ctypes.windll.user32
WM_HOTKEY = 0x0312
WM_QUIT = 0x0012
MOD_ALT = 0x0001
VK_N = ord('N')
HOTKEY_ID = 4242

# Ensure SetWindowPos 64-bit safe signature
try:
    user32.SetWindowPos.argtypes = [
        wintypes.HWND, wintypes.HWND,
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
        ctypes.c_uint
    ]
    user32.SetWindowPos.restype = wintypes.BOOL
except Exception:
    pass

CONFIG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json")


def change_volume(delta):
    """
    Adjusts Spotify volume by delta (e.g. +0.05 or -0.05) via pycaw (imported on-demand).
    Falls back to system master volume if Spotify session isn't available.
    Returns (percentage_int, target_name_str).
    """
    try:
        import comtypes
        from pycaw.pycaw import AudioUtilities, ISimpleAudioVolume, IAudioEndpointVolume
        comtypes.CoInitialize()
        try:
            sessions = AudioUtilities.GetAllSessions()
            for s in sessions:
                if s.Process and 'spotify' in s.Process.name().lower():
                    vol = s._ctl.QueryInterface(ISimpleAudioVolume)
                    current = vol.GetMasterVolume()
                    new_vol = max(0.0, min(1.0, current + delta))
                    vol.SetMasterVolume(new_vol, None)
                    return int(round(new_vol * 100)), 'Spotify'
            # Fallback to system endpoint
            devices = AudioUtilities.GetSpeakers()
            endpoint = devices.Activate(IAudioEndpointVolume._iid_, comtypes.CLSCTX_ALL, None)
            vol = endpoint.QueryInterface(IAudioEndpointVolume)
            current = vol.GetMasterVolumeLevelScalar()
            new_vol = max(0.0, min(1.0, current + delta))
            vol.SetMasterVolumeLevelScalar(new_vol, None)
            return int(round(new_vol * 100)), 'System'
        finally:
            comtypes.CoUninitialize()
    except Exception:
        return None, None


class ShazamWorker(QThread):
    """
    Runs shazam_helper.py in a dedicated isolated subprocess.
    Leaves 0 MB footprint in Spotify Mini Bar's main process.
    """
    status_updated = pyqtSignal(str)
    song_found = pyqtSignal(dict)
    finished = pyqtSignal()

    def run(self):
        try:
            helper_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shazam_helper.py")
            startupinfo = None
            if sys.platform == 'win32':
                startupinfo = subprocess.STARTUPINFO()
                startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
                startupinfo.wShowWindow = 0

            # Pass PYTHONIOENCODING=utf-8 so Turkish / Unicode song titles always deserialize flawlessly
            env = os.environ.copy()
            env['PYTHONIOENCODING'] = 'utf-8'

            proc = subprocess.Popen(
                [sys.executable, helper_path],
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL,
                startupinfo=startupinfo,
                env=env
            )
            killer = threading.Timer(35.0, proc.kill)  # hard cap: never hang the bar
            killer.start()

            # Helper prints {"status": ...} progress lines, then one final result line
            data = None
            try:
                for raw in proc.stdout:
                    line = raw.decode('utf-8', errors='replace').strip()
                    if not (line.startswith('{') and line.endswith('}')):
                        continue
                    try:
                        msg = json.loads(line)
                    except Exception:
                        continue
                    if 'status' in msg:
                        self.status_updated.emit(msg['status'])
                    else:
                        data = msg
                proc.wait()
            finally:
                killer.cancel()

            if data:
                self.song_found.emit(data)
            else:
                self.song_found.emit({
                    'success': False,
                    'title': 'Track Not Found',
                    'artist': 'No match found'
                })
        except Exception as e:
            self.song_found.emit({
                'success': False,
                'title': 'Error Occurred',
                'artist': str(e)[:30]
            })
        finally:
            self.finished.emit()


def load_config():
    defaults = {
        "x": -1,
        "y": -1,
        "is_transparent": False,
        "opacity_normal": 0.96,
        "opacity_transparent": 0.35,
        "auto_spotify": False
    }
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                defaults.update(data)
        except Exception:
            pass
    return defaults


def save_config(cfg):
    try:
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2)
    except Exception:
        pass


class LyricsWorker(QThread):
    """Fetches song lyrics asynchronously from LRCLIB without blocking the UI."""
    lyrics_loaded = pyqtSignal(dict)  # {"title": ..., "artist": ..., "plain": ..., "synced": ...}

    def __init__(self, title, artist, parent=None):
        super().__init__(parent)
        self.title = title
        self.artist = artist

    def run(self):
        import urllib.request
        import urllib.parse
        cleaned_title = self.title
        for cut in [" - ", " (", " [", " feat.", " ft."]:
            if cut in cleaned_title:
                cleaned_title = cleaned_title.split(cut)[0]
        cleaned_title = cleaned_title.strip()

        cleaned_artist = self.artist.split(",")[0].split("&")[0].strip()

        # 1. Try exact get
        result = None
        try:
            url = f"https://lrclib.net/api/get?track_name={urllib.parse.quote(cleaned_title)}&artist_name={urllib.parse.quote(cleaned_artist)}"
            req = urllib.request.Request(url, headers={"User-Agent": "SpotifyMiniBar/1.0"})
            with urllib.request.urlopen(req, timeout=4.5) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                if data.get("plainLyrics") or data.get("syncedLyrics"):
                    result = {
                        "title": self.title,
                        "artist": self.artist,
                        "plain": data.get("plainLyrics", ""),
                        "synced": data.get("syncedLyrics", "")
                    }
        except Exception:
            pass

        # 2. If not found, try search
        if not result:
            try:
                query = f"{cleaned_title} {cleaned_artist}".strip()
                url = f"https://lrclib.net/api/search?q={urllib.parse.quote(query)}"
                req = urllib.request.Request(url, headers={"User-Agent": "SpotifyMiniBar/1.0"})
                with urllib.request.urlopen(req, timeout=4.5) as resp:
                    items = json.loads(resp.read().decode("utf-8"))
                    for item in items:
                        if item.get("plainLyrics") or item.get("syncedLyrics"):
                            result = {
                                "title": self.title,
                                "artist": self.artist,
                                "plain": item.get("plainLyrics", ""),
                                "synced": item.get("syncedLyrics", "")
                            }
                            break
            except Exception:
                pass

        if not result:
            result = {
                "title": self.title,
                "artist": self.artist,
                "plain": "Lyrics could not be found for this track.\nEnjoy the music!",
                "synced": ""
            }

        self.lyrics_loaded.emit(result)


class HotkeyWorker(QThread):
    """Listens for global Alt + N hotkey using Windows RegisterHotKey in a background message loop."""
    hotkey_pressed = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.thread_id = None
        self._running = True

    def run(self):
        self.thread_id = ctypes.windll.kernel32.GetCurrentThreadId()
        # Register Alt + N
        user32.RegisterHotKey(0, HOTKEY_ID, MOD_ALT, VK_N)
        msg = wintypes.MSG()
        while self._running:
            ret = user32.GetMessageW(ctypes.byref(msg), 0, 0, 0)
            if ret == 0 or ret == -1:
                break
            if msg.message == WM_HOTKEY and msg.wParam == HOTKEY_ID:
                self.hotkey_pressed.emit()
            elif msg.message == WM_QUIT:
                break
        user32.UnregisterHotKey(0, HOTKEY_ID)

    def stop(self):
        self._running = False
        if self.thread_id:
            user32.PostThreadMessageW(self.thread_id, WM_QUIT, 0, 0)
        self.wait(1000)


class SpotifyWorker(QThread):
    """
    Communicates with Windows GlobalSystemMediaTransportControlsSessionManager
    to monitor Spotify track details, cover art, timeline and execute media commands.
    """
    state_updated = pyqtSignal(dict)

    def __init__(self):
        super().__init__()
        self._running = True
        self.cmd_queue = queue.Queue()
        self.last_track_key = None
        self.cached_thumbnail_bytes = None

    def send_command(self, cmd, arg=None):
        self.cmd_queue.put((cmd, arg))

    def stop(self):
        self._running = False
        self.wait(1000)

    def run(self):
        asyncio.run(self._main_loop())

    async def _main_loop(self):
        manager = None
        while self._running:
            try:
                if manager is None:
                    manager = await GlobalSystemMediaTransportControlsSessionManager.request_async()

                # Process any pending control commands first
                while not self.cmd_queue.empty():
                    cmd, arg = self.cmd_queue.get_nowait()
                    await self._execute_command(manager, cmd, arg)

                # Query Spotify session
                sessions = manager.get_sessions()
                spotify_session = None
                for s in sessions:
                    if 'spotify' in s.source_app_user_model_id.lower():
                        spotify_session = s
                        break

                if not spotify_session:
                    self.last_track_key = None
                    self.cached_thumbnail_bytes = None
                    self.state_updated.emit({
                        "is_active": False,
                        "title": "Waiting for Spotify...",
                        "artist": "Open Spotify to play",
                        "album": "",
                        "is_playing": False,
                        "can_play_pause": False,
                        "can_next": False,
                        "can_prev": False,
                        "position_sec": 0.0,
                        "duration_sec": 0.0,
                        "thumbnail_bytes": None
                    })
                else:
                    # Session found, read info
                    pinfo = spotify_session.get_playback_info()
                    is_playing = (pinfo.playback_status == GlobalSystemMediaTransportControlsSessionPlaybackStatus.PLAYING)
                    controls = pinfo.controls

                    # Timeline info
                    tinfo = spotify_session.get_timeline_properties()
                    pos_sec = tinfo.position.total_seconds() if tinfo else 0.0
                    dur_sec = tinfo.end_time.total_seconds() if tinfo else 0.0
                    # Spotify only refreshes the timeline occasionally: add the time elapsed since its last update
                    if is_playing and tinfo:
                        try:
                            drift = (datetime.now(timezone.utc) - tinfo.last_updated_time).total_seconds()
                            if 0 < drift < 3600:
                                pos_sec += drift
                        except Exception:
                            pass
                    if dur_sec > 0:
                        pos_sec = min(pos_sec, dur_sec)

                    # Media properties (title, artist, thumbnail)
                    media_props = await spotify_session.try_get_media_properties_async()
                    title = media_props.title if media_props else ""
                    artist = media_props.artist if media_props else ""
                    album = media_props.album_title if media_props else ""

                    track_key = f"{title}||{artist}"
                    thumb_bytes = self.cached_thumbnail_bytes
                    if track_key != self.last_track_key:
                        self.last_track_key = track_key
                        if media_props and media_props.thumbnail:
                            try:
                                stream = await media_props.thumbnail.open_read_async()
                                size = stream.size
                                reader = DataReader(stream)
                                await reader.load_async(size)
                                buf = bytearray(size)
                                reader.read_bytes(buf)
                                thumb_bytes = bytes(buf)
                                self.cached_thumbnail_bytes = thumb_bytes
                            except Exception:
                                thumb_bytes = None
                                self.cached_thumbnail_bytes = None
                        else:
                            thumb_bytes = None
                            self.cached_thumbnail_bytes = None

                    self.state_updated.emit({
                        "is_active": True,
                        "title": title or "Unknown Track",
                        "artist": artist or "Unknown Artist",
                        "album": album or "",
                        "is_playing": is_playing,
                        "can_play_pause": controls.is_play_pause_toggle_enabled if controls else True,
                        "can_next": controls.is_next_enabled if controls else True,
                        "can_prev": controls.is_previous_enabled if controls else True,
                        "position_sec": pos_sec,
                        "duration_sec": dur_sec,
                        "thumbnail_bytes": thumb_bytes
                    })

            except Exception:
                manager = None  # Reconnect on next loop if error occurred

            await asyncio.sleep(0.5)

    async def _execute_command(self, manager, cmd, arg):
        if not manager:
            return
        sessions = manager.get_sessions()
        spotify_session = None
        for s in sessions:
            if 'spotify' in s.source_app_user_model_id.lower():
                spotify_session = s
                break

        if not spotify_session:
            # Fallback to Windows Media Keys
            if cmd == "toggle_play":
                user32.keybd_event(0xB3, 0, 0, 0)
                user32.keybd_event(0xB3, 0, 2, 0)
            elif cmd == "next":
                user32.keybd_event(0xB0, 0, 0, 0)
                user32.keybd_event(0xB0, 0, 2, 0)
            elif cmd == "prev":
                user32.keybd_event(0xB1, 0, 0, 0)
                user32.keybd_event(0xB1, 0, 2, 0)
            return

        try:
            if cmd == "toggle_play":
                await spotify_session.try_toggle_play_pause_async()
            elif cmd == "next":
                await spotify_session.try_skip_next_async()
            elif cmd == "prev":
                await spotify_session.try_skip_previous_async()
            elif cmd == "seek" and arg is not None:
                # Seek takes time in 100-nanosecond units (1 sec = 10,000,000)
                pos_units = int(arg * 10000000)
                await spotify_session.try_change_playback_position_async(pos_units)
        except Exception:
            pass


class HoverIconButton(QWidget):
    """Crisp vector icon button with eased hover fade, press scale and state colors."""
    clicked = pyqtSignal()

    # icon_type: (normal color, hover color, active color)
    PALETTE = {
        "prev": ("#B3B3B3", "#FFFFFF", None),
        "next": ("#B3B3B3", "#FFFFFF", None),
        "vol_down": ("#8E8E93", "#FFFFFF", None),
        "vol_up": ("#8E8E93", "#FFFFFF", None),
        "hide": ("#8E8E93", "#FFFFFF", None),
        "close": ("#8E8E93", "#FF453A", None),
        "transparency": ("#A0A0A5", "#FFFFFF", "#1DB954"),
        "menu": ("#A0A0A5", "#FFFFFF", "#1DB954"),
        "shazam": ("#8E8E93", "#2E9BFF", "#33C8FF"),
        "chevron_left": ("#FFFFFF", "#1DB954", None),
        "chevron_right": ("#FFFFFF", "#1DB954", None),
        "expand": ("#B3B3B3", "#1DB954", None),
        "auto": ("#8E8E93", "#FFFFFF", "#1DB954"),
    }

    def __init__(self, icon_type="play", size=24, parent=None):
        super().__init__(parent)
        self._icon_type = icon_type
        self.btn_size = size
        self.setFixedSize(size, size)
        self.is_hovered = False
        self.is_pressed = False
        self.is_active = False  # Used for toggle state (e.g. transparency on/off)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        self._hover_t = 0.0
        self._hover_anim = QVariantAnimation(self)
        self._hover_anim.setDuration(160)
        self._hover_anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        self._hover_anim.valueChanged.connect(self._on_hover_tick)

        self._press_s = 1.0
        self._press_anim = QVariantAnimation(self)
        self._press_anim.setDuration(140)
        self._press_anim.setEasingCurve(QEasingCurve.Type.OutBack)
        self._press_anim.valueChanged.connect(self._on_press_tick)

        # Icon morph (play<->pause spin-in, chevron flip) and prev/next click nudge
        self._morph = 1.0
        self._morph_anim = QVariantAnimation(self)
        self._morph_anim.setDuration(320)
        self._morph_anim.setEasingCurve(QEasingCurve.Type.OutBack)
        self._morph_anim.valueChanged.connect(self._on_morph_tick)
        self._nudge = 0.0
        self._nudge_anim = QVariantAnimation(self)
        self._nudge_anim.setDuration(300)
        self._nudge_anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        self._nudge_anim.valueChanged.connect(self._on_nudge_tick)

    @property
    def icon_type(self):
        return self._icon_type

    @icon_type.setter
    def icon_type(self, value):
        if value != self._icon_type:
            self._icon_type = value
            self._animate(self._morph_anim, 0.0, 1.0)

    def _on_morph_tick(self, v):
        self._morph = float(v)
        self.update()

    def _on_nudge_tick(self, v):
        self._nudge = float(v)
        self.update()

    def _on_hover_tick(self, v):
        self._hover_t = float(v)
        self.update()

    def _on_press_tick(self, v):
        self._press_s = float(v)
        self.update()

    def _animate(self, anim, start, end):
        anim.stop()
        anim.setStartValue(float(start))
        anim.setEndValue(float(end))
        anim.start()

    def enterEvent(self, event):
        self.is_hovered = True
        self._animate(self._hover_anim, self._hover_t, 1.0)
        super().enterEvent(event)

    def leaveEvent(self, event):
        self.is_hovered = False
        if self.is_pressed:
            self.is_pressed = False
            self._animate(self._press_anim, self._press_s, 1.0)
        self._animate(self._hover_anim, self._hover_t, 0.0)
        super().leaveEvent(event)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.is_pressed = True
            self._press_anim.stop()
            self._press_s = 0.86
            self.update()
            event.accept()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton and self.is_pressed:
            self.is_pressed = False
            self._animate(self._press_anim, self._press_s, 1.0)
            if self._icon_type in ("prev", "next"):
                self._animate(self._nudge_anim, 1.0, 0.0)
            self.clicked.emit()
            event.accept()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        w, h = self.width(), self.height()
        cx, cy = w / 2.0, h / 2.0
        t = self._hover_t
        it = self.icon_type

        # Press feedback: scale around center
        painter.translate(cx, cy)
        painter.scale(self._press_s, self._press_s)
        painter.translate(-cx, -cy)
        painter.setPen(Qt.PenStyle.NoPen)

        if it in ("play", "pause"):
            # Soft green halo on hover
            if t > 0.01:
                halo = QRadialGradient(QPointF(cx, cy), w / 2.0)
                halo.setColorAt(0.70, QColor(30, 215, 96, int(90 * t)))
                halo.setColorAt(1.00, QColor(30, 215, 96, 0))
                painter.setBrush(QBrush(halo))
                painter.drawEllipse(QRectF(0, 0, w, h))

            base = mix_color(QColor("#1DB954"), QColor("#1ED760"), t)
            grad = QLinearGradient(0, 0, 0, h)
            grad.setColorAt(0.0, base.lighter(112))
            grad.setColorAt(1.0, base.darker(108))
            painter.setBrush(QBrush(grad))
            inset = 2.0
            painter.drawEllipse(QRectF(inset, inset, w - inset * 2, h - inset * 2))

            painter.setBrush(QBrush(QColor("#0E0E10")))
            m = self._morph
            painter.translate(cx, cy)
            painter.rotate((1.0 - m) * -90.0)
            painter.scale(0.3 + 0.7 * m, 0.3 + 0.7 * m)
            painter.translate(-cx, -cy)
            k = (w - inset * 2) / 26.0  # Scale glyph with button size
            if it == "play":
                painter.drawPolygon(QPolygonF([
                    QPointF(cx - 3.2 * k, cy - 5.2 * k),
                    QPointF(cx + 5.6 * k, cy),
                    QPointF(cx - 3.2 * k, cy + 5.2 * k)
                ]))
            else:
                bw, bh, gap = 3.0 * k, 10.0 * k, 2.6 * k
                painter.drawRoundedRect(QRectF(cx - bw - gap / 2, cy - bh / 2, bw, bh), 1.2, 1.2)
                painter.drawRoundedRect(QRectF(cx + gap / 2, cy - bh / 2, bw, bh), 1.2, 1.2)
            painter.end()
            return

        normal, hover, active = self.PALETTE.get(it, ("#A0A0A5", "#FFFFFF", None))
        is_on = self.is_active and active is not None
        col = QColor(active) if is_on else mix_color(QColor(normal), QColor(hover), t)
        if self.is_pressed:
            col = col.darker(135)

        # Background pill: tinted when active, fades in on hover
        if is_on:
            bg = with_alpha(QColor(active), 40 + 25 * t)
        elif it == "close":
            bg = QColor(255, 69, 58, int(50 * t))
        else:
            bg = QColor(255, 255, 255, int(24 * t))
        if bg.alpha() > 0:
            painter.setBrush(QBrush(bg))
            painter.drawEllipse(QRectF(1, 1, w - 2, h - 2))

        # Shazam listening ripple (self-scheduling repaint while active)
        if it == "shazam" and self.is_active:
            for offset in (0.0, 0.5):
                phase = (time.monotonic() * 0.9 + offset) % 1.0
                r = 4.0 + phase * (w / 2.0 - 3.0)
                painter.setPen(QPen(with_alpha(QColor(active), 170 * (1.0 - phase)), 1.4))
                painter.setBrush(Qt.BrushStyle.NoBrush)
                painter.drawEllipse(QPointF(cx, cy), r, r)
            QTimer.singleShot(33, self.update)

        if it in ("prev", "next"):
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QBrush(col))
            sgn = -1 if it == "prev" else 1
            painter.translate(sgn * 3.0 * self._nudge, 0)
            painter.drawRoundedRect(QRectF(cx + sgn * 4.6 - 0.9, cy - 4.5, 1.8, 9.0), 0.6, 0.6)
            painter.drawPolygon(QPolygonF([
                QPointF(cx - sgn * 4.5, cy - 5.0),
                QPointF(cx + sgn * 2.5, cy),
                QPointF(cx - sgn * 4.5, cy + 5.0)
            ]))

        elif it == "transparency":
            radius = 5.5
            painter.setPen(QPen(col, 1.4))
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.drawEllipse(QPointF(cx, cy), radius, radius)
            path = QPainterPath()
            path.moveTo(cx, cy - radius)
            path.arcTo(QRectF(cx - radius, cy - radius, radius * 2, radius * 2), 90, -180)
            path.closeSubpath()
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QBrush(col))
            painter.drawPath(path)

        elif it == "shazam":
            painter.setPen(QPen(col, 2.0, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
            painter.setBrush(Qt.BrushStyle.NoBrush)
            p1 = QPainterPath()
            p1.moveTo(cx - 2.0, cy - 4.8)
            p1.cubicTo(cx + 3.8, cy - 4.8, cx + 5.0, cy - 1.2, cx + 1.8, cy + 0.8)
            painter.drawPath(p1)
            p2 = QPainterPath()
            p2.moveTo(cx + 2.0, cy + 4.8)
            p2.cubicTo(cx - 3.8, cy + 4.8, cx - 5.0, cy + 1.2, cx - 1.8, cy - 0.8)
            painter.drawPath(p2)

        elif it in ("vol_down", "vol_up", "hide"):
            d = 3.5 if it == "hide" else 4.0
            painter.setPen(QPen(col, 1.4 if it == "hide" else 1.8, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
            painter.drawLine(QPointF(cx - d, cy), QPointF(cx + d, cy))
            if it == "vol_up":
                painter.drawLine(QPointF(cx, cy - d), QPointF(cx, cy + d))

        elif it == "menu":
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QBrush(col))
            for dx in (-5.0, 0.0, 5.0):
                painter.drawEllipse(QPointF(cx + dx, cy), 1.6, 1.6)

        elif it in ("chevron_left", "chevron_right"):
            painter.setPen(QPen(col, 1.6, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
            painter.setBrush(Qt.BrushStyle.NoBrush)
            sgn = 1 if it == "chevron_left" else -1
            painter.translate(cx, cy)
            painter.rotate((1.0 - self._morph) * 180.0)
            painter.translate(-cx, -cy)
            p = QPainterPath()
            p.moveTo(cx + sgn * 2.0, cy - 3.5)
            p.lineTo(cx - sgn * 2.0, cy)
            p.lineTo(cx + sgn * 2.0, cy + 3.5)
            painter.drawPath(p)

        elif it == "expand":
            # Two diagonal arrows pointing outwards; spread apart on hover
            s = 0.8 * t
            painter.setPen(QPen(col, 1.5, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
            painter.setBrush(Qt.BrushStyle.NoBrush)
            for sx, sy in ((1, -1), (-1, 1)):
                tip = QPointF(cx + sx * (4.5 + s), cy + sy * (4.5 + s))
                painter.drawLine(QPointF(cx + sx * 1.0, cy + sy * 1.0), tip)
                painter.drawLine(tip, QPointF(tip.x() - sx * 3.2, tip.y()))
                painter.drawLine(tip, QPointF(tip.x(), tip.y() - sy * 3.2))

        elif it == "auto":
            # Power symbol: "follow Spotify" auto open/close
            painter.setPen(QPen(col, 1.6, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
            painter.setBrush(Qt.BrushStyle.NoBrush)
            r = 5.0
            painter.drawArc(QRectF(cx - r, cy - r + 0.8, r * 2, r * 2), 125 * 16, -250 * 16)
            painter.drawLine(QPointF(cx, cy - 5.6), QPointF(cx, cy - 0.6))
            if is_on:
                painter.setPen(Qt.PenStyle.NoPen)
                painter.setBrush(QBrush(col))
                painter.drawEllipse(QPointF(w - 4.0, 4.0), 2.0, 2.0)

        elif it == "close":
            painter.setPen(QPen(col, 1.4, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
            d = 3.0
            painter.drawLine(QPointF(cx - d, cy - d), QPointF(cx + d, cy + d))
            painter.drawLine(QPointF(cx + d, cy - d), QPointF(cx - d, cy + d))

        painter.end()


class CoverArtWidget(QWidget):
    """
    Circular album artwork:
    - cross-fades between tracks
    - slowly spins like a vinyl record while playing (angle driven by the parent)
    - optional circular progress ring (used in compact mode)
    """
    def __init__(self, size=42, parent=None):
        super().__init__(parent)
        self.art_size = size
        self.setFixedSize(size, size)
        self.pixmap = None      # pre-scaled, center-cropped square
        self._old_pixmap = None
        self._fade = 1.0
        self._fade_anim = QVariantAnimation(self)
        self._fade_anim.setDuration(420)
        self._fade_anim.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self._fade_anim.valueChanged.connect(self._on_fade_tick)
        self.angle = 0.0
        self.ring_progress = -1.0  # < 0 hides the ring
        self.ring_color = QColor(SPOTIFY_GREEN)

    def _on_fade_tick(self, v):
        self._fade = float(v)
        self.update()

    def _prepare(self, pm):
        # Scale once (HiDPI aware) instead of on every paint
        dpr = self.devicePixelRatioF()
        side = int(round(self.art_size * dpr))
        scaled = pm.scaled(side, side, Qt.AspectRatioMode.KeepAspectRatioByExpanding,
                           Qt.TransformationMode.SmoothTransformation)
        x_off = (scaled.width() - side) // 2
        y_off = (scaled.height() - side) // 2
        out = scaled.copy(x_off, y_off, side, side)
        out.setDevicePixelRatio(dpr)
        return out

    def set_pixmap(self, pm):
        new = self._prepare(pm) if pm and not pm.isNull() else None
        if new is None and self.pixmap is None:
            return
        self._old_pixmap = self.pixmap
        self.pixmap = new
        self._fade_anim.stop()
        self._fade_anim.setStartValue(0.0)
        self._fade_anim.setEndValue(1.0)
        self._fade_anim.start()

    def _draw_layer(self, painter, pm, rect):
        if pm is not None:
            painter.save()
            c = rect.center()
            painter.translate(c)
            painter.rotate(self.angle)
            painter.translate(-c)
            painter.drawPixmap(rect, pm, QRectF(pm.rect()))
            painter.restore()
            return
        # Fallback: dark disc with a Spotify-green music note
        painter.fillRect(rect, QColor("#1C1C20"))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QBrush(QColor("#28282E")))
        painter.drawEllipse(rect.adjusted(8, 8, -8, -8))
        painter.setPen(QPen(SPOTIFY_GREEN, 1.8, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        cx, cy = rect.center().x(), rect.center().y()
        painter.drawLine(QPointF(cx - 2, cy - 4), QPointF(cx - 2, cy + 4))
        painter.drawLine(QPointF(cx + 4, cy - 6), QPointF(cx + 4, cy + 2))
        painter.drawLine(QPointF(cx - 2, cy - 4), QPointF(cx + 4, cy - 6))
        painter.setBrush(QBrush(SPOTIFY_GREEN))
        painter.drawEllipse(QPointF(cx - 4, cy + 4), 2.2, 1.8)
        painter.drawEllipse(QPointF(cx + 2, cy + 2), 2.2, 1.8)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
        w, h = float(self.width()), float(self.height())
        show_ring = self.ring_progress >= 0
        inset = 3.5 if show_ring else 0.0
        art = QRectF(inset, inset, w - inset * 2, h - inset * 2)

        clip = QPainterPath()
        clip.addEllipse(art)
        painter.setClipPath(clip)
        if self._fade < 1.0:
            self._draw_layer(painter, self._old_pixmap, art)
            painter.setOpacity(self._fade)
        self._draw_layer(painter, self.pixmap, art)
        painter.setOpacity(1.0)

        # Vinyl spindle hole + subtle sheen
        if self.pixmap is not None:
            sheen = QLinearGradient(art.topLeft(), art.bottomRight())
            sheen.setColorAt(0.0, QColor(255, 255, 255, 34))
            sheen.setColorAt(0.5, QColor(255, 255, 255, 0))
            sheen.setColorAt(1.0, QColor(0, 0, 0, 40))
            painter.fillRect(art, QBrush(sheen))
            painter.setPen(QPen(QColor(255, 255, 255, 40), 0.8))
            painter.setBrush(QBrush(QColor(18, 18, 22, 230)))
            painter.drawEllipse(art.center(), 2.6, 2.6)

        painter.setClipping(False)
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.setPen(QPen(QColor(255, 255, 255, 28), 1.0))
        painter.drawEllipse(art.adjusted(0.5, 0.5, -0.5, -0.5))

        if show_ring:
            ring = QRectF(1.2, 1.2, w - 2.4, h - 2.4)
            painter.setPen(QPen(QColor(255, 255, 255, 30), 2.0))
            painter.drawEllipse(ring)
            span = int(-360 * 16 * max(0.0, min(1.0, self.ring_progress)))
            if span:
                painter.setPen(QPen(self.ring_color, 2.2, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
                painter.drawArc(ring, 90 * 16, span)
        painter.end()


class ScrollingTextLabel(QWidget):
    """Text label that smoothly scrolls (marquee) when text exceeds available width, and fades in on change."""
    def __init__(self, font_size=10, bold=False, color="#FFFFFF", parent=None):
        super().__init__(parent)
        self.text_content = ""
        self.color = QColor(color)
        self.font = QFont("Segoe UI", font_size)
        self.font.setWeight(QFont.Weight.DemiBold if bold else QFont.Weight.Normal)
        self.offset = 0.0
        self.scroll_timer = QTimer(self)
        self.scroll_timer.timeout.connect(self._on_scroll_tick)
        self.pause_ticks = 0
        self._fade = 1.0
        self._fade_anim = QVariantAnimation(self)
        self._fade_anim.setDuration(260)
        self._fade_anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        self._fade_anim.valueChanged.connect(self._on_fade_tick)

    def _on_fade_tick(self, v):
        self._fade = float(v)
        self.update()

    def set_color(self, color):
        self.color = QColor(color)
        self.update()

    def set_text(self, text):
        if self.text_content != text:
            self.text_content = text
            self.offset = 0.0
            self.pause_ticks = 40  # ~1.2 s before scrolling
            self.setToolTip(text)
            self._check_scroll_needed()
            self._fade_anim.stop()
            self._fade_anim.setStartValue(0.25)
            self._fade_anim.setEndValue(1.0)
            self._fade_anim.start()

    def resizeEvent(self, event):
        self._check_scroll_needed()
        super().resizeEvent(event)

    def _check_scroll_needed(self):
        fm = QFontMetrics(self.font)
        text_w = fm.horizontalAdvance(self.text_content)
        if text_w > self.width() and not self.scroll_timer.isActive():
            self.scroll_timer.start(30)
        elif text_w <= self.width() and self.scroll_timer.isActive():
            self.scroll_timer.stop()
            self.offset = 0.0

    def _on_scroll_tick(self):
        if not self.isVisible():
            return
        fm = QFontMetrics(self.font)
        text_w = fm.horizontalAdvance(self.text_content)
        if text_w <= self.width():
            self.scroll_timer.stop()
            self.offset = 0.0
            self.update()
            return

        if self.pause_ticks > 0:
            self.pause_ticks -= 1
            return

        self.offset += 0.7  # ~23 px/s, sub-pixel smooth
        if self.offset > text_w + 30:
            self.offset = 0.0
            self.pause_ticks = 60  # Pause at beginning
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.TextAntialiasing)
        painter.setFont(self.font)
        painter.setPen(with_alpha(self.color, self.color.alpha() * self._fade))
        painter.setClipRect(self.rect())

        fm = QFontMetrics(self.font)
        text_w = fm.horizontalAdvance(self.text_content)
        rise = (1.0 - self._fade) * 4.0  # slight slide-up while fading in
        baseline = (self.height() + fm.ascent() - fm.descent()) / 2.0 + rise

        if text_w <= self.width():
            painter.drawText(QPointF(0, baseline), self.text_content)
        else:
            x1 = -self.offset
            painter.drawText(QPointF(x1, baseline), self.text_content)
            painter.drawText(QPointF(x1 + text_w + 30, baseline), self.text_content)

        painter.end()


def parse_synced_lyrics(synced_text):
    """Parses LRC format like [00:14.28] Lyric text into a structured list of dicts."""
    import re
    lines = []
    pattern = re.compile(r'\[(\d+):(\d+(?:\.\d+)?)\]\s*(.*)')
    for raw in synced_text.splitlines():
        raw = raw.strip()
        m = pattern.match(raw)
        if m:
            mins = int(m.group(1))
            secs = float(m.group(2))
            total_sec = mins * 60.0 + secs
            text = m.group(3).strip()
            if text:
                lines.append({'sec': total_sec, 'text': text})
    return lines


class MusicMenuOverlay(QWidget):
    """
    Sleek Spotify-style dark glass menu overlay featuring:
    - Spotify mobile/desktop style live synchronized lyrics with deep navy Spotify background
    - Dynamic active line glowing highlights and smooth autoscroll
    - Full-fidelity album cover preview beside song info
    """
    closed = pyqtSignal()

    def __init__(self, parent_window):
        super().__init__()
        self.parent_bar = parent_window
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setFixedSize(390, 480)

        self.current_track_key = ""
        self.current_pixmap = None
        self.lyrics_worker = None

        # Synced lyrics state
        self.synced_lines = []  # list of {'sec': float, 'text': str}
        self.lyric_labels = []  # list of QLabel widgets
        self.current_active_idx = -1
        self.accent = QColor(SPOTIFY_GREEN)

        # Fade + slide transition (one group, finished handler connected once)
        self._hiding = False
        self.anim = QPropertyAnimation(self, b"windowOpacity")
        self.anim.setDuration(240)
        self.anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        self.slide_anim = QPropertyAnimation(self, b"pos")
        self.slide_anim.setDuration(300)
        self.slide_anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        self.anim_group = QParallelAnimationGroup(self)
        self.anim_group.addAnimation(self.anim)
        self.anim_group.addAnimation(self.slide_anim)
        self.anim_group.finished.connect(self._on_anim_finished)

        self._setup_ui()

        # Smooth lyric autoscroll
        self.scroll_anim = QPropertyAnimation(self.lyrics_scroll.verticalScrollBar(), b"value", self)
        self.scroll_anim.setDuration(450)
        self.scroll_anim.setEasingCurve(QEasingCurve.Type.OutCubic)

    def _setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(14, 14, 14, 14)
        main_layout.setSpacing(10)

        # Header: Title & Close button
        header_layout = QHBoxLayout()
        header_layout.setContentsMargins(4, 2, 4, 2)
        header_layout.setSpacing(8)

        self.title_lbl = QLabel("♪ Lyrics", self)
        self.title_lbl.setStyleSheet("""
            color: #FFFFFF;
            font-size: 13px;
            font-weight: 700;
            background: transparent;
            border: none;
            padding-left: 2px;
        """)
        header_layout.addWidget(self.title_lbl)
        header_layout.addStretch()

        self.btn_close = HoverIconButton(icon_type="close", size=20, parent=self)
        self.btn_close.clicked.connect(self.hide_animated)
        header_layout.addWidget(self.btn_close)

        main_layout.addLayout(header_layout)

        # Spotify Track Header (Cover photo + Title + Artist)
        track_box = QWidget(self)
        track_box.setFixedHeight(68)
        track_box.setStyleSheet("""
            QWidget {
                background-color: rgba(255, 255, 255, 16);
                border: 1px solid rgba(255, 255, 255, 26);
                border-radius: 12px;
            }
        """)
        track_layout = QHBoxLayout(track_box)
        track_layout.setContentsMargins(10, 8, 12, 8)
        track_layout.setSpacing(12)

        self.preview_cover = CoverArtWidget(size=52, parent=track_box)
        track_layout.addWidget(self.preview_cover)

        track_info_layout = QVBoxLayout()
        track_info_layout.setSpacing(3)
        track_info_layout.setContentsMargins(0, 4, 0, 4)

        self.lbl_track_title = QLabel("No Track Playing", track_box)
        self.lbl_track_title.setStyleSheet("color: #FFFFFF; font-weight: bold; font-size: 13px; border: none; background: transparent;")
        self.lbl_track_artist = QLabel("Open Spotify", track_box)
        self.lbl_track_artist.setStyleSheet("color: #1DB954; font-weight: 600; font-size: 11px; border: none; background: transparent;")

        track_info_layout.addWidget(self.lbl_track_title)
        track_info_layout.addWidget(self.lbl_track_artist)
        track_layout.addLayout(track_info_layout, 1)

        main_layout.addWidget(track_box)

        # Spotify Authentic Dark Blue/Navy Lyrics Box
        self.lyrics_scroll = QScrollArea(self)
        self.lyrics_scroll.setWidgetResizable(True)
        self.lyrics_scroll.setFrameShape(QFrame.Shape.NoFrame)
        self.lyrics_scroll.setStyleSheet("""
            QScrollArea {
                background-color: rgba(0, 0, 0, 70);
                border: 1px solid rgba(255, 255, 255, 20);
                border-radius: 14px;
            }
            QScrollBar:vertical {
                border: none;
                background: rgba(255, 255, 255, 10);
                width: 6px;
                border-radius: 3px;
                margin: 6px 3px 6px 0px;
            }
            QScrollBar::handle:vertical {
                background: rgba(255, 255, 255, 40);
                min-height: 28px;
                border-radius: 3px;
            }
            QScrollBar::handle:vertical:hover {
                background: #1DB954;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)

        self.lyrics_inner_widget = QWidget()
        self.lyrics_inner_widget.setStyleSheet("background: transparent;")
        self.lyrics_layout = QVBoxLayout(self.lyrics_inner_widget)
        self.lyrics_layout.setContentsMargins(18, 18, 18, 18)
        self.lyrics_layout.setSpacing(14)

        self.lbl_placeholder = QLabel("Waiting for Spotify playback...", self.lyrics_inner_widget)
        self.lbl_placeholder.setWordWrap(True)
        self.lbl_placeholder.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_placeholder.setStyleSheet("""
            color: rgba(255, 255, 255, 150);
            font-size: 13px;
            font-weight: 600;
            background: transparent;
            padding: 30px;
        """)
        self.lyrics_layout.addWidget(self.lbl_placeholder)
        self.lyrics_layout.addStretch()

        self.lyrics_scroll.setWidget(self.lyrics_inner_widget)
        main_layout.addWidget(self.lyrics_scroll, 1)

    LYRIC_STYLE = """
        color: {color};
        font-size: {size}px;
        font-weight: bold;
        font-family: 'Segoe UI', sans-serif;
        background: transparent;
        padding: 4px 6px;
    """
    STYLE_ACTIVE = LYRIC_STYLE.format(color="#FFFFFF", size=16)
    STYLE_PAST = LYRIC_STYLE.format(color="rgba(255, 255, 255, 150)", size=13)
    STYLE_FUTURE = LYRIC_STYLE.format(color="rgba(255, 255, 255, 80)", size=13)
    STYLE_PLAIN = LYRIC_STYLE.format(color="rgba(255, 255, 255, 220)", size=13)

    def set_accent(self, color):
        self.accent = QColor(color)
        self.lbl_track_artist.setStyleSheet(
            f"color: {self.accent.lighter(125).name()}; font-weight: 600; font-size: 11px; border: none; background: transparent;"
        )
        if self.isVisible():
            self.update()

    def update_track_info(self, title, artist, pixmap=None):
        if not title:
            title = "No Track Playing"
        if not artist:
            artist = "Open Spotify"

        self.lbl_track_title.setText(title)
        self.lbl_track_artist.setText(artist)
        if pixmap and not pixmap.isNull():
            self.current_pixmap = pixmap
            self.preview_cover.set_pixmap(pixmap)

        track_key = f"{title} - {artist}"
        if track_key != self.current_track_key and title != "No Track Playing":
            self.current_track_key = track_key
            self._pending_lyrics = (title, artist)
            self.synced_lines.clear()
            self._display_status("🔍 Searching lyrics...")
            if self.isVisible():
                self._fetch_pending_lyrics()

    def _fetch_pending_lyrics(self):
        """Network + parsing only happens while the panel is open (saves RAM/CPU in the background)."""
        pending = getattr(self, "_pending_lyrics", None)
        if pending:
            self._pending_lyrics = None
            title, artist = pending
            if self.lyrics_worker is not None:
                # Drop the stale result instead of killing the thread mid-request
                # (the C++ object may already be deleted -> RuntimeError, ignored)
                try:
                    self.lyrics_worker.lyrics_loaded.disconnect(self._on_lyrics_loaded)
                except Exception:
                    pass
            self.lyrics_worker = LyricsWorker(title, artist, self)  # parented: safe to drop the Python ref
            self.lyrics_worker.finished.connect(self.lyrics_worker.deleteLater)
            self.lyrics_worker.lyrics_loaded.connect(self._on_lyrics_loaded)
            self.lyrics_worker.start()

    def update_position(self, pos_sec):
        """Called with the live playback position (seconds) for real-time lyrics syncing."""
        if not self.synced_lines or not self.lyric_labels:
            return

        active_idx = -1
        for i, item in enumerate(self.synced_lines):
            if pos_sec >= item['sec']:
                active_idx = i
            else:
                break

        if active_idx != self.current_active_idx and active_idx >= 0:
            self.current_active_idx = active_idx
            for i, lbl in enumerate(self.lyric_labels):
                if i == active_idx:
                    lbl.setStyleSheet(self.STYLE_ACTIVE)
                else:
                    lbl.setStyleSheet(self.STYLE_PAST if i < active_idx else self.STYLE_FUTURE)

            # Glide so the active line sits near the upper third
            if active_idx < len(self.lyric_labels):
                scroll_bar = self.lyrics_scroll.verticalScrollBar()
                target = max(0, min(self.lyric_labels[active_idx].pos().y() - 120, scroll_bar.maximum()))
                self.scroll_anim.stop()
                self.scroll_anim.setStartValue(scroll_bar.value())
                self.scroll_anim.setEndValue(target)
                self.scroll_anim.start()

    def _display_status(self, msg):
        self._clear_lyrics_layout()
        lbl = QLabel(msg, self.lyrics_inner_widget)
        lbl.setWordWrap(True)
        lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lbl.setStyleSheet("color: rgba(255, 255, 255, 160); font-size: 13px; font-weight: 600; padding: 30px;")
        self.lyrics_layout.addWidget(lbl)
        self.lyrics_layout.addStretch()

    def _clear_lyrics_layout(self):
        self.lyric_labels.clear()
        self.current_active_idx = -1
        while self.lyrics_layout.count() > 0:
            item = self.lyrics_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

    def _on_lyrics_loaded(self, res):
        synced_raw = res.get("synced", "")
        plain_raw = res.get("plain", "")

        self._clear_lyrics_layout()
        self.synced_lines = parse_synced_lyrics(synced_raw) if synced_raw else []

        if self.synced_lines:
            lines, style = [item['text'] for item in self.synced_lines], self.STYLE_FUTURE
        elif plain_raw:
            lines, style = [l.strip() for l in plain_raw.splitlines() if l.strip()], self.STYLE_PLAIN
        else:
            self._display_status("Couldn't find lyrics for this song.")
            return

        for text in lines:
            lbl = QLabel(text, self.lyrics_inner_widget)
            lbl.setWordWrap(True)
            lbl.setStyleSheet(style)
            self.lyrics_layout.addWidget(lbl)
            self.lyric_labels.append(lbl)
        self.lyrics_layout.addStretch()
        self.lyrics_scroll.verticalScrollBar().setValue(0)

        if self.synced_lines and hasattr(self.parent_bar, '_display_pos'):
            # Layout positions are only valid after the event loop lays the labels out
            QTimer.singleShot(0, lambda: self.update_position(self.parent_bar._display_pos()))

    def show_animated(self, target_pos):
        screen = self.parent_bar._get_active_screen()
        w, h = self.width(), self.height()
        target_x = max(screen.x() + 8, min(target_pos.x(), screen.x() + screen.width() - w - 8))
        target_y = max(screen.y() + 8, min(target_pos.y(), screen.y() + screen.height() - h - 8))
        # Slide in from the bar's direction
        from_y = target_y + (14 if target_y < self.parent_bar.y() else -14)

        self._hiding = False
        self._fetch_pending_lyrics()
        self.anim_group.stop()
        self.move(target_x, from_y)
        self.setWindowOpacity(0.0)
        self.show()
        self.raise_()
        self.activateWindow()

        target_op = self.parent_bar.opacity_transparent if self.parent_bar.is_transparent else 0.98
        self.anim.setStartValue(0.0)
        self.anim.setEndValue(max(0.85, target_op))
        self.slide_anim.setStartValue(QPoint(target_x, from_y))
        self.slide_anim.setEndValue(QPoint(target_x, target_y))
        self.anim_group.start()

    def hide_animated(self):
        if not self.isVisible() or self._hiding:
            return
        self._hiding = True
        self.anim_group.stop()
        self.anim.setStartValue(self.windowOpacity())
        self.anim.setEndValue(0.0)
        drift = 10 if self.y() < self.parent_bar.y() else -10
        self.slide_anim.setStartValue(self.pos())
        self.slide_anim.setEndValue(QPoint(self.x(), self.y() + drift))
        self.anim_group.start()

    def _on_anim_finished(self):
        if self._hiding:
            self._hiding = False
            self.hide()
            self.closed.emit()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        rect = QRectF(0.5, 0.5, self.width() - 1.0, self.height() - 1.0)
        path = QPainterPath()
        path.addRoundedRect(rect, 20.0, 20.0)

        # Deep obsidian base
        alpha = 248 if not self.parent_bar.is_transparent else 225
        painter.fillPath(path, QBrush(QColor(18, 18, 22, alpha)))

        # Album-colored wash, Spotify lyrics style (accent at top fading down)
        tint = QColor(self.accent).darker(160)
        grad = QLinearGradient(0, 0, 0, self.height())
        grad.setColorAt(0.0, with_alpha(tint, 235))
        grad.setColorAt(0.55, with_alpha(tint, 150))
        grad.setColorAt(1.0, with_alpha(tint, 40))
        painter.fillPath(path, QBrush(grad))

        # Border: accent-tinted at top, neutral at bottom
        border = QLinearGradient(0, 0, 0, self.height())
        border.setColorAt(0.0, with_alpha(self.accent.lighter(130), 90))
        border.setColorAt(1.0, QColor(255, 255, 255, 18))
        painter.setPen(QPen(QBrush(border), 1.0))
        painter.drawPath(path)
        painter.end()


def extract_accent_color(pixmap):
    """Extracts a smooth dominant accent color from artwork thumbnail with 0ms overhead."""
    if not pixmap or pixmap.isNull():
        return QColor("#1DB954")
    try:
        img = pixmap.toImage().scaled(16, 16)
        r_total, g_total, b_total = 0, 0, 0
        weight_total = 0
        for y in range(img.height()):
            for x in range(img.width()):
                c = QColor(img.pixel(x, y))
                h, s, v, _ = c.getHsv()
                if v > 45 and v < 245 and s > 35:
                    weight = s * v
                    r_total += c.red() * weight
                    g_total += c.green() * weight
                    b_total += c.blue() * weight
                    weight_total += weight
        if weight_total > 0:
            c = QColor(
                int(r_total // weight_total),
                int(g_total // weight_total),
                int(b_total // weight_total)
            )
            # Keep it vivid enough to read on the dark bar
            h, s, v, _ = c.getHsv()
            return QColor.fromHsv(max(h, 0), max(s, 110), max(v, 190))
    except Exception:
        pass
    return QColor(SPOTIFY_GREEN)


class SpotifyBarWindow(QWidget):
    """Main floating pill mini player."""
    BAR_X1 = 66.0       # progress bar left edge (px)
    BAR_PAD_R = 24.0    # progress bar right inset (px)

    def __init__(self):
        super().__init__()
        self.cfg = load_config()
        self.is_transparent = self.cfg.get("is_transparent", False)
        self.opacity_normal = float(self.cfg.get("opacity_normal", 0.96))
        self.opacity_transparent = float(self.cfg.get("opacity_transparent", 0.35))
        self.auto_spotify = bool(self.cfg.get("auto_spotify", False))
        self._quitting = False
        self._last_shazam = None

        # Window properties
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setFixedSize(434, 58)

        # Debounce for hotkey toggle
        self._last_toggle_time = 0.0

        # Compact / Mini Mode (Alt + N animation state)
        self.is_compact = False
        self.compact_controls_visible = True
        self.width_normal = 434
        self.width_compact_controls = 184  # recomputed from the layout after _setup_ui
        self.width_compact_solo = 80
        self.width_compact = self.width_compact_controls
        self.size_anim = QVariantAnimation(self)
        self.size_anim.setDuration(260)
        self.size_anim.setEasingCurve(QEasingCurve.Type.InOutCubic)
        self.size_anim.valueChanged.connect(self._on_size_anim_tick)
        self.size_anim.finished.connect(self._on_size_anim_finished)

        # Compact Controls Sub-animation (collapsing just the media buttons inside compact mode)
        self.compact_sub_anim = QVariantAnimation(self)
        self.compact_sub_anim.setDuration(220)
        self.compact_sub_anim.setEasingCurve(QEasingCurve.Type.InOutCubic)
        self.compact_sub_anim.valueChanged.connect(self._on_compact_sub_anim_tick)
        self.compact_sub_anim.finished.connect(self._on_compact_sub_anim_finished)

        # Music Menu Overlay (Lyrics)
        self.menu_overlay = MusicMenuOverlay(self)
        self.menu_overlay.closed.connect(self._on_menu_closed)

        # Dedicated Topmost Enforcement for Fullscreen Games / Apps
        self._topmost_timer = QTimer(self)
        self._topmost_timer.setInterval(1000)
        self._topmost_timer.timeout.connect(self._ensure_topmost)
        self._topmost_timer.start()

        # Volume notification toast timer
        self._vol_toast_timer = QTimer(self)
        self._vol_toast_timer.setSingleShot(True)
        self._vol_toast_timer.timeout.connect(self._restore_labels_after_toast)
        self._is_showing_toast = False
        self._saved_title = ""
        self._saved_artist = ""

        # Shazam worker reference
        self.shazam_worker = None

        # Smooth Opacity Transition Animation
        self.opacity_anim = QPropertyAnimation(self, b"windowOpacity")
        self.opacity_anim.setDuration(180)
        self.opacity_anim.setEasingCurve(QEasingCurve.Type.InOutQuad)

        # Smooth Drag with Inertia & Throw / Glide physics
        self.is_dragging = False
        self.drag_offset = QPoint()
        self.mouse_history = deque(maxlen=32)
        self.inertia_timer = QTimer(self)
        self.inertia_timer.setInterval(16)  # 60 FPS
        self.inertia_timer.timeout.connect(self._on_inertia_tick)
        self.inertia_vx = 0.0
        self.inertia_vy = 0.0
        self.cur_phys_x = 0.0
        self.cur_phys_y = 0.0

        # 60 FPS Mouse Tracking & Seek Tooltip state
        self.setMouseTracking(True)
        self.seek_hover_x = -1.0
        self.seek_hover_active = False

        # Failsafe timer: continuously validates global mouse position so seek tooltip NEVER gets stuck
        self._seek_check_timer = QTimer(self)
        self._seek_check_timer.setInterval(40)  # 25 FPS watchdog
        self._seek_check_timer.timeout.connect(self._verify_seek_hover_state)
        self._seek_check_timer.start()

        # Dynamic Album Accent Color (eased cross-fade between tracks)
        self.accent_color = QColor(SPOTIFY_GREEN)
        self._accent_from = QColor(SPOTIFY_GREEN)
        self._accent_target = QColor(SPOTIFY_GREEN)
        self.accent_anim = QVariantAnimation(self)
        self.accent_anim.setDuration(600)
        self.accent_anim.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self.accent_anim.setStartValue(0.0)
        self.accent_anim.setEndValue(1.0)
        self.accent_anim.valueChanged.connect(self._on_accent_tick)

        # Playback clock: position is interpolated locally between worker updates
        self.track_pos = 0.0
        self.track_dur = 0.0
        self._is_playing = False
        self._pos_stamp = time.monotonic()
        self._last_thumb = object()  # sentinel: forces first thumbnail load

        # ~30 FPS frame timer, only runs while music is playing (spinning art, smooth progress, lyrics sync)
        self._frame_timer = QTimer(self)
        self._frame_timer.setInterval(33)
        self._frame_timer.timeout.connect(self._on_frame)

        # Smooth Fade Animation for Seek Tooltip (0.0 to 1.0)
        self.seek_tip_opacity = 0.0
        self.seek_tip_anim = QVariantAnimation(self)
        self.seek_tip_anim.setDuration(150)
        self.seek_tip_anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        self.seek_tip_anim.valueChanged.connect(self._on_seek_tip_anim_tick)

        self._setup_ui()
        self._measure_widths()
        self._setup_tray()
        self._apply_initial_position()
        # Fade in on launch
        self.setWindowOpacity(0.0)
        QTimer.singleShot(60, self._apply_opacity)

        # Auto mode: close together with Spotify (the tiny watcher re-opens us when Spotify starts)
        self._seen_spotify = False
        self._auto_timer = QTimer(self)
        self._auto_timer.setInterval(2000)
        self._auto_timer.timeout.connect(self._check_auto_quit)
        if self.auto_spotify:
            sw.ensure_watcher()
            self._auto_timer.start()

        # Hook screen resolution change events safely
        app = QApplication.instance()
        if app:
            app.primaryScreenChanged.connect(self._on_screen_changed)
            app.screenAdded.connect(self._on_screen_changed)
            app.screenRemoved.connect(self._on_screen_changed)
            screen = app.primaryScreen()
            if screen:
                screen.geometryChanged.connect(self._on_screen_changed)
                screen.availableGeometryChanged.connect(self._on_screen_changed)

        # Start Workers
        self.spotify_worker = SpotifyWorker()
        self.spotify_worker.state_updated.connect(self._on_spotify_update)
        self.spotify_worker.start()

        self.hotkey_worker = HotkeyWorker()
        self.hotkey_worker.hotkey_pressed.connect(self.toggle_visibility)
        self.hotkey_worker.start()

        # Periodic RAM optimization timer (garbage collection & working set trim every 30s)
        self._ram_cleaner_timer = QTimer(self)
        self._ram_cleaner_timer.setInterval(30000)
        self._ram_cleaner_timer.timeout.connect(self._optimize_memory)
        self._ram_cleaner_timer.start()

        # Initial memory trim after startup
        QTimer.singleShot(1500, self._optimize_memory)

    def _setup_ui(self):
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(7, 7, 7, 7)
        main_layout.setSpacing(6)

        # Compact Controls Container (media buttons positioned on the LEFT side of the cover art)
        # Features Prev, Play/Pause, Next and a toggle button to show/hide them with smooth animation
        self.compact_container = QWidget(self)
        compact_layout = QHBoxLayout(self.compact_container)
        compact_layout.setContentsMargins(0, 0, 0, 0)
        compact_layout.setSpacing(3)

        self.btn_c_toggle = HoverIconButton(icon_type="chevron_left", size=16, parent=self)
        self.btn_c_toggle.setToolTip("Show / Hide Media Controls")
        self.btn_c_toggle.clicked.connect(self.toggle_compact_controls)

        self.btn_c_prev = HoverIconButton(icon_type="prev", size=22, parent=self)
        self.btn_c_prev.setToolTip("Previous Track")
        self.btn_c_prev.clicked.connect(lambda: self.spotify_worker.send_command("prev"))

        self.btn_c_play = HoverIconButton(icon_type="play", size=26, parent=self)
        self.btn_c_play.setToolTip("Play / Pause")
        self.btn_c_play.clicked.connect(self._on_play_pause_clicked)

        self.btn_c_next = HoverIconButton(icon_type="next", size=22, parent=self)
        self.btn_c_next.setToolTip("Next Track")
        self.btn_c_next.clicked.connect(lambda: self.spotify_worker.send_command("next"))

        self.btn_c_expand = HoverIconButton(icon_type="expand", size=22, parent=self)
        self.btn_c_expand.setToolTip("Expand to Full Bar (Alt + N)")
        self.btn_c_expand.clicked.connect(self.toggle_compact)

        compact_layout.addWidget(self.btn_c_toggle)
        compact_layout.addWidget(self.btn_c_prev)
        compact_layout.addWidget(self.btn_c_play)
        compact_layout.addWidget(self.btn_c_next)
        compact_layout.addWidget(self.btn_c_expand)
        main_layout.addWidget(self.compact_container)
        self.compact_container.hide()

        # Album Art (placed on the left in full bar, or on the right of compact controls in compact mode)
        self.cover_art = CoverArtWidget(size=44, parent=self)
        main_layout.addWidget(self.cover_art)

        # Content container (contains text, playback controls, volume, action buttons)
        # When collapsed into compact mode, this entire container smoothly hides/shows
        self.content_container = QWidget(self)
        content_layout = QHBoxLayout(self.content_container)
        content_layout.setContentsMargins(0, 0, 7, 0)
        content_layout.setSpacing(6)

        text_container = QWidget(self.content_container)
        text_container.setFixedWidth(118)
        text_layout = QVBoxLayout(text_container)
        text_layout.setContentsMargins(0, 2, 0, 2)
        text_layout.setSpacing(2)

        self.title_label = ScrollingTextLabel(font_size=10, bold=True, color="#FFFFFF", parent=text_container)
        self.title_label.setFixedHeight(18)
        self.title_label.setFixedWidth(118)
        self.title_label.set_text("Waiting for Spotify...")

        self.artist_label = ScrollingTextLabel(font_size=8, bold=False, color="#A0A0A5", parent=text_container)
        self.artist_label.setFixedHeight(16)
        self.artist_label.setFixedWidth(118)
        self.artist_label.set_text("Open Spotify to play")

        text_layout.addWidget(self.title_label)
        text_layout.addWidget(self.artist_label)
        content_layout.addWidget(text_container)

        # Generous gap between text and controls to guarantee no overlap
        content_layout.addSpacing(4)

        # Media Controls Layout
        ctrl_layout = QHBoxLayout()
        ctrl_layout.setContentsMargins(0, 0, 0, 0)
        ctrl_layout.setSpacing(3)

        self.btn_prev = HoverIconButton(icon_type="prev", size=24, parent=self)
        self.btn_prev.setToolTip("Previous Track")
        self.btn_prev.clicked.connect(lambda: self.spotify_worker.send_command("prev"))

        self.btn_play = HoverIconButton(icon_type="play", size=30, parent=self)
        self.btn_play.setToolTip("Play / Pause")
        self.btn_play.clicked.connect(self._on_play_pause_clicked)

        self.btn_next = HoverIconButton(icon_type="next", size=24, parent=self)
        self.btn_next.setToolTip("Next Track")
        self.btn_next.clicked.connect(lambda: self.spotify_worker.send_command("next"))

        ctrl_layout.addWidget(self.btn_prev)
        ctrl_layout.addWidget(self.btn_play)
        ctrl_layout.addWidget(self.btn_next)
        content_layout.addLayout(ctrl_layout)

        # Volume Controls Layout
        vol_layout = QHBoxLayout()
        vol_layout.setContentsMargins(0, 0, 0, 0)
        vol_layout.setSpacing(2)

        self.btn_vol_down = HoverIconButton(icon_type="vol_down", size=20, parent=self)
        self.btn_vol_down.setToolTip("Volume Down (-5%)")
        self.btn_vol_down.clicked.connect(lambda: self._adjust_volume(-0.05))

        self.btn_vol_up = HoverIconButton(icon_type="vol_up", size=20, parent=self)
        self.btn_vol_up.setToolTip("Volume Up (+5%)")
        self.btn_vol_up.clicked.connect(lambda: self._adjust_volume(0.05))

        vol_layout.addWidget(self.btn_vol_down)
        vol_layout.addWidget(self.btn_vol_up)
        content_layout.addLayout(vol_layout)

        # Right Actions: Menu, Shazam, Transparency, Hide & Quit
        action_layout = QHBoxLayout()
        action_layout.setContentsMargins(2, 0, 0, 0)
        action_layout.setSpacing(3)

        self.btn_menu = HoverIconButton(icon_type="menu", size=22, parent=self)
        self.btn_menu.setToolTip("Lyrics (•••)")
        self.btn_menu.clicked.connect(self.toggle_menu)

        self.btn_shazam = HoverIconButton(icon_type="shazam", size=22, parent=self)
        self.btn_shazam.setToolTip("Identify Song on Screen (Shazam)")
        self.btn_shazam.clicked.connect(self._trigger_shazam)

        self.btn_trans = HoverIconButton(icon_type="transparency", size=22, parent=self)
        self.btn_trans.is_active = self.is_transparent
        self.btn_trans.setToolTip("Transparency Mode (Toggle)")
        self.btn_trans.clicked.connect(self.toggle_transparency)

        self.btn_auto = HoverIconButton(icon_type="auto", size=22, parent=self)
        self.btn_auto.is_active = self.auto_spotify
        self.btn_auto.setToolTip("Auto: open & close together with Spotify")
        self.btn_auto.clicked.connect(self.toggle_auto)

        self.btn_hide = HoverIconButton(icon_type="hide", size=18, parent=self)
        self.btn_hide.setToolTip("Shrink / Mini Mode (Alt + N)")
        self.btn_hide.clicked.connect(self.toggle_compact)

        self.btn_close = HoverIconButton(icon_type="close", size=18, parent=self)
        self.btn_close.setToolTip("Quit Completely")
        self.btn_close.clicked.connect(self._on_quit)

        action_layout.addWidget(self.btn_menu)
        action_layout.addWidget(self.btn_shazam)
        action_layout.addWidget(self.btn_trans)
        action_layout.addWidget(self.btn_auto)
        action_layout.addWidget(self.btn_hide)
        action_layout.addWidget(self.btn_close)
        content_layout.addLayout(action_layout)

        main_layout.addWidget(self.content_container)

    def _measure_widths(self):
        """Derive pill widths from the real layout so nothing gets squeezed or clipped."""
        L = self.layout()
        m = L.contentsMargins()
        sp = L.spacing()
        cover = self.cover_art.width()
        c_sp = self.compact_container.layout().spacing()
        solo_items = [self.btn_c_toggle]
        all_items = solo_items + [self.btn_c_prev, self.btn_c_play, self.btn_c_next, self.btn_c_expand]
        row = lambda items: sum(b.width() for b in items) + c_sp * (len(items) - 1)
        base = m.left() + m.right() + sp + cover
        self.width_compact_solo = base + row(solo_items)
        self.width_compact_controls = base + row(all_items)
        self.width_compact = self.width_compact_controls if self.compact_controls_visible else self.width_compact_solo
        L.invalidate()
        self.width_normal = max(self.width_normal, L.minimumSize().width())
        self.setFixedWidth(self.width_normal)

    def toggle_auto(self):
        self.auto_spotify = not self.auto_spotify
        self.cfg["auto_spotify"] = self.auto_spotify
        save_config(self.cfg)
        try:
            sw.set_autostart(self.auto_spotify)
        except Exception:
            pass
        if self.auto_spotify:
            self._seen_spotify = sw.spotify_running()
            sw.ensure_watcher()
            self._auto_timer.start()
        else:
            self._auto_timer.stop()  # watcher sees the flag and exits by itself
        self.btn_auto.is_active = self.auto_spotify
        self.btn_auto.update()
        self.tray_auto_action.setChecked(self.auto_spotify)
        if self.auto_spotify:
            self._show_volume_toast("Auto Mode: ON", "Opens & closes with Spotify")
        else:
            self._show_volume_toast("Auto Mode: OFF", "Bar stays until you quit")

    def _check_auto_quit(self):
        if sw.spotify_running():
            self._seen_spotify = True
        elif self._seen_spotify:
            self._on_quit()

    def _open_last_shazam(self):
        if self._last_shazam:
            try:
                os.startfile("spotify:search:" + urllib.parse.quote(self._last_shazam))
            except Exception:
                pass

    def _setup_tray(self):
        self.tray_icon = QSystemTrayIcon(self)
        
        # Draw a mini Spotify green circle icon for system tray
        tray_pm = QPixmap(32, 32)
        tray_pm.fill(Qt.GlobalColor.transparent)
        p = QPainter(tray_pm)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        p.setBrush(QBrush(QColor("#1DB954")))
        p.setPen(Qt.PenStyle.NoPen)
        p.drawEllipse(QRectF(2, 2, 28, 28))
        p.setPen(QPen(QColor("#121212"), 2.2, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        # Sound waves
        p.drawArc(QRectF(8, 8, 16, 16), 40 * 16, 100 * 16)
        p.drawArc(QRectF(10, 12, 12, 12), 40 * 16, 100 * 16)
        p.drawArc(QRectF(12, 16, 8, 8), 40 * 16, 100 * 16)
        p.end()

        self.tray_icon.setIcon(QIcon(tray_pm))
        self.tray_icon.setToolTip("Spotify Mini Bar (Alt + N)")

        menu = QMenu()
        self.tray_title_action = menu.addAction("Spotify Mini Bar")
        self.tray_title_action.setEnabled(False)
        menu.addSeparator()

        action_toggle = menu.addAction("Shrink / Expand (Alt + N)")
        action_toggle.triggered.connect(self.toggle_compact)

        action_trans = menu.addAction("Toggle Transparency Mode")
        action_trans.triggered.connect(self.toggle_transparency)

        action_reset = menu.addAction("Reset Position (Bottom Right)")
        action_reset.triggered.connect(self._reset_position_to_default)

        menu.addSeparator()
        self.tray_auto_action = menu.addAction("Auto: Open && Close with Spotify")
        self.tray_auto_action.setCheckable(True)
        self.tray_auto_action.setChecked(self.auto_spotify)
        self.tray_auto_action.triggered.connect(lambda _=False: self.toggle_auto())

        self.tray_shazam_action = menu.addAction("Search Last Shazam in Spotify")
        self.tray_shazam_action.setEnabled(False)
        self.tray_shazam_action.triggered.connect(self._open_last_shazam)

        menu.addSeparator()
        action_quit = menu.addAction("Quit")
        action_quit.triggered.connect(self._on_quit)

        self.tray_icon.setContextMenu(menu)
        self.tray_icon.activated.connect(self._on_tray_activated)
        self.tray_icon.show()

    def _on_tray_activated(self, reason):
        if reason in (QSystemTrayIcon.ActivationReason.Trigger, QSystemTrayIcon.ActivationReason.DoubleClick):
            self.toggle_visibility()

    def _get_active_screen(self):
        """Safely returns the primary screen or fallback screen geometry."""
        screen = QApplication.primaryScreen()
        if screen:
            geom = screen.availableGeometry()
            if geom and geom.isValid() and geom.width() > 0 and geom.height() > 0:
                return geom
        screens = QApplication.screens()
        for s in screens:
            if s:
                geom = s.availableGeometry()
                if geom and geom.isValid() and geom.width() > 0 and geom.height() > 0:
                    return geom
        return QRect(0, 0, 1920, 1080)

    def _apply_initial_position(self):
        screen = self._get_active_screen()
        saved_x = self.cfg.get("x", -1)
        saved_y = self.cfg.get("y", -1)

        # Check if saved position is valid and within screen bounds
        if saved_x >= screen.x() and saved_y >= screen.y() and saved_x < screen.x() + screen.width() - 50 and saved_y < screen.y() + screen.height() - 30:
            self.move(saved_x, saved_y)
        else:
            self._reset_position_to_default()

    def _reset_position_to_default(self):
        screen = self._get_active_screen()
        default_x = screen.x() + screen.width() - self.width() - 28
        default_y = screen.y() + screen.height() - self.height() - 28
        self.move(default_x, default_y)
        self._save_position()

    def _on_screen_changed(self):
        """Clamp bar within visible boundaries when screen resolution or monitor changes."""
        screen = self._get_active_screen()
        cur_x = self.x()
        cur_y = self.y()
        max_x = screen.x() + screen.width() - self.width() - 8
        min_x = screen.x() + 8
        max_y = screen.y() + screen.height() - self.height() - 8
        min_y = screen.y() + 8

        new_x = max(min_x, min(cur_x, max_x))
        new_y = max(min_y, min(cur_y, max_y))

        if new_x != cur_x or new_y != cur_y:
            self.move(new_x, new_y)
            self._save_position()
        if self.menu_overlay and self.menu_overlay.isVisible():
            # Adjust menu position on screen change
            menu_w = self.menu_overlay.width()
            menu_h = self.menu_overlay.height()
            pos_x = self.x() + self.width() - menu_w
            if self.y() - menu_h - 10 >= screen.y():
                pos_y = self.y() - menu_h - 10
            else:
                pos_y = self.y() + self.height() + 10
            self.menu_overlay.move(pos_x, pos_y)
        self.update()

    def _save_position(self):
        self.cfg["x"] = self.x()
        self.cfg["y"] = self.y()
        self.cfg["is_transparent"] = self.is_transparent
        save_config(self.cfg)

    def _apply_opacity(self, immediate=False, custom_val=None):
        if self._quitting:
            return
        if custom_val is not None:
            target = custom_val
        else:
            target = self.opacity_transparent if self.is_transparent else self.opacity_normal

        if immediate:
            self.setWindowOpacity(target)
        else:
            self.opacity_anim.stop()
            self.opacity_anim.setStartValue(self.windowOpacity())
            self.opacity_anim.setEndValue(target)
            self.opacity_anim.start()

    def _sync_menu_position(self):
        """Glues the menu overlay directly to the floating bar as it moves or glides."""
        if hasattr(self, 'menu_overlay') and self.menu_overlay and self.menu_overlay.isVisible():
            screen = self._get_active_screen()
            menu_w = self.menu_overlay.width()
            menu_h = self.menu_overlay.height()
            pos_x = self.x() + self.width() - menu_w
            pos_x = max(screen.x() + 8, min(pos_x, screen.x() + screen.width() - menu_w - 8))
            if self.y() - menu_h - 10 >= screen.y():
                pos_y = self.y() - menu_h - 10
            else:
                pos_y = self.y() + self.height() + 10
            self.menu_overlay.move(pos_x, pos_y)

    def toggle_menu(self):
        """Toggles the dark glass lyrics popup."""
        if self.menu_overlay.isVisible():
            self.btn_menu.is_active = False
            self.btn_menu.update()
            self.menu_overlay.hide_animated()
        else:
            self.btn_menu.is_active = True
            self.btn_menu.update()
            # Position menu directly above or below the bar
            screen = self._get_active_screen()
            menu_w = self.menu_overlay.width()
            menu_h = self.menu_overlay.height()

            # Align menu right edge with bar right edge
            pos_x = self.x() + self.width() - menu_w
            # Position above bar if enough space, else below
            if self.y() - menu_h - 10 >= screen.y():
                pos_y = self.y() - menu_h - 10
            else:
                pos_y = self.y() + self.height() + 10

            self.menu_overlay.show_animated(QPoint(pos_x, pos_y))

    def _on_menu_closed(self):
        self.btn_menu.is_active = False
        self.btn_menu.update()

    def toggle_transparency(self):
        self.is_transparent = not self.is_transparent
        self.btn_trans.is_active = self.is_transparent
        self.btn_trans.update()
        self._apply_opacity(immediate=False)
        if self.menu_overlay.isVisible():
            target_op = self.opacity_transparent if self.is_transparent else 0.98
            self.menu_overlay.setWindowOpacity(max(0.85, target_op))
            self.menu_overlay.update()
        self._save_position()

    def toggle_visibility(self):
        """Alt + N now smoothly animates between full bar and compact mini-player mode."""
        self.toggle_compact()

    def toggle_compact_controls(self):
        """Smoothly collapses or reveals the media controls (prev, play, next) in compact mode."""
        if not self.is_compact:
            return

        self.compact_sub_anim.stop()
        start_w = self.width()
        start_x = self.x()

        if self.compact_controls_visible:
            # Hide controls, shrink to solo album art circle pill
            target_w = self.width_compact_solo
            self._target_x = start_x + (start_w - target_w)
            self._anim_start_x = start_x
            self._anim_start_w = start_w
            self._anim_target_w = target_w
            self.compact_controls_visible = False
            self.btn_c_prev.hide()
            self.btn_c_play.hide()
            self.btn_c_next.hide()
            self.btn_c_expand.hide()
            self.btn_c_toggle.icon_type = "chevron_right"
            self.btn_c_toggle.update()
            self.compact_sub_anim.setStartValue(0.0)
            self.compact_sub_anim.setEndValue(1.0)
            self.compact_sub_anim.start()
        else:
            # Show controls, expand back to full compact mode with buttons
            target_w = self.width_compact_controls
            self._target_x = start_x - (target_w - start_w)
            self._anim_start_x = start_x
            self._anim_start_w = start_w
            self._anim_target_w = target_w
            self.compact_controls_visible = True
            self.btn_c_toggle.icon_type = "chevron_left"
            self.btn_c_toggle.update()
            self.compact_sub_anim.setStartValue(0.0)
            self.compact_sub_anim.setEndValue(1.0)
            self.compact_sub_anim.start()

    def _on_compact_sub_anim_tick(self, progress):
        cur_w = int(round(self._anim_start_w + (self._anim_target_w - self._anim_start_w) * progress))
        cur_x = int(round(self._anim_start_x + (self._target_x - self._anim_start_x) * progress))
        self.setFixedWidth(cur_w)
        self.move(cur_x, self.y())
        self.update()

    def _on_compact_sub_anim_finished(self):
        if self.compact_controls_visible:
            self.setFixedWidth(self.width_compact_controls)
            self.width_compact = self.width_compact_controls
            self.btn_c_prev.show()
            self.btn_c_play.show()
            self.btn_c_next.show()
            self.btn_c_expand.show()
        else:
            self.setFixedWidth(self.width_compact_solo)
            self.width_compact = self.width_compact_solo
            self.btn_c_prev.hide()
            self.btn_c_play.hide()
            self.btn_c_next.hide()
            self.btn_c_expand.hide()
        self._save_position()
        self.update()
        QTimer.singleShot(100, self._optimize_memory)

    def toggle_compact(self):
        now = time.time()
        if now - self._last_toggle_time < 0.25:
            return
        self._last_toggle_time = now

        if not self.isVisible():
            self.show()
            self.raise_()
            self.activateWindow()

        # Stop existing size animations if running
        self.size_anim.stop()
        self.compact_sub_anim.stop()

        start_w = self.width()
        start_x = self.x()

        if self.is_compact:
            # Expand to full normal bar
            target_w = self.width_normal
            self._target_x = start_x - (target_w - start_w)
            self._anim_start_x = start_x
            self._anim_start_w = start_w
            self._anim_target_w = target_w
            self.is_compact = False
            self._sync_ring()
            self.compact_container.hide()
            self.size_anim.setStartValue(0.0)
            self.size_anim.setEndValue(1.0)
            self.size_anim.start()
        else:
            # Shrink to compact pill with media controls
            if self.menu_overlay.isVisible():
                self.menu_overlay.hide_animated()
            target_w = self.width_compact
            self._target_x = start_x + (start_w - target_w)
            self._anim_start_x = start_x
            self._anim_start_w = start_w
            self._anim_target_w = target_w
            self.is_compact = True
            self._sync_ring()
            self.content_container.hide()
            self.size_anim.setStartValue(0.0)
            self.size_anim.setEndValue(1.0)
            self.size_anim.start()

    def _on_size_anim_tick(self, progress):
        # Smooth interpolation of width and right-anchored X position
        cur_w = int(round(self._anim_start_w + (self._anim_target_w - self._anim_start_w) * progress))
        cur_x = int(round(self._anim_start_x + (self._target_x - self._anim_start_x) * progress))
        self.setFixedWidth(cur_w)
        self.move(cur_x, self.y())
        self.update()

    def _on_size_anim_finished(self):
        if not self.is_compact:
            self.setFixedWidth(self.width_normal)
            self.compact_container.hide()
            self.content_container.show()
        else:
            self.setFixedWidth(self.width_compact)
            self.content_container.hide()
            self.compact_container.show()
            if self.compact_controls_visible:
                self.btn_c_prev.show()
                self.btn_c_play.show()
                self.btn_c_next.show()
                self.btn_c_expand.show()
                self.btn_c_toggle.icon_type = "chevron_left"
            else:
                self.btn_c_prev.hide()
                self.btn_c_play.hide()
                self.btn_c_next.hide()
                self.btn_c_expand.hide()
                self.btn_c_toggle.icon_type = "chevron_right"
            self.btn_c_toggle.update()
        self._save_position()
        self.update()
        # Immediately optimize working set RAM after transition
        QTimer.singleShot(100, self._optimize_memory)

    def moveEvent(self, event):
        super().moveEvent(event)
        self._sync_menu_position()

    def showEvent(self, event):
        super().showEvent(event)
        self._on_screen_changed()

    def enterEvent(self, event):
        # In transparent mode, smoothly reveal on hover for easy clicking
        if self.is_transparent:
            self._apply_opacity(immediate=False, custom_val=0.88)
        super().enterEvent(event)

    def leaveEvent(self, event):
        self._set_seek_hover(False)
        # In transparent mode, return to ghost opacity on mouse leave
        if self.is_transparent:
            self._apply_opacity(immediate=False, custom_val=self.opacity_transparent)
        super().leaveEvent(event)

    def mouseDoubleClickEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.toggle_compact()
            event.accept()
            return
        super().mouseDoubleClickEvent(event)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            # Check if click was on the bottom progress bar area (height - 8 to height)
            if event.position().y() >= self.height() - 8 and self.track_dur > 0:
                self._handle_seek(event.position().x())
                event.accept()
                return

            self.inertia_timer.stop()
            self.is_dragging = True
            self.drag_offset = event.globalPosition().toPoint() - self.pos()
            self.mouse_history.clear()
            now = time.time()
            self.mouse_history.append((event.globalPosition().x(), event.globalPosition().y(), now))
            event.accept()

    def _on_seek_tip_anim_tick(self, val):
        self.seek_tip_opacity = float(val)
        self.update()

    def _set_seek_hover(self, active, x_pos=None):
        if x_pos is not None:
            self.seek_hover_x = x_pos
        if self.seek_hover_active != active:
            self.seek_hover_active = active
            self.seek_tip_anim.stop()
            self.seek_tip_anim.setStartValue(self.seek_tip_opacity)
            self.seek_tip_anim.setEndValue(1.0 if active else 0.0)
            self.seek_tip_anim.start()
        elif active:
            self.update()

    def _verify_seek_hover_state(self):
        """Watchdog to guarantee seek hover tooltip immediately fades out whenever mouse leaves seek region."""
        if not self.seek_hover_active and self.seek_tip_opacity <= 0.01:
            return
        if not self.isVisible() or self.is_compact or self.track_dur <= 0:
            self._set_seek_hover(False)
            return
        # Check global cursor position relative to this widget
        cursor_pos = self.mapFromGlobal(self.cursor().pos())
        cx = cursor_pos.x()
        cy = cursor_pos.y()
        bar_x1 = 66.0
        bar_x2 = self.width() - 24.0
        if cy < self.height() - 9 or cy > self.height() or cx < bar_x1 or cx > bar_x2:
            self._set_seek_hover(False)

    def mouseMoveEvent(self, event):
        # Track 60 FPS hover on seek bar with precision bounds (only the bottom 8px strip)
        px = event.position().x()
        py = event.position().y()
        bar_x1 = 66.0
        bar_x2 = self.width() - 24.0
        if not self.is_compact and self.track_dur > 0 and py >= self.height() - 8 and px >= bar_x1 and px <= bar_x2:
            self._set_seek_hover(True, px)
        elif self.seek_hover_active:
            self._set_seek_hover(False)

        if self.is_dragging and event.buttons() == Qt.MouseButton.LeftButton:
            new_pos = event.globalPosition().toPoint() - self.drag_offset
            self.move(new_pos)
            self._sync_menu_position()
            now = time.time()
            self.mouse_history.append((event.globalPosition().x(), event.globalPosition().y(), now))
            event.accept()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton and self.is_dragging:
            self.is_dragging = False
            now = time.time()
            self.mouse_history.append((event.globalPosition().x(), event.globalPosition().y(), now))
            event.accept()

            # Multi-window velocity sampling to reliably capture both long sweeps and fast flick releases
            candidates = []
            for window_sec in (0.04, 0.08, 0.12, 0.18):
                recent = [p for p in self.mouse_history if (now - p[2]) <= window_sec]
                if len(recent) >= 2:
                    dt = recent[-1][2] - recent[0][2]
                    if dt >= 0.005:
                        vx = (recent[-1][0] - recent[0][0]) / dt
                        vy = (recent[-1][1] - recent[0][1]) / dt
                        spd = math.hypot(vx, vy)
                        candidates.append((vx, vy, spd))

            if candidates:
                best_vx, best_vy, best_spd = max(candidates, key=lambda c: c[2])
                if best_spd > 90.0:  # Natural fling threshold
                    max_speed = 4500.0
                    if best_spd > max_speed:
                        scale = max_speed / best_spd
                        best_vx *= scale
                        best_vy *= scale
                    self.inertia_vx = best_vx
                    self.inertia_vy = best_vy
                    self.cur_phys_x = float(self.x())
                    self.cur_phys_y = float(self.y())
                    self.inertia_timer.start()
                    return

            self._save_position()

    def _on_inertia_tick(self):
        fps_dt = 1.0 / 60.0
        self.cur_phys_x += self.inertia_vx * fps_dt
        self.cur_phys_y += self.inertia_vy * fps_dt

        # Exponential decay friction for a butter-smooth glide (0.91 decay factor for longer, satisfying throw)
        self.inertia_vx *= 0.91
        self.inertia_vy *= 0.91

        # Screen boundaries with gentle rubber bounce
        screen = self._get_active_screen()
        min_x = float(screen.x() + 8)
        max_x = float(screen.x() + screen.width() - self.width() - 8)
        min_y = float(screen.y() + 8)
        max_y = float(screen.y() + screen.height() - self.height() - 8)

        if self.cur_phys_x < min_x:
            self.cur_phys_x = min_x
            self.inertia_vx = -self.inertia_vx * 0.35
        elif self.cur_phys_x > max_x:
            self.cur_phys_x = max_x
            self.inertia_vx = -self.inertia_vx * 0.35

        if self.cur_phys_y < min_y:
            self.cur_phys_y = min_y
            self.inertia_vy = -self.inertia_vy * 0.35
        elif self.cur_phys_y > max_y:
            self.cur_phys_y = max_y
            self.inertia_vy = -self.inertia_vy * 0.35

        self.move(int(round(self.cur_phys_x)), int(round(self.cur_phys_y)))
        self._sync_menu_position()

        # Stop when velocity drops below perceptible threshold
        if math.hypot(self.inertia_vx, self.inertia_vy) < 18.0:
            self.inertia_timer.stop()
            self._save_position()

    def _handle_seek(self, click_x):
        bar_left = self.BAR_X1
        bar_right = self.width() - self.BAR_PAD_R
        bar_w = bar_right - bar_left
        ratio = max(0.0, min(1.0, (click_x - bar_left) / bar_w))
        target_sec = ratio * self.track_dur
        self.track_pos = target_sec
        self._pos_stamp = time.monotonic()
        self.update()
        self.spotify_worker.send_command("seek", target_sec)

    def _on_play_pause_clicked(self):
        # Optimistic UI update on both full and compact buttons
        new_icon = "play" if self.btn_play.icon_type == "pause" else "pause"
        for btn in (self.btn_play, self.btn_c_play):
            btn.icon_type = new_icon
            btn.update()
        self.spotify_worker.send_command("toggle_play")

    def wheelEvent(self, event):
        # Mouse wheel over bar controls volume: Up = +5%, Down = -5%
        delta = event.angleDelta().y()
        if delta > 0:
            self._adjust_volume(0.05)
        elif delta < 0:
            self._adjust_volume(-0.05)
        event.accept()

    def _display_pos(self):
        """Live playback position: last known position + time elapsed while playing."""
        if self._is_playing and self.track_dur > 0:
            return min(self.track_dur, self.track_pos + (time.monotonic() - self._pos_stamp))
        return self.track_pos

    def _sync_ring(self):
        if self.is_compact and self.track_dur > 0:
            self.cover_art.ring_progress = self._display_pos() / self.track_dur
        else:
            self.cover_art.ring_progress = -1.0
        self.cover_art.update()

    def _on_frame(self):
        if not self.isVisible():
            return
        self.cover_art.angle = (self.cover_art.angle + 0.6) % 360.0  # ~20 s per turn
        self._sync_ring()
        if not self.is_compact:
            self.update(0, self.height() - 22, self.width(), 22)  # progress strip + seek tooltip
        if self.menu_overlay.isVisible():
            self.menu_overlay.update_position(self._display_pos())

    def _set_accent(self, color):
        color = QColor(color)
        if color == self._accent_target:
            return
        self._accent_target = color
        self._accent_from = QColor(self.accent_color)
        self.accent_anim.stop()
        self.accent_anim.start()
        self.menu_overlay.set_accent(color)

    def _on_accent_tick(self, t):
        self.accent_color = mix_color(self._accent_from, self._accent_target, float(t))
        self.cover_art.ring_color = self.accent_color
        self.artist_label.set_color(mix_color(QColor("#A0A0A5"), self.accent_color, 0.4))
        self.update()

    def _adjust_volume(self, delta):
        pct, target = change_volume(delta)
        if pct is not None:
            self._show_volume_toast(f"Volume: {pct}%", f"{target} Volume")

    def _show_volume_toast(self, title_text, artist_text):
        if not self._is_showing_toast:
            self._saved_title = self.title_label.text_content
            self._saved_artist = self.artist_label.text_content
            self._is_showing_toast = True

        self.title_label.set_text(title_text)
        self.artist_label.set_text(artist_text)
        self._vol_toast_timer.start(1400)

    def _restore_labels_after_toast(self):
        self._is_showing_toast = False
        self.title_label.set_color("#FFFFFF")
        self.title_label.set_text(self._saved_title)
        self.artist_label.set_text(self._saved_artist)

    def _trigger_shazam(self):
        if self.shazam_worker and self.shazam_worker.isRunning():
            return

        self.btn_shazam.is_active = True
        self.btn_shazam.update()

        # Stop toast timer so Spotify updates don't prematurely overwrite Shazam's progress
        self._vol_toast_timer.stop()
        if not self._is_showing_toast:
            self._saved_title = self.title_label.text_content
            self._saved_artist = self.artist_label.text_content
            self._is_showing_toast = True

        self.title_label.set_color("#33C8FF")
        self.title_label.set_text("Listening...")
        self.artist_label.set_text("Shazam · capturing system audio")

        self.shazam_worker = ShazamWorker()
        self.shazam_worker.status_updated.connect(self._on_shazam_status)
        self.shazam_worker.song_found.connect(self._on_shazam_result)
        self.shazam_worker.finished.connect(self._on_shazam_finished)
        self.shazam_worker.start()

    def _on_shazam_status(self, msg):
        self.title_label.set_text(msg)
        self.artist_label.set_text("Shazam")

    def _on_shazam_result(self, result):
        self._is_showing_toast = True
        if result.get('success'):
            title = result.get('title', 'Unknown Track')
            artist = result.get('artist', 'Unknown Artist')
            self._last_shazam = f"{title} {artist}"
            QApplication.clipboard().setText(f"{artist} - {title}")
            self.tray_shazam_action.setText(f"Search \"{title[:24]}\" in Spotify")
            self.tray_shazam_action.setEnabled(True)
            self.title_label.set_color("#33C8FF")
            self.title_label.set_text(title)
            self.artist_label.set_text(f"{artist} · copied")
        else:
            self.title_label.set_color("#FF9F0A")
            self.title_label.set_text(result.get('title', 'Track Not Found'))
            self.artist_label.set_text(result.get('artist', 'No audio detected'))

        # Display Shazam result in bar for 8 seconds before resuming Spotify track
        self._vol_toast_timer.start(8000)

    def _on_shazam_finished(self):
        self.btn_shazam.is_active = False
        self.btn_shazam.update()

    def _ensure_topmost(self):
        # Keeps bar and open menu floating over fullscreen games and apps
        if self.isVisible():
            try:
                hwnd = int(self.winId())
                if hwnd:
                    HWND_TOPMOST = -1
                    SWP_NOMOVE = 0x0002
                    SWP_NOSIZE = 0x0001
                    SWP_NOACTIVATE = 0x0010
                    user32.SetWindowPos(hwnd, HWND_TOPMOST, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE | SWP_NOACTIVATE)
                if self.menu_overlay and self.menu_overlay.isVisible():
                    m_hwnd = int(self.menu_overlay.winId())
                    if m_hwnd:
                        user32.SetWindowPos(m_hwnd, HWND_TOPMOST, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE | SWP_NOACTIVATE)
            except Exception:
                pass

    def _on_spotify_update(self, data):
        title = data.get("title", "")
        artist = data.get("artist", "")
        is_playing = data.get("is_playing", False)
        thumb_bytes = data.get("thumbnail_bytes")

        # Only re-anchor the local clock on real jumps (seek, track change, pause) to avoid jitter
        reported = data.get("position_sec", 0.0)
        self.track_dur = data.get("duration_sec", 0.0)
        if not is_playing or not self._is_playing or abs(reported - self._display_pos()) > 0.8:
            self.track_pos = reported
            self._pos_stamp = time.monotonic()
        self._is_playing = is_playing

        if is_playing and not self._frame_timer.isActive():
            self._frame_timer.start()
        elif not is_playing and self._frame_timer.isActive():
            self._frame_timer.stop()

        # Do not overwrite label if displaying volume toast or Shazam result
        if not self._is_showing_toast:
            self.title_label.set_text(title)
            self.artist_label.set_text(artist)
        else:
            self._saved_title = title
            self._saved_artist = artist

        # Update Play/Pause button icon
        expected_icon = "pause" if is_playing else "play"
        for btn in (self.btn_play, self.btn_c_play):
            if btn.icon_type != expected_icon:
                btn.icon_type = expected_icon
                btn.update()

        # Cover art & accent: only decode when the thumbnail actually changed (worker re-sends cached bytes every tick)
        loaded_pm = None
        if thumb_bytes != self._last_thumb:
            self._last_thumb = thumb_bytes
            pm = QPixmap()
            if thumb_bytes and pm.loadFromData(thumb_bytes):
                loaded_pm = pm
                self.cover_art.set_pixmap(pm)
                self._set_accent(extract_accent_color(pm))
            else:
                self.cover_art.set_pixmap(None)
                self._set_accent(SPOTIFY_GREEN)

        # Update menu overlay track info & lyrics if track changed, and sync real-time position
        if self.menu_overlay:
            self.menu_overlay.update_track_info(title, artist, loaded_pm)
            if self.menu_overlay.isVisible():
                self.menu_overlay.update_position(self._display_pos())

        # Update tray tooltip
        if title and artist:
            self.tray_icon.setToolTip(f"Spotify: {title} - {artist} (Alt + N)")
            self.tray_title_action.setText(f"♪ {title[:28]}")

        self._sync_ring()
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        w, h = self.width(), self.height()
        radius = h / 2.0  # Fully rounded pill
        acc = self.accent_color

        bg_rect = QRectF(0.5, 0.5, w - 1.0, h - 1.0)
        bg_path = QPainterPath()
        bg_path.addRoundedRect(bg_rect, radius, radius)

        # Deep obsidian glass fill (adjusts opacity cleanly)
        bg_alpha = 246 if not self.is_transparent else 215
        painter.fillPath(bg_path, QBrush(QColor(18, 18, 22, bg_alpha)))

        # Album-tinted ambient wash flowing out from the artwork side
        wash = QLinearGradient(0, 0, w, 0)
        wash.setColorAt(0.0, with_alpha(acc, 75))
        wash.setColorAt(min(1.0, 160.0 / w), with_alpha(acc, 20))
        wash.setColorAt(1.0, with_alpha(acc, 0))
        painter.fillPath(bg_path, QBrush(wash))

        # Soft glass highlight on the top half
        gloss = QLinearGradient(0, 0, 0, h)
        gloss.setColorAt(0.0, QColor(255, 255, 255, 18))
        gloss.setColorAt(0.5, QColor(255, 255, 255, 0))
        painter.fillPath(bg_path, QBrush(gloss))

        # Border: accent near the artwork fading to a neutral hairline
        border = QLinearGradient(0, 0, w, 0)
        border.setColorAt(0.0, with_alpha(acc, 130))
        border.setColorAt(min(1.0, 200.0 / w), QColor(255, 255, 255, 28))
        border.setColorAt(1.0, QColor(255, 255, 255, 18))
        painter.setPen(QPen(QBrush(border), 1.0))
        painter.drawPath(bg_path)

        # Bottom progress bar, thickens with a playhead knob while hovering
        if self.track_dur > 0 and not self.is_compact:
            bar_y = h - 3.5
            bar_x1 = self.BAR_X1
            bar_x2 = w - self.BAR_PAD_R
            total_w = bar_x2 - bar_x1
            tip_alpha = self.seek_tip_opacity
            thick = 1.8 + 1.2 * tip_alpha

            painter.save()
            painter.setClipPath(bg_path)
            painter.setPen(QPen(QColor(255, 255, 255, 24), thick, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
            painter.drawLine(QPointF(bar_x1, bar_y), QPointF(bar_x2, bar_y))

            progress_ratio = max(0.0, min(1.0, self._display_pos() / self.track_dur))
            fill_w = total_w * progress_ratio
            active_color = acc
            if fill_w > 0:
                fill = QLinearGradient(bar_x1, 0, bar_x1 + fill_w, 0)
                fill.setColorAt(0.0, with_alpha(acc, 150))
                fill.setColorAt(1.0, acc.lighter(118))
                painter.setPen(QPen(QBrush(fill), thick, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
                painter.drawLine(QPointF(bar_x1, bar_y), QPointF(bar_x1 + fill_w, bar_y))
            painter.restore()

            if tip_alpha > 0.02:
                painter.setPen(Qt.PenStyle.NoPen)
                painter.setBrush(QBrush(QColor(255, 255, 255, int(255 * tip_alpha))))
                painter.drawEllipse(QPointF(bar_x1 + fill_w, bar_y), 3.0 * tip_alpha, 3.0 * tip_alpha)

            # Seek Hover Tooltip with Live Time Preview & Smooth Fade Animation
            if tip_alpha > 0.02 and self.seek_hover_x >= bar_x1 and self.seek_hover_x <= bar_x2:
                hover_ratio = max(0.0, min(1.0, (self.seek_hover_x - bar_x1) / total_w))
                hover_sec = hover_ratio * self.track_dur
                
                # Format time cleanly as mm:ss
                h_min = int(hover_sec // 60)
                h_sec = int(hover_sec % 60)
                time_str = f"{h_min}:{h_sec:02d}"

                # Draw ultra-compact floating micro-capsule (does not collide with text or buttons)
                tip_font = QFont("Segoe UI", 7, QFont.Weight.Bold)
                painter.setFont(tip_font)
                fm = QFontMetrics(tip_font)
                str_w = fm.horizontalAdvance(time_str)
                tip_w = str_w + 8
                tip_h = 12
                tip_x = max(bar_x1, min(self.seek_hover_x - (tip_w / 2.0), bar_x2 - tip_w))
                # Slight vertical float animation linked with opacity
                tip_y = bar_y - tip_h - 1.0 - (1.5 * tip_alpha)

                tip_rect = QRectF(tip_x, tip_y, tip_w, tip_h)
                tip_path = QPainterPath()
                tip_path.addRoundedRect(tip_rect, 3.5, 3.5)

                bg_a = int(245 * tip_alpha)
                border_a = int(60 * tip_alpha)
                text_a = int(255 * tip_alpha)

                painter.fillPath(tip_path, QBrush(QColor(10, 10, 14, bg_a)))
                painter.setPen(QPen(QColor(255, 255, 255, border_a), 0.7))
                painter.drawPath(tip_path)

                act_r = active_color.red()
                act_g = active_color.green()
                act_b = active_color.blue()
                painter.setPen(QColor(act_r, act_g, act_b, text_a))
                painter.drawText(tip_rect, Qt.AlignmentFlag.AlignCenter, time_str)

        painter.end()

    def _optimize_memory(self):
        try:
            gc.collect()
            h_process = ctypes.windll.kernel32.OpenProcess(0x1F0FFF, False, os.getpid())
            if h_process:
                ctypes.windll.psapi.EmptyWorkingSet(h_process)
                ctypes.windll.kernel32.CloseHandle(h_process)
        except Exception:
            pass

    def _on_quit(self):
        # Fade out, then shut down
        if self._quitting:
            return
        self._quitting = True
        if self.menu_overlay.isVisible():
            self.menu_overlay.hide_animated()
        self.opacity_anim.stop()
        self.opacity_anim.setStartValue(self.windowOpacity())
        self.opacity_anim.setEndValue(0.0)
        self.opacity_anim.finished.connect(self._finish_quit)
        self.opacity_anim.start()

    def _finish_quit(self):
        self._frame_timer.stop()
        self.hotkey_worker.stop()
        self.spotify_worker.stop()
        if self.menu_overlay:
            self.menu_overlay.close()
        self.tray_icon.hide()
        QApplication.quit()


def main():
    # Robust Windows Mutex for single instance: does not get stuck if process terminates abruptly
    mutex = ctypes.windll.kernel32.CreateMutexW(None, False, "SpotifyMiniBar_Global_Mutex")
    ERROR_ALREADY_EXISTS = 183
    if ctypes.windll.kernel32.GetLastError() == ERROR_ALREADY_EXISTS:
        # Another instance is already running
        sys.exit(0)

    app = QApplication(sys.argv)
    app.setApplicationName("SpotifyMiniBar")
    app.setQuitOnLastWindowClosed(False)
    app.setStyleSheet("""
        QToolTip { background: #18181C; color: #EDEDED; border: 1px solid #2E2E34;
                   padding: 4px 8px; font: 9pt 'Segoe UI'; }
        QMenu { background: #18181C; color: #EDEDED; border: 1px solid #2E2E34;
                padding: 6px; font: 9pt 'Segoe UI'; }
        QMenu::item { padding: 6px 22px 6px 24px; border-radius: 5px; }
        QMenu::item:selected { background: #1DB954; color: #0E0E10; }
        QMenu::item:disabled { color: #8E8E93; }
        QMenu::separator { height: 1px; background: #2E2E34; margin: 4px 8px; }
    """)

    window = SpotifyBarWindow()
    window.show()

    ret = app.exec()
    if mutex:
        ctypes.windll.kernel32.CloseHandle(mutex)
    sys.exit(ret)


if __name__ == "__main__":
    main()
