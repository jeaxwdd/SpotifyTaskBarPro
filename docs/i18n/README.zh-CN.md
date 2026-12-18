<div align="center">

<img src="../../docs/media/banner.svg" alt="Spotify TaskBar Pro" width="100%">

<img src="https://readme-typing-svg.demolab.com?font=Segoe+UI&weight=700&size=22&duration=2600&pause=700&color=1DB954&center=true&vCenter=true&width=520&lines=Live%20synced%20lyrics%3BBuilt-in%20Shazam%3BAlbum-color%20UI%3BSpinning%20vinyl%20cover%3BOpens%20%26%20closes%20with%20Spotify" alt="">

### 一款适用于 Windows 的小巧悬浮 Spotify 迷你播放器 — 实时歌词、Shazam 识曲、专辑配色界面和丝滑动画。

<a href="https://github.com/jeaxwdd/SpotifyTaskBarPro/releases/latest"><img src="https://img.shields.io/github/v/release/jeaxwdd/SpotifyTaskBarPro?style=for-the-badge&color=1DB954&label=release" alt=""> <img src="https://img.shields.io/github/downloads/jeaxwdd/SpotifyTaskBarPro/total?style=for-the-badge&color=33C8FF" alt=""> <img src="https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6?style=for-the-badge&logo=windows&logoColor=white" alt=""> <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt=""> <img src="https://img.shields.io/badge/PyQt6-41CD52?style=for-the-badge&logo=qt&logoColor=white" alt=""></a>

<sub><a href="../../README.md">🇬🇧 English</a> · <a href="../../docs/i18n/README.tr.md">🇹🇷 Türkçe</a> · <a href="../../docs/i18n/README.de.md">🇩🇪 Deutsch</a> · <a href="../../docs/i18n/README.fr.md">🇫🇷 Français</a> · <a href="../../docs/i18n/README.es.md">🇪🇸 Español</a> · <a href="../../docs/i18n/README.it.md">🇮🇹 Italiano</a> · <a href="../../docs/i18n/README.pt-BR.md">🇧🇷 Português</a> · <a href="../../docs/i18n/README.ru.md">🇷🇺 Русский</a> · <a href="../../docs/i18n/README.ja.md">🇯🇵 日本語</a> · <b>🇨🇳 简体中文</b> · <a href="../../docs/i18n/README.ko.md">🇰🇷 한국어</a> · <a href="../../docs/i18n/README.ar.md">🇸🇦 العربية</a> · <a href="../../docs/i18n/README.hi.md">🇮🇳 हिन्दी</a></sub>

<br><br><img src="../../docs/media/hero.gif" alt="demo" width="760">

</div>


无需 Alt+Tab 离开游戏或工作，就能切歌、查看同步歌词、识别电脑上正在播放的任何歌曲。Spotify TaskBar Pro 是一个原生 Python + Qt 小组件，始终悬浮在最上层，跟随当前专辑变换颜色，一个快捷键即可收起。


## ✨ 功能

| | |
|---|---|
| **🎨 专辑配色界面** | 播放条、进度线、边框光晕和歌词面板会平滑过渡为当前封面的主色调。 |
| **💿 旋转黑胶封面** | 播放时封面像唱片一样旋转，暂停时停止，切歌时淡入淡出。 |
| **🎤 实时同步歌词** | Spotify 风格歌词面板：已唱 / 当前 / 即将的歌词行，平滑滚动，仅在面板打开时才下载。 |
| **🔍 内置 Shazam** | 识别扬声器播放的任何声音（YouTube、游戏、Discord…）。静音检测、自动二次尝试、结果自动复制到剪贴板。 |
| **⚡ 自动模式** | 可选：随 Spotify 一起打开，Spotify 关闭时自动关闭 — Spotify 未运行时零内存占用。 |
| **🎛️ 紧凑与单封面模式** | Alt + N 将播放条缩成带控制按钮的迷你胶囊，或只剩一个带环形进度的旋转封面。 |
| **⏱️ 流畅进度条** | 60 FPS 进度显示，悬停预览时间，点击即可跳转。 |
| **🖱️ 物理拖拽** | 把播放条甩出去，它会带着惯性滑行并在屏幕边缘轻轻回弹。 |
| **✨ 精致微动画** | 柔和悬停、按下回弹、播放/暂停变形、箭头翻转、Shazam 波纹、淡入淡出。 |
| **🎮 始终置顶** | 在全屏游戏上方依然可见；支持悬停显现的透明（幽灵）模式。 |

