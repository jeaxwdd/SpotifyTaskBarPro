<div align="center">

<img src="docs/media/banner.svg" alt="Spotify TaskBar Pro" width="100%">

<img src="https://readme-typing-svg.demolab.com?font=Segoe+UI&weight=700&size=22&duration=2600&pause=700&color=1DB954&center=true&vCenter=true&width=520&lines=Live%20synced%20lyrics%3BBuilt-in%20Shazam%3BAlbum-color%20UI%3BSpinning%20vinyl%20cover%3BOpens%20%26%20closes%20with%20Spotify" alt="">

### A tiny floating Spotify mini player for Windows — live lyrics, Shazam, album-colored UI and buttery animations.

<a href="https://github.com/jeaxwdd/SpotifyTaskBarPro/releases/latest"><img src="https://img.shields.io/github/v/release/jeaxwdd/SpotifyTaskBarPro?style=for-the-badge&color=1DB954&label=release" alt=""> <img src="https://img.shields.io/github/downloads/jeaxwdd/SpotifyTaskBarPro/total?style=for-the-badge&color=33C8FF" alt=""> <img src="https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6?style=for-the-badge&logo=windows&logoColor=white" alt=""> <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt=""> <img src="https://img.shields.io/badge/PyQt6-41CD52?style=for-the-badge&logo=qt&logoColor=white" alt=""></a>

<sub><b>🇬🇧 English</b> · <a href="docs/i18n/README.tr.md">🇹🇷 Türkçe</a> · <a href="docs/i18n/README.de.md">🇩🇪 Deutsch</a> · <a href="docs/i18n/README.fr.md">🇫🇷 Français</a> · <a href="docs/i18n/README.es.md">🇪🇸 Español</a> · <a href="docs/i18n/README.it.md">🇮🇹 Italiano</a> · <a href="docs/i18n/README.pt-BR.md">🇧🇷 Português</a> · <a href="docs/i18n/README.ru.md">🇷🇺 Русский</a> · <a href="docs/i18n/README.ja.md">🇯🇵 日本語</a> · <a href="docs/i18n/README.zh-CN.md">🇨🇳 简体中文</a> · <a href="docs/i18n/README.ko.md">🇰🇷 한국어</a> · <a href="docs/i18n/README.ar.md">🇸🇦 العربية</a> · <a href="docs/i18n/README.hi.md">🇮🇳 हिन्दी</a></sub>

<br><br><img src="docs/media/hero.gif" alt="demo" width="760">

<a href="https://jeaxtech.org/apps/spotifytaskbarpro"><img alt="Download on jeaxtech.org" src="https://img.shields.io/badge/Download%20on-jeaxtech.org-8dff6a?style=for-the-badge&labelColor=0b1220"></a>

</div>


Skip songs, read synced lyrics and identify any song playing on your PC without ever alt-tabbing out of your game or work. Spotify TaskBar Pro is a native Python + Qt widget that floats above everything, takes the color of the album you are listening to, and gets out of your way with one hotkey.


## ✨ Features

| | |
|---|---|
| **🎨 Album-color UI** | The bar, progress line, border glow and lyrics panel smoothly blend into the dominant color of the current cover art. |
| **💿 Spinning vinyl cover** | Artwork rotates like a record while music plays, stops on pause and cross-fades on track change. |
| **🎤 Live synced lyrics** | Spotify-style lyrics panel: past / current / upcoming lines, smooth auto-scroll, fetched only while the panel is open. |
| **🔍 Built-in Shazam** | Identifies anything your speakers play (YouTube, games, Discord…). Silence detection, automatic second try, result copied to clipboard. |
| **⚡ Auto mode** | Optionally opens together with Spotify and closes when Spotify closes — zero RAM while Spotify is off. |
| **🎛️ Compact & solo modes** | Alt + N shrinks the bar to a mini pill with media controls, or a single spinning cover with a circular progress ring. |
| **⏱️ Smooth seek bar** | 60 FPS interpolated progress, hover preview with time tooltip, click to seek. |
| **🖱️ Physics dragging** | Throw the bar across the screen; it glides with inertia and bounces softly off the edges. |
| **✨ Polished micro-animations** | Eased hover fades, press bounce, play/pause morph, chevron flip, Shazam ripple, fade-in / fade-out. |
| **🎮 Always on top** | Stays visible over fullscreen games and apps; transparency (ghost) mode with hover reveal. |

