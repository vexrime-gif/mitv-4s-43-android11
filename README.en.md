<div align="center">

<a id="top"></a>

# Xiaomi Mi TV 4S 43″ · Android 11

**`v1.7.5`** · `machuca 1065` · Linux `4.9.243+` · Magisk `31.1` · NinoHome `4.6.0` · `L43M5-5ARUM` (`nino`)

<p>
  <a href="https://github.com/vexrime-gif/mitv-4s-43-android11/releases"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/downloads/vexrime-gif/mitv-4s-43-android11/total?style=flat-square&label=v1.7.5%20Downloads&labelColor=1F242C&color=2563EB" /><img alt="v1.7.5 Downloads" src="https://img.shields.io/github/downloads/vexrime-gif/mitv-4s-43-android11/total?style=flat-square&label=v1.7.5%20Downloads&labelColor=E5E7EB&color=2563EB" /></picture></a>
  <a href="#inside"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Android-11%20(API%2030)-16A34A?style=flat-square&labelColor=1F242C" /><img alt="Android 11" src="https://img.shields.io/badge/Android-11%20(API%2030)-16A34A?style=flat-square&labelColor=E5E7EB" /></picture></a>
  <a href="#inside"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Magisk-31.1-0D9488?style=flat-square&labelColor=1F242C" /><img alt="Magisk 31.1" src="https://img.shields.io/badge/Magisk-31.1-0D9488?style=flat-square&labelColor=E5E7EB" /></picture></a>
  <a href="#gallery"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/NinoHome-4.6.0-7C3AED?style=flat-square&labelColor=1F242C" /><img alt="NinoHome 4.6.0" src="https://img.shields.io/badge/NinoHome-4.6.0-7C3AED?style=flat-square&labelColor=E5E7EB" /></picture></a>
</p>

<p>
  <a href="#downloads">Downloads</a> ·
  <a href="#inside">What's Inside</a> ·
  <a href="#gallery">Gallery</a> ·
  <a href="#installation">Install</a> ·
  <a href="#checksums">SHA-256</a> ·
  <a href="#faq">FAQ</a> ·
  <a href="#support">Support</a>
  &nbsp;&nbsp;|&nbsp;&nbsp;
  <a href="README.md">RU</a> · <b>EN</b> · <a href="README.zh.md">ZH</a> · <a href="README.fi.md">FI</a>
</p>

<img src="screenshots/02_home_ninohome4.png" alt="NinoHome on Xiaomi Mi TV 4S 43" width="100%" />

</div>

| ~415 MB Free RAM | 4K60 HDR · HDMI 2.0 | 40+ Bloat Removed | MBOOT Untouched |
| :---: | :---: | :---: | :---: |
| >250 MB storage reclaimed | HW decoders & 10-bit | No ads or telemetry | Revert to Android 9 anytime |

---

<a id="downloads"></a>

## Downloads · v1.7.5

Both packages ship `MiTVUpgrade_6886.bin` for **Xiaomi Mi TV 4S 43″ Russia (`L43M5-5ARUM` / `nino`)**. Do not flash on `L43M5-5ARU` (without `M`) or other mainboards.

| Build | When to use | Size | Release |
| :--- | :--- | :---: | :---: |
| **`wipedata`** | Upgrading from Android 9 or clean install (**erases `/data`**) | 1.87 GiB | [**v1.7.5-wipedata**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.5-wipedata) |
| **`keepdata`** | Updating an existing Android 11 port (keeps apps and settings) | 1.86 GiB | [**v1.7.5-keepdata**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.5-keepdata) |

