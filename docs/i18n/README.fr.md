<div align="center">

<img src="../../docs/media/banner.svg" alt="Spotify TaskBar Pro" width="100%">

<img src="https://readme-typing-svg.demolab.com?font=Segoe+UI&weight=700&size=22&duration=2600&pause=700&color=1DB954&center=true&vCenter=true&width=520&lines=Live%20synced%20lyrics%3BBuilt-in%20Shazam%3BAlbum-color%20UI%3BSpinning%20vinyl%20cover%3BOpens%20%26%20closes%20with%20Spotify" alt="">

### Un petit mini-lecteur Spotify flottant pour Windows — paroles en direct, Shazam, interface aux couleurs de l'album et animations fluides.

<a href="https://github.com/jeaxwdd/SpotifyTaskBarPro/releases/latest"><img src="https://img.shields.io/github/v/release/jeaxwdd/SpotifyTaskBarPro?style=for-the-badge&color=1DB954&label=release" alt=""> <img src="https://img.shields.io/github/downloads/jeaxwdd/SpotifyTaskBarPro/total?style=for-the-badge&color=33C8FF" alt=""> <img src="https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6?style=for-the-badge&logo=windows&logoColor=white" alt=""> <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt=""> <img src="https://img.shields.io/badge/PyQt6-41CD52?style=for-the-badge&logo=qt&logoColor=white" alt=""></a>

<sub><a href="../../README.md">🇬🇧 English</a> · <a href="../../docs/i18n/README.tr.md">🇹🇷 Türkçe</a> · <a href="../../docs/i18n/README.de.md">🇩🇪 Deutsch</a> · <b>🇫🇷 Français</b> · <a href="../../docs/i18n/README.es.md">🇪🇸 Español</a> · <a href="../../docs/i18n/README.it.md">🇮🇹 Italiano</a> · <a href="../../docs/i18n/README.pt-BR.md">🇧🇷 Português</a> · <a href="../../docs/i18n/README.ru.md">🇷🇺 Русский</a> · <a href="../../docs/i18n/README.ja.md">🇯🇵 日本語</a> · <a href="../../docs/i18n/README.zh-CN.md">🇨🇳 简体中文</a> · <a href="../../docs/i18n/README.ko.md">🇰🇷 한국어</a> · <a href="../../docs/i18n/README.ar.md">🇸🇦 العربية</a> · <a href="../../docs/i18n/README.hi.md">🇮🇳 हिन्दी</a></sub>

<br><br><img src="../../docs/media/hero.gif" alt="demo" width="760">

</div>


Passez des morceaux, lisez les paroles synchronisées et identifiez n'importe quelle chanson jouée sur votre PC sans jamais quitter votre jeu ou votre travail. Spotify TaskBar Pro est un widget natif Python + Qt qui flotte au-dessus de tout, prend la couleur de l'album écouté et se réduit d'un raccourci.


## ✨ Fonctionnalités

| | |
|---|---|
| **🎨 Interface aux couleurs de l'album** | La barre, la ligne de progression, le halo et le panneau des paroles prennent en douceur la couleur dominante de la pochette. |
| **💿 Pochette vinyle qui tourne** | La pochette tourne comme un disque pendant la lecture, s'arrête en pause et se fond au changement de morceau. |
| **🎤 Paroles synchronisées** | Panneau façon Spotify : lignes passées / actuelle / à venir, défilement fluide, téléchargées seulement quand le panneau est ouvert. |
| **🔍 Shazam intégré** | Identifie tout ce que jouent vos haut-parleurs (YouTube, jeux, Discord…). Détection du silence, second essai automatique, résultat copié. |
| **⚡ Mode auto** | S'ouvre avec Spotify et se ferme quand Spotify se ferme — 0 RAM quand Spotify est éteint. |
| **🎛️ Modes compact & solo** | Alt + N réduit la barre en mini-pilule avec commandes, ou en simple pochette tournante avec anneau de progression. |
| **⏱️ Barre de lecture fluide** | Progression à 60 FPS, aperçu du temps au survol, clic pour avancer. |
| **🖱️ Glisser avec physique** | Lancez la barre à travers l'écran : elle glisse avec inertie et rebondit doucement sur les bords. |
| **✨ Micro-animations soignées** | Survol adouci, rebond au clic, morph lecture/pause, flèche qui pivote, ondes Shazam, fondu d'ouverture/fermeture. |
| **🎮 Toujours au premier plan** | Reste visible au-dessus des jeux plein écran ; mode transparent (fantôme) révélé au survol. |

