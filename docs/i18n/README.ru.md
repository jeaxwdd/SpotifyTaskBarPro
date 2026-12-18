<div align="center">

<img src="../../docs/media/banner.svg" alt="Spotify TaskBar Pro" width="100%">

<img src="https://readme-typing-svg.demolab.com?font=Segoe+UI&weight=700&size=22&duration=2600&pause=700&color=1DB954&center=true&vCenter=true&width=520&lines=Live%20synced%20lyrics%3BBuilt-in%20Shazam%3BAlbum-color%20UI%3BSpinning%20vinyl%20cover%3BOpens%20%26%20closes%20with%20Spotify" alt="">

### Маленький плавающий мини-плеер Spotify для Windows — живые тексты песен, Shazam, интерфейс в цвете альбома и плавные анимации.

<a href="https://github.com/jeaxwdd/SpotifyTaskBarPro/releases/latest"><img src="https://img.shields.io/github/v/release/jeaxwdd/SpotifyTaskBarPro?style=for-the-badge&color=1DB954&label=release" alt=""> <img src="https://img.shields.io/github/downloads/jeaxwdd/SpotifyTaskBarPro/total?style=for-the-badge&color=33C8FF" alt=""> <img src="https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6?style=for-the-badge&logo=windows&logoColor=white" alt=""> <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt=""> <img src="https://img.shields.io/badge/PyQt6-41CD52?style=for-the-badge&logo=qt&logoColor=white" alt=""></a>

<sub><a href="../../README.md">🇬🇧 English</a> · <a href="../../docs/i18n/README.tr.md">🇹🇷 Türkçe</a> · <a href="../../docs/i18n/README.de.md">🇩🇪 Deutsch</a> · <a href="../../docs/i18n/README.fr.md">🇫🇷 Français</a> · <a href="../../docs/i18n/README.es.md">🇪🇸 Español</a> · <a href="../../docs/i18n/README.it.md">🇮🇹 Italiano</a> · <a href="../../docs/i18n/README.pt-BR.md">🇧🇷 Português</a> · <b>🇷🇺 Русский</b> · <a href="../../docs/i18n/README.ja.md">🇯🇵 日本語</a> · <a href="../../docs/i18n/README.zh-CN.md">🇨🇳 简体中文</a> · <a href="../../docs/i18n/README.ko.md">🇰🇷 한국어</a> · <a href="../../docs/i18n/README.ar.md">🇸🇦 العربية</a> · <a href="../../docs/i18n/README.hi.md">🇮🇳 हिन्दी</a></sub>

<br><br><img src="../../docs/media/hero.gif" alt="demo" width="760">

</div>


Переключайте треки, читайте синхронизированные тексты и узнавайте любую песню, играющую на ПК, не выходя из игры или работы. Spotify TaskBar Pro — нативный виджет на Python + Qt, который висит поверх всех окон, принимает цвет текущего альбома и сворачивается одной горячей клавишей.


## ✨ Возможности

| | |
|---|---|
| **🎨 Интерфейс в цвете альбома** | Панель, полоса прогресса, свечение рамки и окно текста плавно перетекают в основной цвет обложки. |
| **💿 Вращающаяся обложка-пластинка** | Обложка крутится как пластинка во время воспроизведения, замирает на паузе и плавно сменяется. |
| **🎤 Синхронные тексты** | Панель в стиле Spotify: прошедшие / текущая / следующие строки, плавная прокрутка, загрузка только при открытой панели. |
| **🔍 Встроенный Shazam** | Распознаёт всё, что играет из динамиков (YouTube, игры, Discord…). Определение тишины, вторая попытка, результат в буфере обмена. |
| **⚡ Авторежим** | Открывается вместе со Spotify и закрывается вместе с ним — 0 ОЗУ, пока Spotify выключен. |
| **🎛️ Компактный и соло режимы** | Alt + N сворачивает панель в мини-капсулу с кнопками или в одну вращающуюся обложку с кольцом прогресса. |
| **⏱️ Плавная полоса прогресса** | Прогресс 60 FPS, подсказка времени при наведении, перемотка кликом. |
| **🖱️ Перетаскивание с физикой** | Бросьте панель по экрану — она скользит по инерции и мягко отскакивает от краёв. |
| **✨ Аккуратные микроанимации** | Плавное наведение, отклик на нажатие, морфинг play/pause, переворот стрелки, волны Shazam, появление/исчезание. |
| **🎮 Всегда сверху** | Остаётся видимой поверх полноэкранных игр; прозрачный режим (призрак) с проявлением при наведении. |