## 📸 Screenshots

<div align="center">

<img src="docs/media/full.png" alt="Full bar" width="760"><br><sub>Full bar</sub><br><br>
<img src="docs/media/compact.png" alt="Compact mode" width="378"> <img src="docs/media/solo.png" alt="Solo mode" width="378"><br><sub>Compact mode · Solo mode</sub><br><br>
<img src="docs/media/shazam.gif" alt="Shazam in action" width="760"><br><sub>Shazam in action</sub><br><br>
<img src="docs/media/lyrics.png" alt="Live synced lyrics" width="460"><br><sub>Live synced lyrics</sub>

</div>


## 🚀 Installation

1. Download **SpotifyTaskBarPro-v2.0.0.zip** from the [latest release](https://github.com/jeaxwdd/SpotifyTaskBarPro/releases/latest) and extract it anywhere.
2. Double-click **Setup.bat**.
3. Setup finds Python (or installs Python 3.11 automatically), installs the libraries and creates a desktop shortcut.
4. The bar appears in the bottom-right corner. Press **Alt + N** any time to shrink / expand it.

## ⌨️ Controls

| Control | Action |
|---|---|
| **Alt + N** · 🖱️🖱️ | Shrink to compact / expand |
| 🖱️ ↗ | Drag & throw the bar |
| ━━●━━ | Hover / click the bottom line to preview & seek |
| ⏮ ⏯ ⏭ | Previous · Play/Pause · Next |
| − / + | Volume −5% / +5% (mouse wheel works too) |
| ••• | Open the lyrics panel |
| S (Shazam) | Identify the song playing on your PC (Shazam) |
| ◐ | Toggle transparency (ghost) mode |
| ⏻ | Auto mode: open & close with Spotify |
| – | Shrink to compact mode |
| ✕ | Quit |
| ❮ / ❯ | Compact mode: hide / show media buttons |

## ⚡ Auto mode

Click the **⏻** button (or *Auto: Open & Close with Spotify* in the tray menu). A tiny watcher (ctypes only, no Qt) is registered to start with Windows. When Spotify starts, the bar opens; when Spotify exits, the bar closes completely. Closing the bar manually while Spotify is running is respected. Turning the option off removes the startup entry and the watcher exits by itself.

## 🪶 Performance

- Native Python + Qt — no Chromium / Electron.
- Measured ~30 MB private memory; Task Manager shows only a few MB thanks to periodic working-set trimming.
- Shazam runs in a separate short-lived process, so audio/AI libraries never stay in memory.
- Animation timer runs only while music is playing; lyrics are downloaded only when the panel is open.

## 📋 Requirements

- Windows 10 / 11
- Spotify desktop app
- Python 3.10+ (installed automatically by Setup.bat if missing)

## ❓ FAQ

<details><summary><b>The bar says “Waiting for Spotify…”</b></summary>

Open the Spotify desktop app and start a song. The bar reads Spotify through Windows media controls.
</details>

<details><summary><b>Shazam says “No Audio Playing”</b></summary>

Shazam listens to what your speakers output. Make sure sound is actually playing and not muted.
</details>

<details><summary><b>How do I stop it completely?</b></summary>

Click ✕ on the bar, use Quit in the tray menu, or run app/Durdur.bat.
</details>


---
<div align="center"><sub>Not affiliated with, endorsed by or connected to Spotify AB or Shazam/Apple. All trademarks belong to their owners.</sub></div>