## 📸 截图

<div align="center">

<img src="../../docs/media/full.png" alt="完整播放条" width="760"><br><sub>完整播放条</sub><br><br>
<img src="../../docs/media/compact.png" alt="紧凑模式" width="378"> <img src="../../docs/media/solo.png" alt="单封面模式" width="378"><br><sub>紧凑模式 · 单封面模式</sub><br><br>
<img src="../../docs/media/shazam.gif" alt="Shazam 识曲中" width="760"><br><sub>Shazam 识曲中</sub><br><br>
<img src="../../docs/media/lyrics.png" alt="实时同步歌词" width="460"><br><sub>实时同步歌词</sub>

</div>


## 🚀 安装

1. 从[最新发布](https://github.com/jeaxwdd/SpotifyTaskBarPro/releases/latest)下载 **SpotifyTaskBarPro-v2.0.0.zip** 并解压。
2. 双击 **Setup.bat**。
3. 安装程序会自动查找 Python（若没有则自动安装 Python 3.11），安装依赖库并创建桌面快捷方式。
4. 播放条会出现在右下角。随时按 **Alt + N** 收起 / 展开。

## ⌨️ 操作

| 控件 | 功能 |
|---|---|
| **Alt + N** · 🖱️🖱️ | 收起 / 展开 |
| 🖱️ ↗ | 拖动并甩出播放条 |
| ━━●━━ | 底部线条：预览与跳转 |
| ⏮ ⏯ ⏭ | 上一首 · 播放/暂停 · 下一首 |
| − / + | 音量 −5% / +5%（也可用鼠标滚轮） |
| ••• | 打开歌词面板 |
| S (Shazam) | 识别电脑正在播放的歌曲（Shazam） |
| ◐ | 切换透明（幽灵）模式 |
| ⏻ | 自动模式：随 Spotify 开关 |
| – | 切换到紧凑模式 |
| ✕ | 退出 |
| ❮ / ❯ | 紧凑模式：隐藏 / 显示控制按钮 |

## ⚡ 自动模式

点击 **⏻** 按钮（或托盘菜单中的 *Auto: Open & Close with Spotify*）。一个极小的监视程序（仅 ctypes，不加载 Qt）会随 Windows 启动。Spotify 启动时播放条自动打开；Spotify 退出时播放条完全关闭。Spotify 运行时手动关闭播放条也会被尊重。关闭该选项会移除开机启动项，监视程序会自行退出。

## 🪶 性能

- 原生 Python + Qt — 无 Chromium / Electron。
- 实测私有内存约 30 MB；得益于定期修剪工作集，任务管理器中仅显示几 MB。
- Shazam 在独立的短生命周期进程中运行，音频 / AI 库不会常驻内存。
- 动画计时器仅在播放时运行；歌词只在面板打开时下载。

## 📋 系统要求

- Windows 10 / 11
- Spotify 桌面应用
- Python 3.10+（缺失时 Setup.bat 会自动安装）

## ❓ 常见问题

<details><summary><b>播放条显示 “Waiting for Spotify…”</b></summary>

打开 Spotify 桌面应用并播放一首歌。播放条通过 Windows 媒体控制读取 Spotify。
</details>

<details><summary><b>Shazam 显示 “No Audio Playing”</b></summary>

Shazam 监听扬声器输出。请确认确实有声音在播放且未静音。
</details>

<details><summary><b>如何彻底关闭？</b></summary>

点击播放条上的 ✕、托盘菜单中的 Quit，或运行 app/Durdur.bat。
</details>


---
<div align="center"><sub>本项目与 Spotify AB 或 Shazam/Apple 无关，也未获得其认可。所有商标归其各自所有者所有。</sub></div>
