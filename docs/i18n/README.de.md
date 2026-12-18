<div align="center">

<img src="../../docs/media/banner.svg" alt="Spotify TaskBar Pro" width="100%">

<img src="https://readme-typing-svg.demolab.com?font=Segoe+UI&weight=700&size=22&duration=2600&pause=700&color=1DB954&center=true&vCenter=true&width=520&lines=Live%20synced%20lyrics%3BBuilt-in%20Shazam%3BAlbum-color%20UI%3BSpinning%20vinyl%20cover%3BOpens%20%26%20closes%20with%20Spotify" alt="">

### Ein kleiner schwebender Spotify-Miniplayer für Windows — Live-Songtexte, Shazam, Albumfarben-UI und butterweiche Animationen.

<a href="https://github.com/jeaxwdd/SpotifyTaskBarPro/releases/latest"><img src="https://img.shields.io/github/v/release/jeaxwdd/SpotifyTaskBarPro?style=for-the-badge&color=1DB954&label=release" alt=""> <img src="https://img.shields.io/github/downloads/jeaxwdd/SpotifyTaskBarPro/total?style=for-the-badge&color=33C8FF" alt=""> <img src="https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6?style=for-the-badge&logo=windows&logoColor=white" alt=""> <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt=""> <img src="https://img.shields.io/badge/PyQt6-41CD52?style=for-the-badge&logo=qt&logoColor=white" alt=""></a>

<sub><a href="../../README.md">🇬🇧 English</a> · <a href="../../docs/i18n/README.tr.md">🇹🇷 Türkçe</a> · <b>🇩🇪 Deutsch</b> · <a href="../../docs/i18n/README.fr.md">🇫🇷 Français</a> · <a href="../../docs/i18n/README.es.md">🇪🇸 Español</a> · <a href="../../docs/i18n/README.it.md">🇮🇹 Italiano</a> · <a href="../../docs/i18n/README.pt-BR.md">🇧🇷 Português</a> · <a href="../../docs/i18n/README.ru.md">🇷🇺 Русский</a> · <a href="../../docs/i18n/README.ja.md">🇯🇵 日本語</a> · <a href="../../docs/i18n/README.zh-CN.md">🇨🇳 简体中文</a> · <a href="../../docs/i18n/README.ko.md">🇰🇷 한국어</a> · <a href="../../docs/i18n/README.ar.md">🇸🇦 العربية</a> · <a href="../../docs/i18n/README.hi.md">🇮🇳 हिन्दी</a></sub>

<br><br><img src="../../docs/media/hero.gif" alt="demo" width="760">

</div>


Songs überspringen, synchronisierte Texte lesen und jeden Song auf deinem PC erkennen, ohne dein Spiel oder deine Arbeit per Alt-Tab zu verlassen. Spotify TaskBar Pro ist ein natives Python + Qt-Widget, das über allem schwebt, die Farbe des gehörten Albums annimmt und sich per Hotkey verkleinert.


## ✨ Funktionen

| | |
|---|---|
| **🎨 Albumfarben-UI** | Leiste, Fortschrittslinie, Rahmenleuchten und Textpanel gehen sanft in die Hauptfarbe des Covers über. |
| **💿 Drehendes Vinyl-Cover** | Das Cover dreht sich wie eine Schallplatte, stoppt bei Pause und blendet beim Titelwechsel über. |
| **🎤 Live-synchronisierte Texte** | Textpanel im Spotify-Stil: vergangene / aktuelle / kommende Zeilen, sanftes Scrollen, Download nur bei geöffnetem Panel. |
| **🔍 Integriertes Shazam** | Erkennt alles, was deine Lautsprecher abspielen (YouTube, Spiele, Discord…). Stille-Erkennung, zweiter Versuch, Ergebnis in die Zwischenablage. |
| **⚡ Automodus** | Öffnet sich optional mit Spotify und schließt sich mit Spotify — 0 RAM, solange Spotify aus ist. |
| **🎛️ Kompakt- & Solomodus** | Alt + N verkleinert die Leiste zu einer Mini-Pille mit Mediensteuerung oder zu einem drehenden Cover mit Fortschrittsring. |
| **⏱️ Flüssige Suchleiste** | 60-FPS-Fortschritt, Hover-Vorschau mit Zeit-Tooltip, Klick zum Springen. |
| **🖱️ Physik beim Ziehen** | Wirf die Leiste über den Bildschirm; sie gleitet mit Trägheit und federt sanft von den Rändern ab. |
| **✨ Feine Mikroanimationen** | Weiche Hover-Effekte, Druck-Feedback, Play/Pause-Morph, Pfeil-Flip, Shazam-Wellen, Ein-/Ausblenden. |
| **🎮 Immer im Vordergrund** | Bleibt über Vollbildspielen sichtbar; Transparenzmodus (Geist) mit Einblenden beim Hovern. |

