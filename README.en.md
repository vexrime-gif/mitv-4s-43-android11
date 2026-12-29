<div align="center">

<a id="top"></a>

# Xiaomi Mi TV 4S 43" · Android 11

**`machuca 1065`** · Magisk 31.1 · NinoHome 4.5.1 · Xiaomi Mi TV 4S 43" Russia (`L43M5-5ARUM` / `nino`)

<p>
  <a href="https://github.com/vexrime-gif/mitv-4s-43-android11/releases"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/downloads/vexrime-gif/mitv-4s-43-android11/total?style=for-the-badge&label=v1.7.3-perf%20Downloads&labelColor=24292F&color=0066CC&logo=github&logoColor=FFFFFF" /><img alt="v1.7.3-perf Downloads" src="https://img.shields.io/github/downloads/vexrime-gif/mitv-4s-43-android11/total?style=for-the-badge&label=v1.7.3-perf%20Downloads&labelColor=1D1D1F&color=0066CC&logo=github&logoColor=FFFFFF" /></picture></a>
  <a href="#comparison"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Android-11%20(API%2030)-15803D?style=for-the-badge&labelColor=24292F&logo=android&logoColor=4ADE80" /><img alt="Android 11" src="https://img.shields.io/badge/Android-11%20(API%2030)-15803D?style=for-the-badge&labelColor=1D1D1F&logo=android&logoColor=4ADE80" /></picture></a>
  <a href="#comparison"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Kernel-4.9.243%2B-4338CA?style=for-the-badge&labelColor=24292F&logo=linux&logoColor=A5B4FC" /><img alt="Linux 4.9.243+" src="https://img.shields.io/badge/Kernel-4.9.243%2B-4338CA?style=for-the-badge&labelColor=1D1D1F&logo=linux&logoColor=A5B4FC" /></picture></a>
  <a href="#downloads"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Magisk-31.1-0F766E?style=for-the-badge&labelColor=24292F" /><img alt="Magisk 31.1" src="https://img.shields.io/badge/Magisk-31.1-0F766E?style=for-the-badge&labelColor=1D1D1F" /></picture></a>
  <a href="#gallery"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/NinoHome-4.4.0-6D28D9?style=for-the-badge&labelColor=24292F" /><img alt="NinoHome 4.4.0" src="https://img.shields.io/badge/NinoHome-4.4.0-6D28D9?style=for-the-badge&labelColor=1D1D1F" /></picture></a>
</p>

<p>
  <a href="#downloads"><kbd> Downloads </kbd></a>
  <a href="#changes"><kbd> Changes </kbd></a>
  <a href="#architecture"><kbd> Upgrade Flow </kbd></a>
  <a href="#comparison"><kbd> A9 vs. A11 </kbd></a>
  <a href="#gallery"><kbd> Gallery </kbd></a>
  <a href="#specs"><kbd> Tech Specs </kbd></a>
  <a href="#installation"><kbd> Install </kbd></a>
  <a href="#checksums"><kbd> Checksums </kbd></a>
  <a href="#faq"><kbd> FAQ </kbd></a>
  <a href="#support"><kbd> Support </kbd></a>
    ·  
  <a href="README.md">RU</a> / <b>EN</b> / <a href="README.zh.md">ZH</a> / <a href="README.fi.md">FI</a>
</p>

<img src="screenshots/02_home_ninohome4.png" alt="NinoHome 4.4.0 on Xiaomi Mi TV 4S 43" width="100%" />

</div>

| ~415 MB RAM Freed | 4K60 HDR & HDMI 2.0 | 40+ Bloat Removed | MBOOT Untouched[^1] |
| :---: | :---: | :---: | :---: |
| >250 MB storage reclaimed | HW decoders & 10-bit unlocked | Telemetry & ads stripped out | Revert to Android 9 anytime |

> [!IMPORTANT]
> **Bootloader integrity.** This firmware never touches or flashes `MBOOT` or `mmcblk0boot0`. Your factory bootloader remains completely intact, so you can return to stock Android 9 over USB at any time. Flash at your own risk.

---

<a id="downloads"></a>

## Downloads

### v1.7.5 · Pre-release

> [!WARNING]
> **L43M5-5ARUM (nino) only.** A full v1.7.5 flash has not been tested on the TV. Back up important data before installing.

