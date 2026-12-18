<div align="center">

<img src="../../docs/media/banner.svg" alt="Spotify TaskBar Pro" width="100%">

<img src="https://readme-typing-svg.demolab.com?font=Segoe+UI&weight=700&size=22&duration=2600&pause=700&color=1DB954&center=true&vCenter=true&width=520&lines=Live%20synced%20lyrics%3BBuilt-in%20Shazam%3BAlbum-color%20UI%3BSpinning%20vinyl%20cover%3BOpens%20%26%20closes%20with%20Spotify" alt="">

### Windows 用の小さなフローティング Spotify ミニプレーヤー — リアルタイム歌詞、Shazam、アルバムカラー UI、なめらかなアニメーション。

<a href="https://github.com/jeaxwdd/SpotifyTaskBarPro/releases/latest"><img src="https://img.shields.io/github/v/release/jeaxwdd/SpotifyTaskBarPro?style=for-the-badge&color=1DB954&label=release" alt=""> <img src="https://img.shields.io/github/downloads/jeaxwdd/SpotifyTaskBarPro/total?style=for-the-badge&color=33C8FF" alt=""> <img src="https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6?style=for-the-badge&logo=windows&logoColor=white" alt=""> <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt=""> <img src="https://img.shields.io/badge/PyQt6-41CD52?style=for-the-badge&logo=qt&logoColor=white" alt=""></a>

<sub><a href="../../README.md">🇬🇧 English</a> · <a href="../../docs/i18n/README.tr.md">🇹🇷 Türkçe</a> · <a href="../../docs/i18n/README.de.md">🇩🇪 Deutsch</a> · <a href="../../docs/i18n/README.fr.md">🇫🇷 Français</a> · <a href="../../docs/i18n/README.es.md">🇪🇸 Español</a> · <a href="../../docs/i18n/README.it.md">🇮🇹 Italiano</a> · <a href="../../docs/i18n/README.pt-BR.md">🇧🇷 Português</a> · <a href="../../docs/i18n/README.ru.md">🇷🇺 Русский</a> · <b>🇯🇵 日本語</b> · <a href="../../docs/i18n/README.zh-CN.md">🇨🇳 简体中文</a> · <a href="../../docs/i18n/README.ko.md">🇰🇷 한국어</a> · <a href="../../docs/i18n/README.ar.md">🇸🇦 العربية</a> · <a href="../../docs/i18n/README.hi.md">🇮🇳 हिन्दी</a></sub>

<br><br><img src="../../docs/media/hero.gif" alt="demo" width="760">

</div>


ゲームや作業から Alt+Tab で抜けることなく、曲のスキップ、同期歌詞の表示、PC で流れている曲の識別ができます。Spotify TaskBar Pro はすべてのウィンドウの上に浮かび、再生中のアルバムの色に染まり、ホットキー一つで小さくなるネイティブ Python + Qt ウィジェットです。


## ✨ 機能

| | |
|---|---|
| **🎨 アルバムカラー UI** | バー、プログレスライン、枠の光、歌詞パネルがジャケットの主色へなめらかに変化します。 |
| **💿 回転するレコードジャケット** | 再生中はレコードのように回転し、一時停止で止まり、曲が変わるとクロスフェードします。 |
| **🎤 リアルタイム同期歌詞** | Spotify 風の歌詞パネル：過去 / 現在 / 次の行、なめらかな自動スクロール。パネルを開いている時だけ取得します。 |
| **🔍 Shazam 内蔵** | スピーカーから流れる音（YouTube、ゲーム、Discord など）を識別。無音検出、自動再試行、結果はクリップボードへ。 |
| **⚡ オートモード** | Spotify と一緒に起動し、Spotify を閉じると終了 — Spotify がオフの間はメモリ 0。 |
| **🎛️ コンパクト & ソロモード** | Alt + N でメディアボタン付きのミニピル、または進捗リング付きの回転ジャケットだけに縮小。 |
| **⏱️ なめらかなシークバー** | 60 FPS の進捗表示、ホバーで時間プレビュー、クリックでシーク。 |
| **🖱️ 物理ドラッグ** | バーを投げると慣性で滑り、画面端でやわらかく跳ね返ります。 |
| **✨ 丁寧なマイクロアニメーション** | なめらかなホバー、押下バウンス、再生/一時停止モーフ、矢印の反転、Shazam の波紋、フェードイン/アウト。 |
| **🎮 常に最前面** | フルスクリーンのゲーム上でも表示。ホバーで現れる透明（ゴースト）モード。 |

