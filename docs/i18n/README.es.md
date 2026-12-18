<div align="center">

<img src="../../docs/media/banner.svg" alt="Spotify TaskBar Pro" width="100%">

<img src="https://readme-typing-svg.demolab.com?font=Segoe+UI&weight=700&size=22&duration=2600&pause=700&color=1DB954&center=true&vCenter=true&width=520&lines=Live%20synced%20lyrics%3BBuilt-in%20Shazam%3BAlbum-color%20UI%3BSpinning%20vinyl%20cover%3BOpens%20%26%20closes%20with%20Spotify" alt="">

### Un pequeño mini reproductor flotante de Spotify para Windows — letras en vivo, Shazam, interfaz con el color del álbum y animaciones suaves.

<a href="https://github.com/jeaxwdd/SpotifyTaskBarPro/releases/latest"><img src="https://img.shields.io/github/v/release/jeaxwdd/SpotifyTaskBarPro?style=for-the-badge&color=1DB954&label=release" alt=""> <img src="https://img.shields.io/github/downloads/jeaxwdd/SpotifyTaskBarPro/total?style=for-the-badge&color=33C8FF" alt=""> <img src="https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6?style=for-the-badge&logo=windows&logoColor=white" alt=""> <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt=""> <img src="https://img.shields.io/badge/PyQt6-41CD52?style=for-the-badge&logo=qt&logoColor=white" alt=""></a>

<sub><a href="../../README.md">🇬🇧 English</a> · <a href="../../docs/i18n/README.tr.md">🇹🇷 Türkçe</a> · <a href="../../docs/i18n/README.de.md">🇩🇪 Deutsch</a> · <a href="../../docs/i18n/README.fr.md">🇫🇷 Français</a> · <b>🇪🇸 Español</b> · <a href="../../docs/i18n/README.it.md">🇮🇹 Italiano</a> · <a href="../../docs/i18n/README.pt-BR.md">🇧🇷 Português</a> · <a href="../../docs/i18n/README.ru.md">🇷🇺 Русский</a> · <a href="../../docs/i18n/README.ja.md">🇯🇵 日本語</a> · <a href="../../docs/i18n/README.zh-CN.md">🇨🇳 简体中文</a> · <a href="../../docs/i18n/README.ko.md">🇰🇷 한국어</a> · <a href="../../docs/i18n/README.ar.md">🇸🇦 العربية</a> · <a href="../../docs/i18n/README.hi.md">🇮🇳 हिन्दी</a></sub>

<br><br><img src="../../docs/media/hero.gif" alt="demo" width="760">

</div>


Cambia de canción, lee letras sincronizadas e identifica cualquier canción que suene en tu PC sin salir de tu juego o trabajo. Spotify TaskBar Pro es un widget nativo de Python + Qt que flota sobre todo, toma el color del álbum que escuchas y se reduce con un atajo.


## ✨ Características

| | |
|---|---|
| **🎨 Interfaz con color del álbum** | La barra, la línea de progreso, el brillo del borde y el panel de letras se funden suavemente con el color dominante de la portada. |
| **💿 Portada de vinilo giratoria** | La portada gira como un disco mientras suena, se detiene en pausa y hace fundido al cambiar de canción. |
| **🎤 Letras sincronizadas** | Panel estilo Spotify: líneas pasadas / actual / próximas, desplazamiento suave, se descargan solo con el panel abierto. |
| **🔍 Shazam integrado** | Identifica todo lo que suena en tus altavoces (YouTube, juegos, Discord…). Detección de silencio, segundo intento automático, resultado copiado. |
| **⚡ Modo automático** | Se abre junto con Spotify y se cierra cuando Spotify se cierra — 0 RAM con Spotify apagado. |
| **🎛️ Modos compacto y solo** | Alt + N reduce la barra a una mini píldora con controles, o a una portada giratoria con anillo de progreso. |
| **⏱️ Barra de progreso fluida** | Progreso a 60 FPS, vista previa del tiempo al pasar el ratón, clic para saltar. |
| **🖱️ Arrastre con física** | Lanza la barra por la pantalla: se desliza con inercia y rebota suavemente en los bordes. |
| **✨ Microanimaciones cuidadas** | Hover suave, rebote al pulsar, transformación play/pausa, flecha que gira, ondas de Shazam, fundidos. |
| **🎮 Siempre visible** | Se mantiene sobre juegos a pantalla completa; modo transparente (fantasma) que aparece al pasar el ratón. |