## 📸 Скриншоты

<div align="center">

<img src="../../docs/media/full.png" alt="Полная панель" width="760"><br><sub>Полная панель</sub><br><br>
<img src="../../docs/media/compact.png" alt="Компактный режим" width="378"> <img src="../../docs/media/solo.png" alt="Соло режим" width="378"><br><sub>Компактный режим · Соло режим</sub><br><br>
<img src="../../docs/media/shazam.gif" alt="Shazam в действии" width="760"><br><sub>Shazam в действии</sub><br><br>
<img src="../../docs/media/lyrics.png" alt="Синхронные тексты" width="460"><br><sub>Синхронные тексты</sub>

</div>


## 🚀 Установка

1. Скачайте **SpotifyTaskBarPro-v2.0.0.zip** из [последнего релиза](https://github.com/jeaxwdd/SpotifyTaskBarPro/releases/latest) и распакуйте.
2. Дважды щёлкните **Setup.bat**.
3. Установщик найдёт Python (или сам установит Python 3.11), поставит библиотеки и создаст ярлык на рабочем столе.
4. Панель появится в правом нижнем углу. **Alt + N** — свернуть / развернуть.

## ⌨️ Управление

| Элемент | Действие |
|---|---|
| **Alt + N** · 🖱️🖱️ | Свернуть / развернуть |
| 🖱️ ↗ | Перетащить и бросить панель |
| ━━●━━ | Нижняя линия: предпросмотр и перемотка |
| ⏮ ⏯ ⏭ | Назад · Пуск/Пауза · Вперёд |
| − / + | Громкость −5% / +5% (колесо мыши тоже) |
| ••• | Открыть панель текста |
| S (Shazam) | Распознать песню на ПК (Shazam) |
| ◐ | Прозрачный режим |
| ⏻ | Авторежим: открывать и закрывать со Spotify |
| – | Перейти в компактный режим |
| ✕ | Выход |
| ❮ / ❯ | Компактный режим: скрыть / показать кнопки |

## ⚡ Авторежим

Нажмите **⏻** (или *Auto: Open & Close with Spotify* в меню трея). Крошечный наблюдатель (только ctypes, без Qt) запускается вместе с Windows. Когда стартует Spotify — открывается панель; когда Spotify закрывается — панель полностью закрывается. Ручное закрытие при работающем Spotify учитывается. При отключении автозапуск удаляется, а наблюдатель завершается сам.

## 🪶 Производительность

- Нативный Python + Qt — без Chromium / Electron.
- Измерено ~30 МБ приватной памяти; Диспетчер задач показывает лишь несколько МБ благодаря очистке рабочего набора.
- Shazam работает в отдельном короткоживущем процессе — аудио/ИИ библиотеки не остаются в памяти.
- Таймер анимации работает только при воспроизведении; тексты загружаются только при открытой панели.

## 📋 Требования

- Windows 10 / 11
- Десктопное приложение Spotify
- Python 3.10+ (Setup.bat установит при отсутствии)

## ❓ Вопросы и ответы

<details><summary><b>Панель пишет «Waiting for Spotify…»</b></summary>

Откройте приложение Spotify и включите трек. Панель читает Spotify через медиаконтролы Windows.
</details>

<details><summary><b>Shazam пишет «No Audio Playing»</b></summary>

Shazam слушает выход динамиков. Убедитесь, что звук действительно играет и не выключен.
</details>

<details><summary><b>Как закрыть полностью?</b></summary>

Нажмите ✕ на панели, Quit в меню трея или запустите app/Durdur.bat.
</details>


---
<div align="center"><sub>Не связано со Spotify AB или Shazam/Apple и не одобрено ими. Все товарные знаки принадлежат их владельцам.</sub></div>
