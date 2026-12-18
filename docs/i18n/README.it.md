<div align="center">

<img src="../../docs/media/banner.svg" alt="Spotify TaskBar Pro" width="100%">

<img src="https://readme-typing-svg.demolab.com?font=Segoe+UI&weight=700&size=22&duration=2600&pause=700&color=1DB954&center=true&vCenter=true&width=520&lines=Live%20synced%20lyrics%3BBuilt-in%20Shazam%3BAlbum-color%20UI%3BSpinning%20vinyl%20cover%3BOpens%20%26%20closes%20with%20Spotify" alt="">

### Un piccolo mini player Spotify fluttuante per Windows — testi live, Shazam, interfaccia col colore dell'album e animazioni fluide.

<a href="https://github.com/jeaxwdd/SpotifyTaskBarPro/releases/latest"><img src="https://img.shields.io/github/v/release/jeaxwdd/SpotifyTaskBarPro?style=for-the-badge&color=1DB954&label=release" alt=""> <img src="https://img.shields.io/github/downloads/jeaxwdd/SpotifyTaskBarPro/total?style=for-the-badge&color=33C8FF" alt=""> <img src="https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6?style=for-the-badge&logo=windows&logoColor=white" alt=""> <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt=""> <img src="https://img.shields.io/badge/PyQt6-41CD52?style=for-the-badge&logo=qt&logoColor=white" alt=""></a>

<sub><a href="../../README.md">🇬🇧 English</a> · <a href="../../docs/i18n/README.tr.md">🇹🇷 Türkçe</a> · <a href="../../docs/i18n/README.de.md">🇩🇪 Deutsch</a> · <a href="../../docs/i18n/README.fr.md">🇫🇷 Français</a> · <a href="../../docs/i18n/README.es.md">🇪🇸 Español</a> · <b>🇮🇹 Italiano</b> · <a href="../../docs/i18n/README.pt-BR.md">🇧🇷 Português</a> · <a href="../../docs/i18n/README.ru.md">🇷🇺 Русский</a> · <a href="../../docs/i18n/README.ja.md">🇯🇵 日本語</a> · <a href="../../docs/i18n/README.zh-CN.md">🇨🇳 简体中文</a> · <a href="../../docs/i18n/README.ko.md">🇰🇷 한국어</a> · <a href="../../docs/i18n/README.ar.md">🇸🇦 العربية</a> · <a href="../../docs/i18n/README.hi.md">🇮🇳 हिन्दी</a></sub>

<br><br><img src="../../docs/media/hero.gif" alt="demo" width="760">

</div>


Salta brani, leggi i testi sincronizzati e riconosci qualsiasi canzone in riproduzione sul PC senza uscire dal gioco o dal lavoro. Spotify TaskBar Pro è un widget nativo Python + Qt che resta sopra a tutto, prende il colore dell'album che ascolti e si riduce con una scorciatoia.


## ✨ Funzionalità

| | |
|---|---|
| **🎨 Interfaccia col colore dell'album** | Barra, linea di avanzamento, bagliore del bordo e pannello testi sfumano nel colore dominante della copertina. |
| **💿 Copertina vinile rotante** | La copertina gira come un disco durante la riproduzione, si ferma in pausa e sfuma al cambio brano. |
| **🎤 Testi sincronizzati** | Pannello stile Spotify: righe passate / attuale / prossime, scorrimento fluido, scaricati solo a pannello aperto. |
| **🔍 Shazam integrato** | Riconosce tutto ciò che suonano gli altoparlanti (YouTube, giochi, Discord…). Rilevamento silenzio, secondo tentativo, risultato copiato. |
| **⚡ Modalità automatica** | Si apre con Spotify e si chiude quando Spotify si chiude — 0 RAM a Spotify spento. |
| **🎛️ Modalità compatta e solo** | Alt + N riduce la barra a una mini pillola con controlli o a una copertina rotante con anello di avanzamento. |
| **⏱️ Barra di avanzamento fluida** | Avanzamento a 60 FPS, anteprima del tempo al passaggio, clic per saltare. |
| **🖱️ Trascinamento fisico** | Lancia la barra sullo schermo: scivola con inerzia e rimbalza dolcemente sui bordi. |
| **✨ Micro-animazioni curate** | Hover morbido, rimbalzo al clic, morph play/pausa, freccia che ruota, onde Shazam, dissolvenze. |
| **🎮 Sempre in primo piano** | Resta visibile sopra i giochi a schermo intero; modalità trasparente (fantasma) che appare al passaggio. |