| Starting point | v1.7.5 package | Effect on data |
| :--- | :--- | :--- |
| This Android 11 port | [**keepdata**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.5-keepdata) | Keeps apps, accounts and settings |
| Android 9 or a clean install | [**wipedata**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.5-wipedata) | **Erases everything in `/data`** |

[Launcher only · APK](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/download/v1.7.5-keepdata/NinoHome-4.6.0.apk) · [Check the image](./tools/check_update.py) · [Release notes and tests](./releases/v1.7.5.md) · [v1.7.5 SHA-256 checksums](./releases/v1.7.5-SHA256SUMS.txt)

- **NinoHome 4.6.0** ranks exact matches first, restores focus to the search button and remembers the last input. It reuses unchanged app details for faster list updates.
- **Certificates.** Android and `tvconfig` now share 124 root certificates, down from 189. The set combines Mozilla’s December 3, 2026 bundle and AOSP 17 QPR2.
- **Fonts.** The update adds 1,067 symbols and three Medeo Mono styles. Host tests covered 3,972 Unicode 18 emoji sequences.
- **System.** Startup preserves custom animation settings and trims caches only when storage runs low. Filesystem metadata was repaired in the `3rd_rw`, `factory_a` and `tvservice` images.
- Android and ICU now use the same 2026f time zone data. All 597 identifiers are retained.

### v1.7.3-perf · Stable release

