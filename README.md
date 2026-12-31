<p align="center">
  <img src="https://github.com/AppsMobs/AppsMobs/blob/main/assets/logo_2.png?raw=true" alt="AppsMobs logo" width="110" />
</p>

<h1 align="center">AppsMobs</h1>

<p align="center">
  <strong>Automate Android phones from your Windows PC.</strong><br />
  See their screens, control them, and let scripts do the repetitive taps. With Python, with blocks, or with your own AI.
</p>

<p align="center">
  <a href="https://github.com/AppsMobs/AppsMobs/releases/latest"><img src="https://img.shields.io/github/v/release/AppsMobs/AppsMobs?label=Download&color=8b5cf6" alt="Latest release" /></a>
  <img src="https://img.shields.io/badge/Windows-10%20%2F%2011-0078D6" alt="Windows 10 and 11" />
  <img src="https://img.shields.io/badge/Android-no%20root-3DDC84" alt="Android, no root" />
  <img src="https://img.shields.io/badge/Python-scripts-3776AB?logo=python&logoColor=white" alt="Python scripts" />
  <a href="https://discord.gg/yzEkPE8YNd"><img src="https://img.shields.io/badge/Discord-join-5865F2?logo=discord&logoColor=white" alt="Discord" /></a>
</p>

<p align="center">
  <a href="https://github.com/AppsMobs/AppsMobs/releases/latest"><strong>Download</strong></a> ·
  <a href="https://www.appsmobs.com/en/docs">Documentation</a> ·
  <a href="https://www.appsmobs.com/en/docs/functions">Functions</a> ·
  <a href="https://www.appsmobs.com/en/pricing">Pricing</a> ·
  <a href="https://www.appsmobs.com">Website</a>
</p>

<p align="center">
  <img src="https://github.com/AppsMobs/AppsMobs/blob/main/assets/screenshots/dashboard.webp?raw=true" alt="AppsMobs dashboard: connected devices, running scripts and errors" width="900" />
</p>

## 🆕 What's new

| Version | Highlights |
|---|---|
| **1.2.18** | **A proxy for each device**: HTTP, HTTPS or SOCKS5, with a test button. Nothing to install on the phone. |
| **1.2.17** | Clearer sign-in messages, and app copies that follow screen rotation. |
| **1.2.16** | **New Playground**: redesigned block editor and searchable Help panel. **App clones** now use the copies already on your phone. |
| **1.2.14** | All phone windows open together, with a new **Auto** quality that keeps phones cooler. |
| **1.2.12** | **Free plan**, Vision AI detection in every plan, and better support for tablets and landscape screens. |