[Verify the image before flashing](./tools/check_update.py) · [Full v1.7.5 changelog](./releases/v1.7.5.md) · [SHA-256 checksums](#checksums)

### What's new in v1.7.5

- **NinoHome 4.6.0** — ranks exact matches first across app names and package IDs, restores focus to the search button, remembers the last HDMI/TV input, reuses cached app entries on updates, and syncs 180 strings across 11 languages.
- **TLS certificates** — Android and `tvconfig` share 124 current root CAs from Mozilla (Dec 3, 2026) and AOSP 17 QPR2.
- **Fonts & time zones** — adds 1,067 glyphs from Noto Sans Symbols 2, three new Medeo Mono weights (Medium Italic, SemiBold, SemiBold Italic), Noto 3D Emoji 3.054, and `2026f` time zone data for Android and ICU (597 zones).
- **System** — preserves custom animation scales on boot, trims caches only when `/data` drops below 384 MiB, repairs filesystem metadata in `3rd_rw`, `factory_a`, and `tvservice`, and restores Oasis SELinux labels.

---

<a id="inside"></a>

## What's Inside · Android 9 vs. Android 11

| Area | Stock Android 9 (`nino 4768`) | Android 11 Port (`v1.7.5`) |
| :--- | :--- | :--- |
| **OS & Kernel** | Android 9 (API 28), Linux `4.9.118` | **Android 11 (API 30), Linux `4.9.243+`** (`machuca 1065`) |
| **Root & Tools** | None | **Magisk 31.1** in SAR ramdisk (kernel binary untouched) + **Oasis 1.1.0** + BusyBox 1.37.0 |
| **Hardware Crypto** | Software CPU only | **4 ARMv8 CE modules** (`aes-ce-cipher`, `ghash-ce`, `sha1-ce`, `crc32-arm64`) |
| **Launcher** | PatchWall + Google TV ads | **NinoHome 4.6.0** (`priv-app`): 11 languages, 20 themes, service filters, Open-Meteo weather, 1080p screensaver |
| **RAM & Bloat** | 40+ Xiaomi/Google services | **40+ packages and daemons removed** (~415 MB RAM free) + system `hosts` adblock |
| **4K & GPU** | 4K frame drops | **Mali-470 @ 600 MHz**, 900 MB LZ4 ZRAM, `hashKey_Merlin_RU.bin` (4K60 VP9/HEVC/AVC), `cubic` + `pfifo_fast` Wi-Fi |
| **Display & HDMI** | Enhanced Mode hidden | **HDMI 2.0 Enhanced Mode** (4K 60Hz HDR / 10-bit), BOE 43″ & CSOT 43″ (`V57Y`) panel profiles |
| **Google & WebView** | 2020 system builds | **WebView 141** + `TrichromeLibrary 141` (ES2 fallback for Mali-470), Play Store, YouTube, GMS, Gboard TV |
| **TLS, Fonts & Input** | 2020 CAs, legacy Roboto | **124 root CAs**, **tzdata 2026f**, **Medeo 1.1.0**, **Noto 3D Emoji**, **177 keylayouts + 21 IDC configs** |

<details>
<summary><b>Removed services (40+) & verified hardware</b></summary>

<br />

**Removed packages and daemons:**
- **OTA, telemetry & logs:** `updateservice`, `MiTVBiAnalytics`, `MiTVStat`, `MNetflixObserver`, `GoogleFeedback`, `BackgroundDetectionService`, `k2logcat`.
- **Launchers & Mi services:** `TvHome` (PatchWall), `TVLauncher`, `TVRecommendations`, `MiChannel`, `mitvplus`, `MiTVGallery`, `MiTVDream`, `TVManager`, `TVMusic`, `FloatingFrame`, `TvLock`.
- **Preinstalled & promos:** `PlayAutoInstallConfig`, `Netflix`, `Primevideo`, `PlayGamesPano`, `VideosPano`, `Backdrop`, `RetailDisplay`.
- **Unused daemons & duplicates:** `CalendarProvider`, `ContactsProvider`, `SecureElement`, `DeskClock`, `iorapd`, `perfetto`, `traced`, `incidentd`, `mtk_dynamic_swappiness`, duplicate `/vendor/etc/recovery.img` (−33 MB).

**Verified hardware:**
- **Model:** Xiaomi Mi TV 4S 43″ Russia (`L43M5-5ARUM`, SKU `ELA4528RU`)
- **Board:** `nino` (`MiTV-MSSP1`), `MST148B_10ANQHT_18115` (`V57Y`, profile `V57Y_28`)
- **Panel:** BOE 43″ 4K UHD (`UD_VB1_8LANE_BOE_H10_43.ini`); CSOT 43″ (`pq_F1A`) and other `V57Y` panel profiles included
- **SoC & Wireless:** MStar / MediaTek **M7322** (4× Cortex-A55), Mali-470 MP3, 2 GB RAM, MT7668 Wi-Fi/BT

</details>

---

<a id="gallery"></a>

## Gallery

<table>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/01_about_android11.png" alt="Android 11 System Info" width="100%" /><br />
      <sub><b>System Info</b> — Android 11 · Kernel 4.9.243+ · <code>RTT2.211214.001.1065</code></sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/02_home_ninohome4.png" alt="NinoHome Home Screen" width="100%" /><br />
      <sub><b>Home</b> — pinned apps and recommendations</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/03_movies_filters.png" alt="Movies Tab" width="100%" /><br />
      <sub><b>Movies</b> — service filter chips with deduplicated titles</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/04_home_apps_grid.png" alt="All Apps Grid" width="100%" /><br />
      <sub><b>Apps</b> — search, APK install, and eight-column grid</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/05_move_mode.png" alt="App Reordering" width="100%" /><br />
      <sub><b>Move mode</b> — reorder apps with the remote</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/06_themes_settings.png" alt="Theme Settings" width="100%" /><br />
      <sub><b>Appearance</b> — 20 themes, Swiss Night selected</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/07_weather.png" alt="Weather Dashboard" width="100%" /><br />
      <sub><b>Weather</b> — hourly forecast and precipitation (Open-Meteo)</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/08_screensaver.png" alt="NinoDream Screensaver" width="100%" /><br />
      <sub><b>NinoDream</b> — clock, date, and weather over a landscape</sub>
    </td>
  </tr>
</table>

---

<a id="installation"></a>

## Installation

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontFamily": "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif", "fontSize": "13px", "lineColor": "#484F58", "edgeLabelBackground": "#0D1117", "textColor": "#C9D1D9"}, "flowchart": {"curve": "basis", "nodeSpacing": 28, "rankSpacing": 44, "padding": 14}}}%%
flowchart LR
    A9("<b>Android 9</b><br/>nino 4768"):::muted --> WIPE(["<b>wipedata</b><br/>Erases /data"]):::blue
    A11("<b>Android 11</b><br/>This port"):::muted --> KEEP(["<b>keepdata</b><br/>Keeps /data"]):::indigo
    WIPE --> FLASH("<b>USB FAT32 MBR</b><br/>MiTVUpgrade_6886.bin<br/>Hold MI button + power"):::hub
    KEEP --> FLASH
    FLASH --> SYS("<b>Android 11 v1.7.5</b><br/>Magisk 31.1 · NinoHome 4.6.0"):::green
    FLASH -.->|"MBOOT untouched"| SAFE(["<b>Revert to A9</b><br/>anytime"]):::teal

    classDef muted fill:#161B22,stroke:#30363D,stroke-width:1.5px,color:#E6EDF3
    classDef blue fill:#0B2545,stroke:#0A84FF,stroke-width:1.5px,color:#FFFFFF
    classDef indigo fill:#1D1B4B,stroke:#6366F1,stroke-width:1.5px,color:#FFFFFF
    classDef hub fill:#1C2128,stroke:#8B949E,stroke-width:1.5px,color:#F0F6FC
    classDef green fill:#0B2E1E,stroke:#30D158,stroke-width:2px,color:#FFFFFF
    classDef teal fill:#0B2929,stroke:#2DD4BF,stroke-width:1.5px,stroke-dasharray:4 3,color:#E6EDF3
```

1. Format a USB drive (32 GB or smaller) as **FAT32** with an **MBR** partition table and copy `MiTVUpgrade_6886.bin` to the root directory without renaming it.
2. Verify the SHA-256 hash below.
3. Unplug the TV from power and plug in the USB drive.
4. Hold the physical button on the bottom edge under the **MI** logo (next to the LED), then plug the power cord back in.
5. Release the button once the blue `Upgrading…` screen appears. Flashing takes **5–7 minutes** — do not disconnect power.
6. Unplug the USB drive after completion (first boot after `wipedata` takes **3–5 minutes**).
7. If Magisk asks for *"Additional Setup"* and a reboot, press **Cancel**.

`MBOOT`, `MBOOTB`, and `mmcblk0boot0` are never written, keeping the stock bootloader intact. Flash at your own risk.

---

<a id="checksums"></a>

## Checksums · SHA-256

Official **v1.7.5** hashes (also stored in [`SHA256SUMS.txt`](SHA256SUMS.txt)):

```text
# v1.7.5-wipedata (MiTVUpgrade_6886.bin, 1,890,959,392 B)
acb34b02afecd043f3c4a5c2ae9f7fba321156cf02d35fc31fb0c83aec0e4936

# v1.7.5-keepdata (MiTVUpgrade_6886.bin, 1,889,906,720 B)
aa3f51e9a32ab288d6544e18632745ab5e16736b7e7107d7e99b36633ac22d0f
```

```bash
# Linux / macOS
sha256sum MiTVUpgrade_6886.bin

# Windows (PowerShell)
Get-FileHash MiTVUpgrade_6886.bin -Algorithm SHA256

# Automated image check (+ optional ADB partition & eMMC check via --device)
python tools/check_update.py MiTVUpgrade_6886.bin --expect keepdata
```

---

<a id="faq"></a>

## FAQ

<details>
<summary><b>How do I revert to stock Android 9?</b></summary>

<br />

`MBOOT` is untouched, so rollback uses the same USB steps: put a stock `MiTVUpgrade_6886.bin` for your exact model in the root of a FAT32 (MBR) drive, unplug the TV, hold the button under the MI logo, and plug power back in until `Upgrading…` appears.

</details>

<details>
<summary><b>Magisk asks for "Additional Setup" — what should I press?</b></summary>

<br />

Press **Cancel**. Magisk 31.1 is already built into the SAR ramdisk and runs without patching the kernel binary.

</details>

<details>
<summary><b>Are CSOT and other V57Y display panels supported?</b></summary>

<br />

Yes. Tested on BOE 43″ (`UD_VB1_8LANE_BOE_H10_43.ini`); CSOT 43″ (`pq_F1A`) and other `V57Y` panel profiles are bundled.

</details>

---

<a id="support"></a>

## Credits & Support

- **Base:** Xiaomi `machuca 1065` (Android TV 11, Linux `4.9.243+`)
- **Root & Tools:** [Magisk](https://github.com/topjohnwu/Magisk) 31.1 · Oasis 1.1.0 · Alpine BusyBox 1.37.0 (`armv7`)
- **Fonts & Data:** Medeo 1.1.0 · Noto 3D Emoji · Noto Sans Symbols 2 · [Open-Meteo](https://open-meteo.com/) · [Wikimedia Commons](https://commons.wikimedia.org/)

| Network | Address |
| :--- | :--- |
| **Bitcoin (BTC)** | `bc1p9hw3zsg6aqqjct0zhtfn8vqga7kf2j0uk53njqgcdk29w76jv5fsxz5t96` |
| **Ethereum (ETH)** | `0x9a1E4DBa47b5936b6800d4Ed747f13F36446C872` |
| **Solana (SOL)** | `2uwejiVRqYUuVV6kkcRa1AFoaQwGfqb6CG1R93u9mXmj` |
| **Hyperliquid** | `0x9a1E4DBa47b5936b6800d4Ed747f13F36446C872` |
| **TON** | `UQAXKr-WhuKkPcy4P0SUe3golvYKPbPJxuCNvMvcwffrkgLc` |

<div align="center">
  <sub>Xiaomi Mi TV 4S 43″ (<code>nino</code>) · <a href="#top">Back to top</a></sub>
</div>