## 📸 Captures d'écran

<div align="center">

<img src="../../docs/media/full.png" alt="Barre complète" width="760"><br><sub>Barre complète</sub><br><br>
<img src="../../docs/media/compact.png" alt="Mode compact" width="378"> <img src="../../docs/media/solo.png" alt="Mode solo" width="378"><br><sub>Mode compact · Mode solo</sub><br><br>
<img src="../../docs/media/shazam.gif" alt="Shazam en action" width="760"><br><sub>Shazam en action</sub><br><br>
<img src="../../docs/media/lyrics.png" alt="Paroles synchronisées" width="460"><br><sub>Paroles synchronisées</sub>

</div>


## 🚀 Installation

1. Téléchargez **SpotifyTaskBarPro-v2.0.0.zip** depuis la [dernière version](https://github.com/jeaxwdd/SpotifyTaskBarPro/releases/latest) et extrayez-le.
2. Double-cliquez sur **Setup.bat**.
3. Le setup trouve Python (ou installe Python 3.11 automatiquement), installe les bibliothèques et crée un raccourci sur le bureau.
4. La barre apparaît en bas à droite. **Alt + N** pour la réduire / l'agrandir à tout moment.

## ⌨️ Commandes

| Commande | Action |
|---|---|
| **Alt + N** · 🖱️🖱️ | Réduire / agrandir |
| 🖱️ ↗ | Glisser & lancer la barre |
| ━━●━━ | Ligne du bas : aperçu & avance |
| ⏮ ⏯ ⏭ | Précédent · Lecture/Pause · Suivant |
| − / + | Volume −5 % / +5 % (molette aussi) |
| ••• | Ouvrir les paroles |
| S (Shazam) | Identifier la chanson jouée sur le PC (Shazam) |
| ◐ | Mode transparent |
| ⏻ | Mode auto : ouvrir & fermer avec Spotify |
| – | Passer en mode compact |
| ✕ | Quitter |
| ❮ / ❯ | Mode compact : masquer / afficher les boutons |

## ⚡ Mode auto

Cliquez sur **⏻** (ou *Auto: Open & Close with Spotify* dans le menu de la zone de notification). Un mini-observateur (ctypes uniquement, sans Qt) démarre avec Windows. Quand Spotify démarre, la barre s'ouvre ; quand Spotify se ferme, la barre se ferme complètement. Une fermeture manuelle pendant que Spotify tourne est respectée. Désactiver l'option supprime le démarrage automatique et l'observateur s'arrête seul.

## 🪶 Performances

- Python + Qt natif — pas de Chromium / Electron.
- Environ 30 Mo de mémoire privée mesurés ; le Gestionnaire des tâches n'affiche que quelques Mo grâce au nettoyage du working set.
- Shazam tourne dans un processus séparé et éphémère : les bibliothèques audio/IA ne restent jamais en mémoire.
- Le minuteur d'animation ne tourne que pendant la lecture ; les paroles ne sont chargées que panneau ouvert.

## 📋 Prérequis

- Windows 10 / 11
- Application Spotify pour ordinateur
- Python 3.10+ (installé par Setup.bat si absent)

## ❓ FAQ

<details><summary><b>La barre affiche « Waiting for Spotify… »</b></summary>

Ouvrez l'application Spotify et lancez un morceau. La barre lit Spotify via les contrôles multimédias de Windows.
</details>

<details><summary><b>Shazam indique « No Audio Playing »</b></summary>

Shazam écoute la sortie des haut-parleurs. Vérifiez que du son est bien joué et non coupé.
</details>

<details><summary><b>Comment l'arrêter complètement ?</b></summary>

Cliquez sur ✕, utilisez Quit dans le menu, ou lancez app/Durdur.bat.
</details>


---
<div align="center"><sub>Non affilié à Spotify AB ni à Shazam/Apple, ni approuvé par eux. Toutes les marques appartiennent à leurs propriétaires.</sub></div>
