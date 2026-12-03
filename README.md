<div align="center">

# Xiaomi Mi TV 4S 43" · Android 11 Port

Android 11 (`machuca 1065`) with Magisk 31.1 and NinoHome 4.1 for **Xiaomi Mi TV 4S 43" Russia** (`L43M5-5ARUM` / `nino` / MStar M7322)

<p>
  <a href="#downloads"><img src="https://img.shields.io/badge/Android-11%20(API%2030)-3DDC84?style=for-the-badge&logo=android&logoColor=white" alt="Android 11" /></a>
  <a href="#android-9-vs-android-11"><img src="https://img.shields.io/badge/Kernel-4.9.243+-FCC624?style=for-the-badge&logo=linux&logoColor=black" alt="Linux 4.9.243+" /></a>
  <a href="#downloads"><img src="https://img.shields.io/badge/Root-Magisk%2031.1-00AF9C?style=for-the-badge" alt="Magisk 31.1" /></a>
  <a href="#screenshots"><img src="https://img.shields.io/badge/Launcher-NinoHome%204.1-5B8DEF?style=for-the-badge" alt="NinoHome 4.1" /></a>
  <a href="#installation"><img src="https://img.shields.io/badge/MBOOT-Untouched-2EA043?style=for-the-badge" alt="MBOOT Untouched" /></a>
</p>

**English** · [**🇷🇺 Русский (README.ru.md)**](README.ru.md)

