<div align="center">

<img src="../../docs/media/banner.svg" alt="Spotify TaskBar Pro" width="100%">

<img src="https://readme-typing-svg.demolab.com?font=Segoe+UI&weight=700&size=22&duration=2600&pause=700&color=1DB954&center=true&vCenter=true&width=520&lines=Live%20synced%20lyrics%3BBuilt-in%20Shazam%3BAlbum-color%20UI%3BSpinning%20vinyl%20cover%3BOpens%20%26%20closes%20with%20Spotify" alt="">

### Um pequeno mini player flutuante do Spotify para Windows — letras ao vivo, Shazam, interface com a cor do álbum e animações suaves.

<a href="https://github.com/jeaxwdd/SpotifyTaskBarPro/releases/latest"><img src="https://img.shields.io/github/v/release/jeaxwdd/SpotifyTaskBarPro?style=for-the-badge&color=1DB954&label=release" alt=""> <img src="https://img.shields.io/github/downloads/jeaxwdd/SpotifyTaskBarPro/total?style=for-the-badge&color=33C8FF" alt=""> <img src="https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6?style=for-the-badge&logo=windows&logoColor=white" alt=""> <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt=""> <img src="https://img.shields.io/badge/PyQt6-41CD52?style=for-the-badge&logo=qt&logoColor=white" alt=""></a>

<sub><a href="../../README.md">🇬🇧 English</a> · <a href="../../docs/i18n/README.tr.md">🇹🇷 Türkçe</a> · <a href="../../docs/i18n/README.de.md">🇩🇪 Deutsch</a> · <a href="../../docs/i18n/README.fr.md">🇫🇷 Français</a> · <a href="../../docs/i18n/README.es.md">🇪🇸 Español</a> · <a href="../../docs/i18n/README.it.md">🇮🇹 Italiano</a> · <b>🇧🇷 Português</b> · <a href="../../docs/i18n/README.ru.md">🇷🇺 Русский</a> · <a href="../../docs/i18n/README.ja.md">🇯🇵 日本語</a> · <a href="../../docs/i18n/README.zh-CN.md">🇨🇳 简体中文</a> · <a href="../../docs/i18n/README.ko.md">🇰🇷 한국어</a> · <a href="../../docs/i18n/README.ar.md">🇸🇦 العربية</a> · <a href="../../docs/i18n/README.hi.md">🇮🇳 हिन्दी</a></sub>

<br><br><img src="../../docs/media/hero.gif" alt="demo" width="760">

</div>


Pule músicas, leia letras sincronizadas e identifique qualquer música tocando no seu PC sem sair do jogo ou do trabalho. Spotify TaskBar Pro é um widget nativo em Python + Qt que flutua sobre tudo, assume a cor do álbum que você ouve e encolhe com um atalho.


## ✨ Recursos

| | |
|---|---|
| **🎨 Interface com a cor do álbum** | Barra, linha de progresso, brilho da borda e painel de letras se misturam suavemente à cor dominante da capa. |
| **💿 Capa de vinil girando** | A capa gira como um disco enquanto toca, para na pausa e faz transição ao trocar de faixa. |
| **🎤 Letras sincronizadas** | Painel no estilo Spotify: linhas passadas / atual / próximas, rolagem suave, baixadas só com o painel aberto. |
| **🔍 Shazam embutido** | Identifica tudo que sai das suas caixas de som (YouTube, jogos, Discord…). Detecção de silêncio, segunda tentativa, resultado copiado. |
| **⚡ Modo automático** | Abre junto com o Spotify e fecha quando o Spotify fecha — 0 RAM com o Spotify desligado. |
| **🎛️ Modos compacto e solo** | Alt + N reduz a barra a uma mini pílula com controles ou a uma capa girando com anel de progresso. |
| **⏱️ Barra de progresso fluida** | Progresso a 60 FPS, prévia do tempo ao passar o mouse, clique para avançar. |
| **🖱️ Arrastar com física** | Arremesse a barra pela tela: ela desliza com inércia e quica suavemente nas bordas. |
| **✨ Microanimações caprichadas** | Hover suave, quique ao clicar, morph play/pause, seta que gira, ondas do Shazam, fade in/out. |
| **🎮 Sempre no topo** | Fica visível sobre jogos em tela cheia; modo transparente (fantasma) que aparece ao passar o mouse. |