## 📸 Capturas

<div align="center">

<img src="../../docs/media/full.png" alt="Barra completa" width="760"><br><sub>Barra completa</sub><br><br>
<img src="../../docs/media/compact.png" alt="Modo compacto" width="378"> <img src="../../docs/media/solo.png" alt="Modo solo" width="378"><br><sub>Modo compacto · Modo solo</sub><br><br>
<img src="../../docs/media/shazam.gif" alt="Shazam en acción" width="760"><br><sub>Shazam en acción</sub><br><br>
<img src="../../docs/media/lyrics.png" alt="Letras sincronizadas" width="460"><br><sub>Letras sincronizadas</sub>

</div>


## 🚀 Instalación

1. Descarga **SpotifyTaskBarPro-v2.0.0.zip** desde la [última versión](https://github.com/jeaxwdd/SpotifyTaskBarPro/releases/latest) y descomprímelo.
2. Haz doble clic en **Setup.bat**.
3. El instalador encuentra Python (o instala Python 3.11 automáticamente), instala las librerías y crea un acceso directo.
4. La barra aparece abajo a la derecha. Pulsa **Alt + N** para reducirla / ampliarla.

## ⌨️ Controles

| Control | Acción |
|---|---|
| **Alt + N** · 🖱️🖱️ | Reducir / ampliar |
| 🖱️ ↗ | Arrastrar y lanzar la barra |
| ━━●━━ | Línea inferior: vista previa y salto |
| ⏮ ⏯ ⏭ | Anterior · Reproducir/Pausa · Siguiente |
| − / + | Volumen −5% / +5% (también con la rueda) |
| ••• | Abrir panel de letras |
| S (Shazam) | Identificar la canción del PC (Shazam) |
| ◐ | Modo transparente |
| ⏻ | Modo automático: abrir y cerrar con Spotify |
| – | Pasar a modo compacto |
| ✕ | Salir |
| ❮ / ❯ | Modo compacto: ocultar / mostrar botones |

## ⚡ Modo automático

Pulsa **⏻** (o *Auto: Open & Close with Spotify* en el menú de la bandeja). Un vigilante diminuto (solo ctypes, sin Qt) se inicia con Windows. Cuando Spotify arranca, se abre la barra; cuando Spotify se cierra, la barra se cierra por completo. Si cierras la barra manualmente con Spotify abierto, se respeta. Al desactivarlo se elimina el inicio automático y el vigilante termina solo.

## 🪶 Rendimiento

- Python + Qt nativo — sin Chromium / Electron.
- Unos 30 MB de memoria privada medidos; el Administrador de tareas muestra solo unos pocos MB gracias al recorte del working set.
- Shazam se ejecuta en un proceso aparte y breve: las librerías de audio/IA nunca quedan en memoria.
- El temporizador de animación solo funciona al reproducir; las letras se descargan solo con el panel abierto.

## 📋 Requisitos

- Windows 10 / 11
- App de escritorio de Spotify
- Python 3.10+ (Setup.bat lo instala si falta)

## ❓ Preguntas frecuentes

<details><summary><b>La barra dice «Waiting for Spotify…»</b></summary>

Abre la app de Spotify y reproduce una canción. La barra lee Spotify mediante los controles multimedia de Windows.
</details>

<details><summary><b>Shazam dice «No Audio Playing»</b></summary>

Shazam escucha la salida de los altavoces. Asegúrate de que realmente suena algo y no está silenciado.
</details>

<details><summary><b>¿Cómo lo cierro por completo?</b></summary>

Pulsa ✕ en la barra, usa Quit en la bandeja o ejecuta app/Durdur.bat.
</details>


---
<div align="center"><sub>Sin afiliación ni respaldo de Spotify AB ni Shazam/Apple. Todas las marcas pertenecen a sus dueños.</sub></div>