## 📸 Screenshots

<div align="center">

<img src="../../docs/media/full.png" alt="Volle Leiste" width="760"><br><sub>Volle Leiste</sub><br><br>
<img src="../../docs/media/compact.png" alt="Kompaktmodus" width="378"> <img src="../../docs/media/solo.png" alt="Solomodus" width="378"><br><sub>Kompaktmodus · Solomodus</sub><br><br>
<img src="../../docs/media/shazam.gif" alt="Shazam in Aktion" width="760"><br><sub>Shazam in Aktion</sub><br><br>
<img src="../../docs/media/lyrics.png" alt="Live-synchronisierte Texte" width="460"><br><sub>Live-synchronisierte Texte</sub>

</div>


## 🚀 Installation

1. Lade **SpotifyTaskBarPro-v2.0.0.zip** aus dem [neuesten Release](https://github.com/jeaxwdd/SpotifyTaskBarPro/releases/latest) herunter und entpacke es.
2. Doppelklicke auf **Setup.bat**.
3. Setup findet Python (oder installiert Python 3.11 automatisch), installiert die Bibliotheken und erstellt eine Desktop-Verknüpfung.
4. Die Leiste erscheint unten rechts. Mit **Alt + N** jederzeit verkleinern / vergrößern.

## ⌨️ Steuerung

| Steuerung | Aktion |
|---|---|
| **Alt + N** · 🖱️🖱️ | Kompakt / volle Größe |
| 🖱️ ↗ | Leiste ziehen & werfen |
| ━━●━━ | Untere Linie: Vorschau & Springen |
| ⏮ ⏯ ⏭ | Zurück · Play/Pause · Weiter |
| − / + | Lautstärke −5% / +5% (Mausrad geht auch) |
| ••• | Textpanel öffnen |
| S (Shazam) | Song auf dem PC erkennen (Shazam) |
| ◐ | Transparenzmodus umschalten |
| ⏻ | Automodus: mit Spotify öffnen & schließen |
| – | In den Kompaktmodus |
| ✕ | Beenden |
| ❮ / ❯ | Kompaktmodus: Medientasten ein-/ausblenden |

## ⚡ Automodus

Klicke auf **⏻** (oder *Auto: Open & Close with Spotify* im Tray-Menü). Ein winziger Watcher (nur ctypes, kein Qt) startet mit Windows. Startet Spotify, öffnet sich die Leiste; beendet sich Spotify, schließt sich die Leiste komplett. Manuelles Schließen bei laufendem Spotify wird respektiert. Beim Ausschalten wird der Autostart-Eintrag entfernt und der Watcher beendet sich selbst.

## 🪶 Leistung

- Natives Python + Qt — kein Chromium / Electron.
- Gemessen ~30 MB privater Speicher; der Task-Manager zeigt dank Working-Set-Trimming nur wenige MB.
- Shazam läuft in einem separaten, kurzlebigen Prozess — Audio-/KI-Bibliotheken bleiben nie im Speicher.
- Der Animationstimer läuft nur bei Wiedergabe; Texte werden nur bei geöffnetem Panel geladen.

## 📋 Voraussetzungen

- Windows 10 / 11
- Spotify-Desktop-App
- Python 3.10+ (wird von Setup.bat bei Bedarf installiert)

## ❓ FAQ

<details><summary><b>Die Leiste zeigt „Waiting for Spotify…“</b></summary>

Öffne die Spotify-Desktop-App und starte einen Song. Die Leiste liest Spotify über die Windows-Mediensteuerung.
</details>

<details><summary><b>Shazam meldet „No Audio Playing“</b></summary>

Shazam hört die Lautsprecherausgabe ab. Stelle sicher, dass wirklich Ton läuft und nicht stummgeschaltet ist.
</details>

<details><summary><b>Wie beende ich es komplett?</b></summary>

Klicke ✕ auf der Leiste, nutze Quit im Tray-Menü oder starte app/Durdur.bat.
</details>


---
<div align="center"><sub>Nicht mit Spotify AB oder Shazam/Apple verbunden oder von ihnen unterstützt. Alle Marken gehören ihren Inhabern.</sub></div>