## 📸 スクリーンショット

<div align="center">

<img src="../../docs/media/full.png" alt="フルバー" width="760"><br><sub>フルバー</sub><br><br>
<img src="../../docs/media/compact.png" alt="コンパクトモード" width="378"> <img src="../../docs/media/solo.png" alt="ソロモード" width="378"><br><sub>コンパクトモード · ソロモード</sub><br><br>
<img src="../../docs/media/shazam.gif" alt="Shazam 動作中" width="760"><br><sub>Shazam 動作中</sub><br><br>
<img src="../../docs/media/lyrics.png" alt="同期歌詞" width="460"><br><sub>同期歌詞</sub>

</div>


## 🚀 インストール

1. [最新リリース](https://github.com/jeaxwdd/SpotifyTaskBarPro/releases/latest) から **SpotifyTaskBarPro-v2.0.0.zip** をダウンロードして展開します。
2. **Setup.bat** をダブルクリックします。
3. Python を自動検出（無ければ Python 3.11 を自動インストール）し、ライブラリを入れてデスクトップにショートカットを作成します。
4. 右下にバーが表示されます。**Alt + N** でいつでも縮小 / 展開できます。

## ⌨️ 操作

| 操作 | 動作 |
|---|---|
| **Alt + N** · 🖱️🖱️ | コンパクト化 / 展開 |
| 🖱️ ↗ | バーをドラッグして投げる |
| ━━●━━ | 下部ライン：プレビュー & シーク |
| ⏮ ⏯ ⏭ | 前へ · 再生/一時停止 · 次へ |
| − / + | 音量 −5% / +5%（マウスホイールも可） |
| ••• | 歌詞パネルを開く |
| S (Shazam) | PC で流れている曲を識別（Shazam） |
| ◐ | 透明（ゴースト）モード切替 |
| ⏻ | オートモード：Spotify と連動して開閉 |
| – | コンパクトモードへ |
| ✕ | 終了 |
| ❮ / ❯ | コンパクトモード：ボタンの表示 / 非表示 |

## ⚡ オートモード

**⏻** ボタン（またはトレイメニューの *Auto: Open & Close with Spotify*）をクリックします。ごく小さな監視プロセス（ctypes のみ、Qt なし）が Windows 起動時に登録されます。Spotify が起動するとバーが開き、Spotify を終了するとバーも完全に閉じます。Spotify 起動中に手動で閉じた場合はそのまま閉じたままです。オフにするとスタートアップ登録が削除され、監視プロセスも自動で終了します。

## 🪶 パフォーマンス

- ネイティブ Python + Qt — Chromium / Electron 不使用。
- 実測プライベートメモリ約 30 MB。ワーキングセットの定期トリムにより、タスクマネージャーでは数 MB と表示されます。
- Shazam は別の短命プロセスで動くため、音声 / AI ライブラリがメモリに残りません。
- アニメーションタイマーは再生中のみ動作し、歌詞はパネルを開いた時だけ取得します。

## 📋 動作環境

- Windows 10 / 11
- Spotify デスクトップアプリ
- Python 3.10+（無い場合は Setup.bat が自動インストール）

## ❓ FAQ

<details><summary><b>「Waiting for Spotify…」と表示される</b></summary>

Spotify デスクトップアプリを開いて曲を再生してください。バーは Windows のメディアコントロール経由で Spotify を読み取ります。
</details>

<details><summary><b>Shazam が「No Audio Playing」と表示する</b></summary>

Shazam はスピーカー出力を聴き取ります。実際に音が出ていてミュートでないか確認してください。
</details>

<details><summary><b>完全に終了するには？</b></summary>

バーの ✕、トレイメニューの Quit、または app/Durdur.bat を実行します。
</details>


---
<div align="center"><sub>Spotify AB および Shazam/Apple とは無関係であり、承認も受けていません。すべての商標はそれぞれの所有者に帰属します。</sub></div>