[Downloads](#downloads) · [Screenshots](#screenshots) · [Android 9 vs 11](#android-9-vs-android-11) · [Installation](#installation) · [Checksums](#verify-checksums) · [Support](#support)

<br />

<img src="screenshots/02_home_ninohome4.png" alt="NinoHome 4.0 on Xiaomi Mi TV 4S 43" width="92%" />

</div>

---

> [!IMPORTANT]
> **Bootloader safety:** This firmware does not modify or flash `MBOOT` or `mmcblk0boot0`. Your factory bootloader stays intact, so you can revert to stock Android 9 over USB at any time. Flash at your own risk.

> [!WARNING]
> Tested on L43M5-5ARUM (43″). A 55″ MSSP1 installation was reported to restart at 34%. The cause is unconfirmed.

## Downloads

Download all four parts from one release and follow REASSEMBLE.txt. The resulting file must be named `MiTVUpgrade_6886.bin`.

| Build | Use case | Size | SHA-256 | Release |
| :--- | :--- | :---: | :--- | :---: |
| **`wipedata`** | **Required when upgrading from Android 9.** Wipes `/data` for a clean install. | 1.73 GiB | `6835535e17d1d9a17163b8a1a56b6686eff123a4c24d6a9c9ef178d63f4dbcaf` | [**Download `wipedata`**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.1-wipedata) |
| **`keepdata`** | Updating an existing Android 11 port while keeping apps, accounts, and settings. | 1.73 GiB | `95aa78df906456088c54138b0d8080be1d1791be1afcc6309f7a8a7ce00a7962` | [**Download `keepdata`**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.1-keepdata) |

## Tested Hardware

| Component | Details |
| :--- | :--- |
| **Model** | Xiaomi Mi TV 4S 43" Russia (`L43M5-5ARUM`, SKU `ELA4528RU`) |
| **Board & Codename** | `nino` (`MiTV-MSSP1`), mainboard `MST148B_10ANQHT_18115` (`V57Y`, profile `V57Y_28`) |
| **Panel** | BOE 43" 4K UHD 3840x2160 (`UD_VB1_8LANE_BOE_H10_43.ini`). CSOT 43" (`pq_F1A`) and other `V57Y` panel profiles are included. |
| **SoC / Memory / Radio** | MStar / MediaTek **M7322** (4x Cortex-A55), Mali-470 MP3, 2 GB RAM, MT7668 Wi-Fi/BT |

## Android 9 vs Android 11

| Area | Stock Android 9 (`nino 4768`) | Android 11 Port (`machuca 1065`) |
| :--- | :--- | :--- |
| **OS & Kernel** | Android 9 (API 28), Linux `4.9.118` | **Android 11 (API 30), Linux `4.9.243+`** |
| **Root** | None | **Magisk 31.1** in SAR ramdisk (stock kernel binary untouched) |
| **Hardware Crypto** | Software CPU crypto only | **4 ARMv8 CE modules** (`aes-ce-cipher`, `ghash-ce`, `sha1-ce`, `crc32-arm64`) for faster VPN and HTTPS |
| **Launcher** | PatchWall + ad-heavy Google TV | **NinoHome 4.1** (`priv-app`): follows Android TV system language (11 languages), four themes with distinct layouts, deduplicated Watch Next, service filters, D-pad app reordering, Open-Meteo weather, 1080p screensaver |
| **System Bloat & RAM** | 40+ telemetry, ad, and background services (`TVManager`, `MiTVGallery`, `PatchWall`, etc.) | **40+ packages and daemons removed** (~415 MB RAM freed, >250 MB storage reclaimed) plus system `hosts` ad/telemetry blocklist |
| **4K Playback & Tuning** | 4K frame drops and memory stalls | **Mali-470 locked at 600 MHz**, ZRAM 900 MB LZ4 (`swappiness=60`, `page-cluster=0`), SurfaceFlinger tuning, `hashKey_Merlin_RU.bin` HW decoders (4K60 VP9/HEVC/AVC), `cubic` + `pfifo_fast` Wi-Fi stack |
| **Display & HDMI 2.0** | HDMI Enhanced Mode hidden | **HDMI 2.0 Enhanced Mode unlocked** (4K 60Hz HDR / 10-bit) + BOE 43" color matrices on A11 MIU tables |
| **Google Apps & WebView** | 2020 system builds | **WebView 139** (`speed` AOT), Google-signed Play Store, YouTube, GMS, Gboard TV, Katniss, GoogleTTS, and HyperOS TV components |
| **Root CA Store** | Outdated 2020 certificates | **189 current root CAs** (Mozilla CA Bundle + AOSP 17 + valid A11 roots) in `/system` and `/tvconfig` |
| **Fonts & Controllers** | Legacy Roboto, basic A9 keylayouts | **Medeo v1.1.0** (`MedeoSans` + `MedeoMono`), **Noto 3D Emoji**, and **177 keylayouts + 21 IDC configs** (AOSP 17 + HyperOS TV) |

<details>
<summary><b>Technical details: NinoHome 4.1 languages, kernel modules & removed packages</b></summary>

<br />

- **NinoHome 4.1 automatic localization (11 languages):** Switches automatically with Android TV system settings: English, Russian, Ukrainian, French, German, Spanish, Italian, Polish, Turkish, Belarusian, and Kazakh.
- **Hardware 4K decoders:** Ships the original `hashKey_Merlin_RU.bin` in `/tvconfig/config/HASHKEY_SIGN/` so hardware AVC, HEVC, VP9 (4K60), AAC, and AC3 decoding work without crashes.
- **Active kernel modules:** `aes-ce-cipher.ko`, `ghash-ce.ko`, `sha1-ce.ko`, `crc32-arm64.ko`, plus BusyBox 1.37.0 in `/system/xbin` (67 applet links).
- **Removed bloat & daemons:** `updateservice` (OTA), `MiTVBiAnalytics`, `MiTVStat`, `MNetflixObserver`, `MiChannel`, `mitvplus`, `PlayAutoInstallConfig`, `Netflix`, `Primevideo`, `PlayGamesPano`, `VideosPano`, `Backdrop`, `GoogleFeedback`, `TVMusic`, `TVLauncher`, `TVRecommendations`, `TvHome` (PatchWall), `FloatingFrame`, `TvLock`, `BackgroundDetectionService`, `MiTVGallery`, `MiTVDream`, `TVManager`, `CalendarProvider`, `ContactsProvider`, `SecureElement`, `RetailDisplay`, `DeskClock`, `iorapd`, `perfetto`, `traced`, `incidentd`, `k2logcat`, `mtk_dynamic_swappiness`, duplicate `/vendor/etc/recovery.img` (33 MB).

</details>

## Screenshots

<table>
  <tr>
    <td width="50%">
      <img src="screenshots/01_about_android11.png" alt="Android 11 About Device" width="100%" /><br />
      <sub><b>System Info:</b> Android 11, Kernel 4.9.243+, Build RTT2.211214.001.1065</sub>
    </td>
    <td width="50%">
      <img src="screenshots/02_home_ninohome4.png" alt="NinoHome 4.1 Home Screen" width="100%" /><br />
      <sub><b>NinoHome 4.1:</b> Pinned apps, Continue Watching, and cross-service shelves</sub>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="screenshots/03_movies_filters.png" alt="Movies Tab with Service Filters" width="100%" /><br />
      <sub><b>Movies Tab:</b> Streaming service filter chips with deduplicated titles</sub>
    </td>
    <td width="50%">
      <img src="screenshots/04_home_apps_grid.png" alt="All Apps Grid Mode" width="100%" /><br />
      <sub><b>No-Recs Mode:</b> 6-column All Apps grid directly below Favorites</sub>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="screenshots/05_move_mode.png" alt="App Reordering Mode" width="100%" /><br />
      <sub><b>Move Mode (OLED Black):</b> Reordering pinned apps with D-pad arrows</sub>
    </td>
    <td width="50%">
      <img src="screenshots/06_themes_settings.png" alt="10 Themes in Settings" width="100%" /><br />
      <sub><b>Settings:</b> Theme selector in NinoHome 4.0</sub>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="screenshots/07_weather.png" alt="Weather Dashboard" width="100%" /><br />
      <sub><b>Weather:</b> Open-Meteo 24h temperature curve and 5-day forecast</sub>
    </td>
    <td width="50%">
      <img src="screenshots/08_screensaver.png" alt="NinoDream Screensaver" width="100%" /><br />
      <sub><b>NinoDream Screensaver:</b> 16 bundled 1080p daypart sceneries + online gallery</sub>
    </td>
  </tr>
</table>

## Installation

1. Format a USB flash drive as **FAT32** with an **MBR** partition table (32 GB or smaller recommended).
2. Copy `MiTVUpgrade_6886.bin` (`wipedata` when coming from Android 9, or `keepdata` when updating Android 11) to the root of the USB drive without renaming it.
3. **Unplug the TV from the wall outlet** and plug the USB drive into a TV USB port.
4. Find the physical button on the **bottom edge of the TV under the `MI` logo**, next to the white LED and IR receiver.
5. **Press and hold that button**, then plug the power cord back in without releasing it.
6. Keep holding until the blue **`Upgrading…`** progress screen appears, then release.
7. Wait **5–7 minutes** for flashing to complete. **Do not disconnect power during the update.**
8. After flashing finishes, **unplug the USB drive** and wait for boot (first boot after `wipedata` takes 3–5 minutes).
9. Magisk 31.1 installs automatically on first boot. If Magisk shows an "Additional Setup" / reboot dialog when opened, simply press **Cancel**.

To revert to Android 9 later, place a stock `MiTVUpgrade_6886.bin` on the root of a FAT32 drive and repeat the same button-hold sequence.

## Verify Checksums

Verify your downloaded image before copying it to USB:

```bash
# Linux / macOS
sha256sum MiTVUpgrade_6886.bin

# Windows (PowerShell)
Get-FileHash MiTVUpgrade_6886.bin -Algorithm SHA256
```

Full checksums are also stored in [`SHA256SUMS.txt`](SHA256SUMS.txt).

## Support

If this port is useful and you want to support further development:

| Network | Address |
| :--- | :--- |
| **Bitcoin (BTC)** | `bc1p9hw3zsg6aqqjct0zhtfn8vqga7kf2j0uk53njqgcdk29w76jv5fsxz5t96` |
| **Ethereum (ETH)** | `0x9a1E4DBa47b5936b6800d4Ed747f13F36446C872` |
| **Solana (SOL)** | `2uwejiVRqYUuVV6kkcRa1AFoaQwGfqb6CG1R93u9mXmj` |
| **Hyperliquid** | `0x9a1E4DBa47b5936b6800d4Ed747f13F36446C872` |
| **TON** | `UQAXKr-WhuKkPcy4P0SUe3golvYKPbPJxuCNvMvcwffrkgLc` |

## Credits & Upstream Components

- Base firmware: Xiaomi `machuca 1065` (Android TV 11, Linux `4.9.243+`)
- Root framework: [Magisk](https://github.com/topjohnwu/Magisk) 31.1
- Typography & emoji: Medeo v1.1.0, Google Noto 3D Emoji
- Weather & screensaver feeds: [Open-Meteo](https://open-meteo.com/), [Wikimedia Commons](https://commons.wikimedia.org/)
- Shell utilities: Alpine BusyBox 1.37.0 (static `armv7`)