Full notes are on the [Releases](https://github.com/AppsMobs/AppsMobs/releases) page.

## ✨ Features

### 📱 Control your phones

Connect phones over USB or Wi-Fi, and emulators too. Watch the screen live, tap, swipe and type with your mouse and keyboard, or send the same action to several devices at once.

<p align="center">
  <img src="https://github.com/AppsMobs/AppsMobs/blob/main/assets/screenshots/control.webp?raw=true" alt="Live phone screen with quick settings" width="800" />
</p>

### 🧩 Build without code

Stack blocks: open an app, wait for an image, repeat, tap. AppsMobs writes the Python next to them as you go. You can switch to code at any time.

<p align="center">
  <img src="https://github.com/AppsMobs/AppsMobs/blob/main/assets/screenshots/editor.webp?raw=true" alt="Block editor with the generated Python script" width="800" />
</p>

### 🐍 Or write Python

Every function is ready to use, with no import. The Help panel lets you search them, read an example and insert it in one click.

```python
open_app("com.example.app")

if tap_image("start.png", timeout=15):
    log("Started")
    random_wait(1, 2)
    tap_text("Continue")
else:
    log("Start button not found")
```

| To do this | Use |
|---|---|
| Touch the screen | `tap`, `long_press`, `swipe`, `drag`, `pinch_out` |
| Find an image | `tap_image`, `wait_image`, `image_visible`, `scroll_to_image` |
| Find a text | `tap_text`, `wait_text`, `ocr_screen` |
| Type and navigate | `type_text`, `press_back`, `press_home` |
| Manage apps | `open_app`, `close_app`, `install_app` |
| Recognize objects | `smart_detect`, `smart_click`, `wait_screen` |

<p align="center">
  <img src="https://github.com/AppsMobs/AppsMobs/blob/main/assets/screenshots/help.webp?raw=true" alt="Help panel open on the tap_image function" width="800" />
</p>

### 👁️ Vision AI

Teach AppsMobs to find objects or recognize screens, even when they move or change size. It takes four steps, all inside the app: **capture, annotate, train, test**. Everything runs on your PC.

<p align="center">
  <img src="https://github.com/AppsMobs/AppsMobs/blob/main/assets/screenshots/vision.webp?raw=true" alt="Vision AI finding coins and chests on a live screen" width="800" />
</p>

### 👥 App clones

Run several copies of an app on one phone, each in its own window with its own scripts. AppsMobs finds the copies you already made with an app cloner. The limit is your phone's memory.

<p align="center">
  <img src="https://github.com/AppsMobs/AppsMobs/blob/main/assets/screenshots/clones.webp?raw=true" alt="App clones page" width="800" />
</p>

### 🌐 A proxy for each device

Give each phone its own HTTP, HTTPS or SOCKS5 proxy, with no root. Test it first to see the exit IP, the city and the response time. Apps that follow the Android system proxy use it; some apps connect directly and do not.

<p align="center">
  <img src="https://github.com/AppsMobs/AppsMobs/blob/main/assets/screenshots/proxy.webp?raw=true" alt="Device proxy window after a successful test" width="600" />
</p>

### ⏰ Scheduled scripts

Run a script every 30 minutes, every morning or on a given date, on one device or on any free one. Tasks run while AppsMobs is open.

<p align="center">
  <img src="https://github.com/AppsMobs/AppsMobs/blob/main/assets/screenshots/automation.webp?raw=true" alt="Scheduled tasks and the next 24 hours" width="800" />
</p>

### 🤖 Scripts written by your own AI

AppsMobs never asks for an API key. Your usual AI learns the real functions in one of two ways:

- **[MCP server](https://www.appsmobs.com/en/docs/mcp)**: add `https://www.appsmobs.com/mcp` to Claude, ChatGPT, Codex or Cursor. The AI looks up the documentation and checks its script before giving it to you.
- **[AI pack](https://www.appsmobs.com/en/docs/ai-pack)**: one text to paste into any AI, or a ready-made Claude Skill.

### 📋 Clear logs

Follow every script on every device in one console, with filters, search and export.

<p align="center">
  <img src="https://github.com/AppsMobs/AppsMobs/blob/main/assets/screenshots/console.webp?raw=true" alt="Console with live logs" width="800" />
</p>

<p align="center"><sub>Screenshots show the real interface with sample data.</sub></p>

## 🚀 Get started

1. **[Download the latest release](https://github.com/AppsMobs/AppsMobs/releases/latest)**: `AppsMobs-Setup-<version>-x64.exe` to install it, or the `Portable` file to run it directly.
2. Windows may show "Windows protected your PC", because the installer is not signed yet. Click **More info**, then **Run anyway**.
3. Turn on **USB debugging** on your phone and plug it in. It appears on the Dashboard.
4. Open the **Playground** and run your first script.

**You need** Windows 10 or 11 (64-bit) and an Android phone or an emulator.

📘 Step-by-step guide: [English](https://github.com/AppsMobs/AppsMobs/blob/main/AppsMobs%20Getting%20Started%20Guide%20-%20EN.md) · [Français](https://github.com/AppsMobs/AppsMobs/blob/main/Appsmobs%20Guide%20de%20prise%20en%20main%20-%20FR.md)

🎮 Example: [block puzzle](https://github.com/AppsMobs/AppsMobs/tree/main/games/block-puzzle), with the script, annotated screens and a trained model.

## 💳 Plans

| | Free | Player | Pro | Farm |
|---|---|---|---|---|
| **Per month** | €0 | €9 | €24 | €49 |
| **Per year** | €0 | €90 | €240 | €490 |
| **Devices at the same time** | 1 | 3 | 10 | 30 |
| **PCs** | 1 | 1 | 1 | 3 |
| **Script run time** | 1 h per day | Unlimited | Unlimited | Unlimited |
| **Vision AI with provided models** | ✓ | ✓ | ✓ | ✓ |
| **Train your own models** | – | ✓ | ✓ | ✓ |
| **Scheduler** | – | ✓ | ✓ | ✓ |
| **Device pools** | – | – | ✓ | ✓ |
| **Support** | Community | Email, 48 h | Priority, 48 h | Priority, 24 h |

No watermark on any plan. Pro has a 7-day free trial. Current prices are on the [pricing page](https://www.appsmobs.com/en/pricing).

## 💬 Help

- Questions: [Discord](https://discord.gg/yzEkPE8YNd)
- Something not working: [troubleshooting](https://www.appsmobs.com/en/docs/troubleshooting)

You are responsible for what you automate: follow the rules of the apps you use.

<p align="center"><sub>See <a href="https://github.com/AppsMobs/AppsMobs/blob/main/LICENSE">LICENSE</a>.</sub></p>