Both releases package `MiTVUpgrade_6886.bin`. Confirm the SHA-256 hash in [Checksums](#checksums) before copying to USB.

| Build | Recommended For | Size | Release |
| :--- | :--- | :---: | :---: |
| **`wipedata`** | **Required when upgrading from Android 9.** Wipes `/data` for a clean install.[^2] | 1.87 GiB | [<picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Download-v1.7.3-perf%20wipedata-0066CC?style=for-the-badge&labelColor=24292F&logo=github&logoColor=FFFFFF" /><img alt="Download v1.7.3-perf wipedata" src="https://img.shields.io/badge/Download-v1.7.3-perf%20wipedata-0066CC?style=for-the-badge&labelColor=1D1D1F&logo=github&logoColor=FFFFFF" /></picture>](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.3-perf-wipedata) |
| **`keepdata`** | **Updating an existing Android 11 port.** Preserves apps, accounts, and settings. | 1.86 GiB | [<picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Download-v1.7.3-perf%20keepdata-4338CA?style=for-the-badge&labelColor=24292F&logo=github&logoColor=FFFFFF" /><img alt="Download v1.7.3-perf keepdata" src="https://img.shields.io/badge/Download-v1.7.3-perf%20keepdata-4338CA?style=for-the-badge&labelColor=1D1D1F&logo=github&logoColor=FFFFFF" /></picture>](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.3-perf-keepdata) |

---

<a id="changes"></a>

## What's inside · v1.7.3-perf

| Area | Change |
| :--- | :--- |
| **System** | Android 11 (`machuca 1065`), Magisk 31.1, NinoHome 4.5.1; ads and 40+ Xiaomi/Google services removed. |
| **Oasis** | System manager Oasis 1.1.0: memory, cache, processes, apps and autostart; Swiss typography, dark theme by default, two banners. |
| **WebView** | `141.0.7390.122` + `TrichromeLibrary` 141: ES2 fallback, GPU rendering on Mali-470; 158/160 require GLES3. |
| **Fonts** | Noto Color Emoji 3.054 in `/product/fonts`, fixed `fonts.xml`, Medeo 1.1.0. |
| **Themes** | 20 themes: light, dark, true OLED, Swiss grid, Mono, Bauhaus, Graphite, Linen, Midnight, Ember, Moss, Carbon, Ocean and Violet; Wikimedia wallpapers keep their colour, the screensaver starts after idle; app banners stay rectangular. |
| **Time** | tzdata `2025c` (597 zones), default zone `Europe/Moscow`; the selected zone is kept, and the launcher clock follows a zone change immediately. |
| **Install** | `wdt_enable 0` before writing; `MBOOT`, `MBOOTB` and `mmcblk0boot0` are never touched. |
| **Compatibility** | 43″ nino; 5ARU/55″ as testing progresses. |

---

<a id="architecture"></a>

## Upgrade & Rollback Flow

```mermaid
%%{init: {
  "theme": "base",
  "themeVariables": {
    "fontFamily": "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Segoe UI', Helvetica, Arial, sans-serif",
    "fontSize": "13px",
    "lineColor": "#484F58",
    "edgeLabelBackground": "#0D1117",
    "textColor": "#C9D1D9"
  },
  "flowchart": {
    "curve": "basis",
    "nodeSpacing": 32,
    "rankSpacing": 48,
    "padding": 18
  }
}}%%
flowchart LR
    A9("<b>Stock Android 9</b><br/>nino 4768"):::muted
    A11("<b>Android 11 Port</b><br/>Existing build"):::muted

    WIPE(["<b>wipedata</b><br/>Clean install · wipes /data"]):::blue
    KEEP(["<b>keepdata</b><br/>In-place update · keeps /data"]):::indigo

    FLASH("<b>USB Flash · FAT32 MBR</b><br/>MiTVUpgrade_6886.bin<br/>Hold MI button + power"):::hub

    SYS("<b>Android 11 · machuca 1065</b><br/>Magisk 31.1 · NinoHome 4.5.1"):::green
    SAFE(["<b>MBOOT Untouched</b><br/>Revert to stock A9 anytime"]):::teal

    A9 --> WIPE
    A11 --> KEEP
    WIPE --> FLASH
    KEEP --> FLASH
    FLASH --> SYS
    FLASH -.->|"Bootloader skipped"| SAFE

    classDef muted fill:#161B22,stroke:#30363D,stroke-width:1.5px,color:#E6EDF3
    classDef blue fill:#0B2545,stroke:#0A84FF,stroke-width:1.5px,color:#FFFFFF
    classDef indigo fill:#1D1B4B,stroke:#6366F1,stroke-width:1.5px,color:#FFFFFF
    classDef hub fill:#1C2128,stroke:#8B949E,stroke-width:1.5px,color:#F0F6FC
    classDef green fill:#0B2E1E,stroke:#30D158,stroke-width:2px,color:#FFFFFF
    classDef teal fill:#0B2929,stroke:#2DD4BF,stroke-width:1.5px,stroke-dasharray:4 3,color:#E6EDF3

    linkStyle 0,2 stroke:#0A84FF,stroke-width:1.5px
    linkStyle 1,3 stroke:#6366F1,stroke-width:1.5px
    linkStyle 4 stroke:#30D158,stroke-width:2px
    linkStyle 5 stroke:#2DD4BF,stroke-width:1.5px
```

---

<a id="comparison"></a>

## Android 9 vs. Android 11

| Area | Stock Android 9 (`nino 4768`) | Android 11 Port (`machuca 1065`) |
| :--- | :--- | :--- |
| **OS & Kernel** | Android 9 (API 28), Linux `4.9.118` | **Android 11 (API 30), Linux `4.9.243+`** |
| **Root** | None | **Magisk 31.1** in SAR ramdisk (stock kernel binary untouched) |
| **Hardware Crypto** | Software CPU crypto only | **4 ARMv8 CE modules** (`aes-ce-cipher`, `ghash-ce`, `sha1-ce`, `crc32-arm64`) for faster VPN and HTTPS |
| **Launcher** | PatchWall + ad-heavy Google TV | **NinoHome 4.5.1** (`priv-app`): follows Android TV system language (11 languages), 20 themes with distinct layouts, deduplicated Watch Next, service filters, D-pad app reordering, Open-Meteo weather, 1080p screensaver |
| **System Bloat & RAM** | 40+ telemetry, ad, and background services (`TVManager`, `MiTVGallery`, `PatchWall`, etc.) | **40+ packages and daemons removed** (~415 MB RAM freed, >250 MB storage reclaimed) plus system `hosts` ad/telemetry blocklist |
| **4K Playback & Tuning** | 4K frame drops and memory stalls | **Mali-470 locked at 600 MHz**, ZRAM 900 MB LZ4 (`swappiness=60`, `page-cluster=0`), SurfaceFlinger tuning, `hashKey_Merlin_RU.bin` HW decoders (4K60 VP9/HEVC/AVC), `cubic` + `pfifo_fast` Wi-Fi stack |
| **Display & HDMI 2.0** | HDMI Enhanced Mode hidden | **HDMI 2.0 Enhanced Mode unlocked** (4K 60Hz HDR / 10-bit) + BOE 43" color matrices on A11 MIU tables |
| **Google Apps & WebView** | 2020 system builds | **WebView 141** + **TrichromeLibrary 141**, Google-signed Play Store, YouTube, GMS, Gboard TV, Katniss, GoogleTTS, and HyperOS TV components |
| **Root CA Store** | Outdated 2020 certificates | **189 current root CAs** (Mozilla CA Bundle + AOSP 17 + valid A11 roots) in `/system` and `/tvconfig` |
| **Fonts & Controllers** | Legacy Roboto, basic A9 keylayouts | **Medeo v1.1.0** (`MedeoSans` + `MedeoMono`), **Noto 3D Emoji**, and **177 keylayouts + 21 IDC configs** (AOSP 17 + HyperOS TV) |

<details>
<summary><b>Technical details — Kernel tuning, localization, decoders & removed packages</b></summary>

<br />

**What was added and changed:**
- **Root:** Magisk 31.1 in SAR ramdisk; the stock kernel binary is untouched.
- **Crypto:** 4 ARMv8 CE modules (`aes-ce-cipher`, `ghash-ce`, `sha1-ce`, `crc32-arm64`) for VPN and HTTPS.
- **Launcher:** NinoHome 4.5.1 (`priv-app`) — 11 languages, 20 themes, deduplicated Watch Next, service filters, D-pad reordering, Open-Meteo weather, 1080p screensaver.
- **Memory & GPU:** Mali-470 locked at 600 MHz; 900 MB LZ4 ZRAM (`swappiness=60`, `page-cluster=0`); SurfaceFlinger tuning.
- **Network:** `cubic` + `pfifo_fast` Wi-Fi stack.
- **Display:** HDMI 2.0 Enhanced Mode (4K 60Hz HDR / 10-bit); BOE 43" color matrices on A11 MIU tables.
- **Google:** WebView 141 + TrichromeLibrary 141, Play Store, YouTube, GMS, Gboard TV, Katniss, GoogleTTS, HyperOS TV components.
- **Certificates:** 189 root CAs (Mozilla CA Bundle + AOSP 17 + A11) in `/system` and `/tvconfig`.
- **Fonts & input:** Medeo v1.1.0, Noto 3D Emoji, 177 keylayouts and 21 IDC configs.
- **4K decoders:** `hashKey_Merlin_RU.bin` in `/tvconfig/config/HASHKEY_SIGN/`.

```diff
- Kernel 4.9.118 · Software CPU crypto · Stock dynamic GPU/ZRAM
+ Kernel 4.9.243+ · ARMv8 CE (aes-ce-cipher, ghash-ce, sha1-ce, crc32-arm64)
+ Mali-470 locked @ 600 MHz · 900 MB LZ4 ZRAM (swappiness=60, page-cluster=0)
+ SurfaceFlinger tuning · cubic + pfifo_fast Wi-Fi stack · BusyBox 1.37.0 (67 applets)
```

<dl>
  <dt>NinoHome 4.5.1 Localization (11 Languages)</dt>
  <dd>Switches automatically with Android TV system settings: English, Russian, Ukrainian, French, German, Spanish, Italian, Polish, Turkish, Belarusian, and Kazakh.</dd>
  <dt>Hardware 4K Decoders</dt>
  <dd>Ships the original <code>hashKey_Merlin_RU.bin</code> in <code>/tvconfig/config/HASHKEY_SIGN/</code> for stable hardware AVC, HEVC, VP9 (4K60), AAC, and AC3 decoding.</dd>
  <dt>Typography & Shell</dt>
  <dd><code>MedeoSans</code> + <code>MedeoMono</code> (Medeo v1.1.0), Google Noto 3D Emoji, and static <code>armv7</code> BusyBox 1.37.0 in <code>/system/xbin</code>.</dd>
</dl>

**What was removed (40+ packages and daemons):**

| Category | Removed Packages & Daemons |
| :--- | :--- |
| **OTA, Telemetry & Logs** | `updateservice`, `MiTVBiAnalytics`, `MiTVStat`, `MNetflixObserver`, `GoogleFeedback`, `BackgroundDetectionService`, `k2logcat` — disable OTA, analytics, and background logs. |
| **Launchers & Mi Services** | `TvHome` (PatchWall), `TVLauncher`, `TVRecommendations`, `MiChannel`, `mitvplus`, `MiTVGallery`, `MiTVDream`, `TVManager`, `TVMusic`, `FloatingFrame`, `TvLock` — remove PatchWall, promo recommendations, and unused Mi services. |
| **Preinstalled & Promo** | `PlayAutoInstallConfig`, `Netflix`, `Primevideo`, `PlayGamesPano`, `VideosPano`, `Backdrop`, `RetailDisplay` — remove bundled streaming apps, promos, and auto-install. |
| **Unused System Daemons** | `CalendarProvider`, `ContactsProvider`, `SecureElement`, `DeskClock`, `iorapd`, `perfetto`, `traced`, `incidentd`, `mtk_dynamic_swappiness` — reduce background load and RAM use. |
| **Storage Cleanup** | Duplicate `/vendor/etc/recovery.img` (33 MB reclaimed) — frees space in `/vendor`. |

</details>

---

<a id="gallery"></a>

## Gallery · NinoHome 4.4.0

<table>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/01_about_android11.png" alt="Android 11 About Device" width="100%" /><br />
      <sub><b>System Info</b> — Android 11 · Kernel 4.9.243+ · Build <code>RTT2.211214.001.1065</code></sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/02_home_ninohome4.png" alt="NinoHome 4.4.0 Home Screen" width="100%" /><br />
      <sub><b>NinoHome 4.4.0</b> — Pinned apps and recommendations</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/03_movies_filters.png" alt="Movies Tab with Service Filters" width="100%" /><br />
      <sub><b>Movies</b> — Streaming service filter chips with deduplicated titles</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/04_home_apps_grid.png" alt="All Apps Grid Mode" width="100%" /><br />
      <sub><b>Apps</b> — Search, APK installation and an eight-column grid</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/05_move_mode.png" alt="App Reordering Mode" width="100%" /><br />
      <sub><b>Move mode</b> — Reorder pinned apps with the remote</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/06_themes_settings.png" alt="NinoHome 4.4.0 Theme Settings" width="100%" /><br />
      <sub><b>Appearance</b> — Swiss Night selected</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/07_weather.png" alt="Weather Dashboard" width="100%" /><br />
      <sub><b>Weather</b> — Hourly forecast and precipitation</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/08_screensaver.png" alt="NinoDream Screensaver" width="100%" /><br />
      <sub><b>NinoDream</b> — Clock, date and weather over a landscape</sub>
    </td>
  </tr>
</table>

---

<a id="specs"></a>

## Tech Specs

> [!CAUTION]
> Confirm your exact TV model (`L43M5-5ARUM`) and board codename (`nino`) before flashing. Do not flash this build on other screen sizes or non-`V57Y` mainboards.

| Component | Specification |
| :--- | :--- |
| **Model** | Xiaomi Mi TV 4S 43" Russia (`L43M5-5ARUM`, SKU `ELA4528RU`) |
| **Board & Codename** | `nino` (`MiTV-MSSP1`), mainboard `MST148B_10ANQHT_18115` (`V57Y`, profile `V57Y_28`) |
| **Display Panel** | Verified on BOE 43" 4K UHD 3840×2160 (`UD_VB1_8LANE_BOE_H10_43.ini`)[^3] |
| **SoC & Memory** | MStar / MediaTek **M7322** (4× Cortex-A55), Mali-470 MP3, 2 GB RAM |
| **Wireless** | MediaTek MT7668 Wi-Fi / Bluetooth |

---

<a id="installation"></a>

## Installation

**Pre-Flash Checklist**
- [ ] USB flash drive formatted as <kbd>FAT32</kbd> with an <kbd>MBR</kbd> partition table (32 GB or smaller recommended)
- [ ] Correct `MiTVUpgrade_6886.bin` downloaded (`wipedata` from Android 9, or `keepdata` when updating Android 11)
- [ ] SHA-256 verified against [Checksums](#checksums)

**Flashing Steps**
1. Copy `MiTVUpgrade_6886.bin` to the **root directory** of the USB drive without renaming it.
2. **Unplug the TV from the wall outlet**, then plug the USB drive into a TV USB port.
3. Find the physical button on the **bottom edge of the TV under the <kbd>MI</kbd> logo**, next to the white LED and IR receiver.
4. **Press and hold** that button, then reconnect the power cord without releasing it.
5. Keep holding until the blue <kbd>Upgrading…</kbd> screen appears, then release.
6. Wait **5–7 minutes** for flashing to complete.
7. Once finished, **unplug the USB drive** and let Android 11 boot. First boot after `wipedata` takes **3–5 minutes**.
8. Magisk 31.1 installs automatically on first boot. If an *"Additional Setup"* / reboot dialog appears, press <kbd>Cancel</kbd>.

> [!WARNING]
> **Do not disconnect power while <kbd>Upgrading…</kbd> is active.** Power loss during flashing can leave system partitions incomplete.

---

<a id="checksums"></a>

## Verify Checksums

For **v1.7.5**, use the [separate SHA-256 checksums](./releases/v1.7.5-SHA256SUMS.txt). The values below and [`SHA256SUMS.txt`](SHA256SUMS.txt) apply to **v1.7.3-perf**.

```text
# v1.7.3-perf-wipedata (MiTVUpgrade_6886.bin)
7363b8aa289e52732e5c6d6d2a77728149a3e5ac3bcaf13373c1cd7be8777743

# v1.7.3-perf-keepdata (MiTVUpgrade_6886.bin)
e31da782f1b5a8252be96b5c4f4c239c8636e7e83bfa6a4c89731495fc27341f
```

**Linux / macOS**
```bash
sha256sum MiTVUpgrade_6886.bin
```

**Windows (PowerShell)**
```powershell
Get-FileHash MiTVUpgrade_6886.bin -Algorithm SHA256
```

---

<a id="faq"></a>

## FAQ & Rollback

<details>
<summary><b>How do I revert to stock Android 9?</b></summary>

<br />

Because `MBOOT` is never touched, rolling back uses the exact same USB sequence:
1. Place a stock Android 9 `MiTVUpgrade_6886.bin` in the root of a <kbd>FAT32</kbd> (<kbd>MBR</kbd>) USB drive.
2. Unplug the TV, insert the USB drive, hold the physical button under the <kbd>MI</kbd> logo, and plug power back in until <kbd>Upgrading…</kbd> appears.

</details>

<details>
<summary><b>Magisk shows an "Additional Setup" / reboot dialog — what should I do?</b></summary>

<br />

Press <kbd>Cancel</kbd>. Magisk 31.1 is pre-integrated into the SAR ramdisk and works out of the box without modifying the stock kernel binary.

</details>

<details>
<summary><b>Are non-BOE display panels supported?</b></summary>

<br />

Yes. Alongside BOE 43" 4K UHD (`UD_VB1_8LANE_BOE_H10_43.ini`), CSOT 43" (`pq_F1A`) and other `V57Y` panel profiles are bundled in the firmware.

</details>

---

<a id="support"></a>

## Support

If this port is useful and you want to support further development:

| Network | Address |
| :--- | :--- |
| **Bitcoin (BTC)** | `bc1p9hw3zsg6aqqjct0zhtfn8vqga7kf2j0uk53njqgcdk29w76jv5fsxz5t96` |
| **Ethereum (ETH)** | `0x9a1E4DBa47b5936b6800d4Ed747f13F36446C872` |
| **Solana (SOL)** | `2uwejiVRqYUuVV6kkcRa1AFoaQwGfqb6CG1R93u9mXmj` |
| **Hyperliquid** | `0x9a1E4DBa47b5936b6800d4Ed747f13F36446C872` |
| **TON** | `UQAXKr-WhuKkPcy4P0SUe3golvYKPbPJxuCNvMvcwffrkgLc` |

---

## Credits

<dl>
  <dt>Base Firmware</dt>
  <dd>Xiaomi <code>machuca 1065</code> (Android TV 11 · Linux <code>4.9.243+</code>)</dd>
  <dt>Root Framework</dt>
  <dd><a href="https://github.com/topjohnwu/Magisk">Magisk</a> 31.1</dd>
  <dt>Typography & Emoji</dt>
  <dd>Medeo v1.1.0 · Google Noto 3D Emoji</dd>
  <dt>Weather & Screensaver Feeds</dt>
  <dd><a href="https://open-meteo.com/">Open-Meteo</a> · <a href="https://commons.wikimedia.org/">Wikimedia Commons</a></dd>
  <dt>Shell Utilities</dt>
  <dd>Alpine BusyBox 1.37.0 (static <code>armv7</code>)</dd>
</dl>

---

[^1]: `MBOOT` and `mmcblk0boot0` are excluded from the flashing script, keeping the factory bootloader intact.
[^2]: First boot after flashing `wipedata` takes 3–5 minutes while system caches initialize.
[^3]: CSOT 43" (`pq_F1A`) and other `V57Y` panel profiles are bundled alongside BOE 43".

<div align="center">
  <sub>Xiaomi Mi TV 4S 43" (<code>nino</code>) · <a href="#top">Back to top</a></sub>
</div>