## 📸 Capturas de tela

<div align="center">

<img src="../../docs/media/full.png" alt="Barra completa" width="760"><br><sub>Barra completa</sub><br><br>
<img src="../../docs/media/compact.png" alt="Modo compacto" width="378"> <img src="../../docs/media/solo.png" alt="Modo solo" width="378"><br><sub>Modo compacto · Modo solo</sub><br><br>
<img src="../../docs/media/shazam.gif" alt="Shazam em ação" width="760"><br><sub>Shazam em ação</sub><br><br>
<img src="../../docs/media/lyrics.png" alt="Letras sincronizadas" width="460"><br><sub>Letras sincronizadas</sub>

</div>


## 🚀 Instalação

1. Baixe **SpotifyTaskBarPro-v2.0.0.zip** da [versão mais recente](https://github.com/jeaxwdd/SpotifyTaskBarPro/releases/latest) e extraia.
2. Clique duas vezes em **Setup.bat**.
3. O setup encontra o Python (ou instala o Python 3.11 automaticamente), instala as bibliotecas e cria um atalho na área de trabalho.
4. A barra aparece no canto inferior direito. Use **Alt + N** para reduzir / expandir.

## ⌨️ Controles

| Controle | Ação |
|---|---|
| **Alt + N** · 🖱️🖱️ | Reduzir / expandir |
| 🖱️ ↗ | Arrastar e arremessar a barra |
| ━━●━━ | Linha inferior: prévia e avanço |
| ⏮ ⏯ ⏭ | Anterior · Tocar/Pausar · Próxima |
| − / + | Volume −5% / +5% (roda do mouse também) |
| ••• | Abrir o painel de letras |
| S (Shazam) | Identificar a música do PC (Shazam) |
| ◐ | Modo transparente |
| ⏻ | Modo automático: abrir e fechar com o Spotify |
| – | Ir para o modo compacto |
| ✕ | Sair |
| ❮ / ❯ | Modo compacto: ocultar / mostrar botões |

## ⚡ Modo automático

Clique em **⏻** (ou *Auto: Open & Close with Spotify* no menu da bandeja). Um vigia minúsculo (só ctypes, sem Qt) inicia com o Windows. Quando o Spotify abre, a barra abre; quando o Spotify fecha, a barra fecha por completo. Fechar a barra manualmente com o Spotify aberto é respeitado. Desligar a opção remove a inicialização automática e o vigia encerra sozinho.

## 🪶 Desempenho

- Python + Qt nativo — sem Chromium / Electron.
- Cerca de 30 MB de memória privada medidos; o Gerenciador de Tarefas mostra só alguns MB graças ao corte do working set.
- O Shazam roda em um processo separado e curto: bibliotecas de áudio/IA nunca ficam na memória.
- O timer de animação só roda tocando; as letras só são baixadas com o painel aberto.

## 📋 Requisitos

- Windows 10 / 11
- App do Spotify para desktop
- Python 3.10+ (o Setup.bat instala se faltar)

## ❓ Perguntas frequentes

<details><summary><b>A barra mostra “Waiting for Spotify…”</b></summary>

Abra o app do Spotify e toque uma música. A barra lê o Spotify pelos controles de mídia do Windows.
</details>

<details><summary><b>O Shazam diz “No Audio Playing”</b></summary>

O Shazam escuta a saída das caixas de som. Verifique se há som tocando e se não está mudo.
</details>

<details><summary><b>Como fecho completamente?</b></summary>

Clique em ✕, use Quit no menu da bandeja ou rode app/Durdur.bat.
</details>


---
<div align="center"><sub>Sem afiliação ou endosso do Spotify AB ou do Shazam/Apple. Todas as marcas pertencem aos seus donos.</sub></div>