## 📸 Screenshot

<div align="center">

<img src="../../docs/media/full.png" alt="Barra completa" width="760"><br><sub>Barra completa</sub><br><br>
<img src="../../docs/media/compact.png" alt="Modalità compatta" width="378"> <img src="../../docs/media/solo.png" alt="Modalità solo" width="378"><br><sub>Modalità compatta · Modalità solo</sub><br><br>
<img src="../../docs/media/shazam.gif" alt="Shazam in azione" width="760"><br><sub>Shazam in azione</sub><br><br>
<img src="../../docs/media/lyrics.png" alt="Testi sincronizzati" width="460"><br><sub>Testi sincronizzati</sub>

</div>


## 🚀 Installazione

1. Scarica **SpotifyTaskBarPro-v2.0.0.zip** dall'[ultima release](https://github.com/jeaxwdd/SpotifyTaskBarPro/releases/latest) ed estrailo.
2. Fai doppio clic su **Setup.bat**.
3. Il setup trova Python (o installa Python 3.11 automaticamente), installa le librerie e crea un collegamento sul desktop.
4. La barra compare in basso a destra. Premi **Alt + N** per ridurla / espanderla.

## ⌨️ Comandi

| Comando | Azione |
|---|---|
| **Alt + N** · 🖱️🖱️ | Riduci / espandi |
| 🖱️ ↗ | Trascina e lancia la barra |
| ━━●━━ | Linea in basso: anteprima e salto |
| ⏮ ⏯ ⏭ | Precedente · Play/Pausa · Successivo |
| − / + | Volume −5% / +5% (anche con la rotellina) |
| ••• | Apri il pannello testi |
| S (Shazam) | Riconosci la canzone sul PC (Shazam) |
| ◐ | Modalità trasparente |
| ⏻ | Modalità automatica: apri e chiudi con Spotify |
| – | Passa alla modalità compatta |
| ✕ | Esci |
| ❮ / ❯ | Modalità compatta: nascondi / mostra i pulsanti |

## ⚡ Modalità automatica

Clicca **⏻** (o *Auto: Open & Close with Spotify* nel menu dell'area di notifica). Un minuscolo watcher (solo ctypes, niente Qt) parte con Windows. Quando Spotify si avvia la barra si apre; quando Spotify si chiude la barra si chiude del tutto. La chiusura manuale con Spotify aperto viene rispettata. Disattivando l'opzione si rimuove l'avvio automatico e il watcher si chiude da solo.

## 🪶 Prestazioni

- Python + Qt nativo — niente Chromium / Electron.
- Circa 30 MB di memoria privata misurati; Gestione attività mostra pochi MB grazie al trimming del working set.
- Shazam gira in un processo separato e breve: le librerie audio/IA non restano mai in memoria.
- Il timer delle animazioni gira solo in riproduzione; i testi si scaricano solo a pannello aperto.

## 📋 Requisiti

- Windows 10 / 11
- App desktop di Spotify
- Python 3.10+ (installato da Setup.bat se manca)

## ❓ FAQ

<details><summary><b>La barra mostra «Waiting for Spotify…»</b></summary>

Apri l'app Spotify e avvia un brano. La barra legge Spotify tramite i controlli multimediali di Windows.
</details>

<details><summary><b>Shazam dice «No Audio Playing»</b></summary>

Shazam ascolta l'uscita degli altoparlanti. Assicurati che ci sia audio e che non sia disattivato.
</details>

<details><summary><b>Come la chiudo del tutto?</b></summary>

Clicca ✕, usa Quit nel menu o avvia app/Durdur.bat.
</details>


---
<div align="center"><sub>Non affiliato né approvato da Spotify AB o Shazam/Apple. Tutti i marchi appartengono ai rispettivi proprietari.</sub></div>
