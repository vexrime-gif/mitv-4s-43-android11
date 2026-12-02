<div align="center">

# Xiaomi Mi TV 4S 43" — Android 11 Port

**Custom Android 11 (`machuca 1065`) firmware port with Magisk 31.1 & NinoHome 4.0**  
for **Xiaomi Mi TV 4S 43" Russia (`L43M5-5ARUM` / `nino` / MStar M7322)**

<p>
  <img src="https://img.shields.io/badge/Android-11%20(API%2030)-3DDC84?style=for-the-badge&logo=android&logoColor=white" alt="Android 11" />
  <img src="https://img.shields.io/badge/Kernel-4.9.243+-FCC624?style=for-the-badge&logo=linux&logoColor=black" alt="Linux 4.9.243+" />
  <img src="https://img.shields.io/badge/Root-Magisk%2031.1-00AF9C?style=for-the-badge" alt="Magisk 31.1" />
  <img src="https://img.shields.io/badge/Launcher-NinoHome%204.0-7AA2F7?style=for-the-badge" alt="NinoHome 4.0" />
  <img src="https://img.shields.io/badge/Bootloader-MBOOT%20Untouched-2EA043?style=for-the-badge" alt="MBOOT Untouched" />
</p>

**English** · [**🇷🇺 Русская версия (README.ru.md)**](README.ru.md)

</div>

---

> [!IMPORTANT]
> **Bootloader safety:** Neither `MBOOT` nor `mmcblk0boot0` is modified or flashed by this package. Your original bootloader stays intact, so you can always safely roll back to stock Android 9 via USB at any time. All flashing is done at your own risk.

---

## Downloads

Choose **one** of the two releases below. Both packages already use the exact required USB filename (`MiTVUpgrade_6886.bin`) — no renaming needed:

| Release | When to use | Size | SHA-256 | Download |
| :--- | :--- | :---: | :--- | :---: |
| **`wipedata`** *(Clean Install)* | **Required when upgrading from stock Android 9.** Wipes `/data` cleanly. | 1.71 GiB | `895d7ac3251281ff23a77ebad9a54c27d17fe4133f78f59856ec1a981b8c1aab` | [**Download `wipedata`**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.0-wipedata) |
| **`keepdata`** *(Update)* | For updating over an existing Android 11 port while keeping your apps & settings. | 1.71 GiB | `40487ffddf312116b0c1d1320aa536ce41c4801a8d4c60f64c15d9b5234e2c83` | [**Download `keepdata`**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.0-keepdata) |

---

## Tested Hardware

| Parameter | Value |
| :--- | :--- |
| **TV Model** | Xiaomi Mi TV 4S 43" Russia (`L43M5-5ARUM`, SKU `ELA4528RU`) |
| **Codename / Board** | `nino` (`MiTV-MSSP1`), mainboard `MST148B_10ANQHT_18115` (`V57Y`, profile `V57Y_28`) |
| **Display Panel** | BOE 43" 4K UHD 3840×2160 (`UD_VB1_8LANE_BOE_H10_43.ini`) — CSOT 43" (`pq_F1A`) & other `V57Y` panel profiles are also included |
| **SoC / GPU / RAM** | MStar / MediaTek **M7322** (4× ARMv8 Cortex-A55), Mali-470 MP3, 2 GB RAM, MT7668 Wi-Fi/BT |

---

## Stock Android 9 vs. Android 11 Port

| Feature | Stock Android 9 (`nino 4768`) | Android 11 Port (`machuca 1065`) |
| :--- | :--- | :--- |
| **OS & Linux Kernel** | Android 9 (API 28) · Linux `4.9.118` | **Android 11 (API 30) · Linux `4.9.243+`** |
| **Root Access** | None | **Built-in Magisk 31.1** (SAR ramdisk, untouched stock kernel) |
| **Hardware Crypto (ARMv8 CE)** | Software CPU crypto only | **4 active ARMv8 CE kernel modules** (`aes-ce-cipher`, `ghash-ce`, `sha1-ce`, `crc32-arm64`) — accelerates VPN & HTTPS |
| **Launcher** | Heavy PatchWall + ad-filled Google TV | **NinoHome 4.0** (`priv-app` + Cortex-A55 `speed` AOT): Medeo UI, 10 themes, smart deduplicated recommendations, service filters, smooth app move mode, weather & 1080p screensaver |
| **Debloat & Free RAM** | 40+ telemetry, ad & background services (`TVManager`, `MiTVGallery`, `PatchWall`, etc.) | **40+ bloat packages & daemons removed** (~415 MB RAM freed, >250 MB storage reclaimed) + system `hosts` ad/telemetry blocker |
| **4K Video & Smoothness** | 4K frame drops & memory stalls | **Mali-470 locked at 600 MHz**, ZRAM 900 MB LZ4 (`swappiness=60`, `page-cluster=0`), SurfaceFlinger tuning, `hashKey_Merlin_RU.bin` HW decoders (4K60 VP9/HEVC/AVC), stable `cubic` + `pfifo_fast` Wi-Fi stack |
| **Display & HDMI 2.0** | HDMI Enhanced Mode hidden | **HDMI 2.0 Enhanced Mode unlocked** (4K 60Hz HDR / 10-bit) + BOE 43" color matrices on stable A11 MIU tables |
| **System Apps & WebView** | Outdated 2020 apps | **WebView 139** (`speed` AOT), updated Google-signed Play Store, YouTube, GMS, Gboard TV, Katniss, GoogleTTS + HyperOS TV components |
| **Root CA Certificates** | Outdated 2020 CA store | **189 up-to-date CA root certificates** (Mozilla CA Bundle + AOSP 17 + valid A11 roots) in `/system` & `/tvconfig` |
| **Typography & Peripherals** | Legacy Roboto, basic A9 keylayouts | **Medeo v1.1.0** (`MedeoSans` + `MedeoMono`) + **Noto 3D Emoji** + **177 gamepad keylayouts & 21 IDC configs** (AOSP 17 + HyperOS TV) |

---

## Screenshots

<table>
  <tr>
    <td width="50%">
      <img src="screenshots/01_about_android11.png" alt="Android 11 About Device" width="100%" /><br />
      <sub><b>System Info:</b> Android 11, Kernel 4.9.243+, Build RTT2.211214.001.1065</sub>
    </td>
    <td width="50%">
      <img src="screenshots/02_home_ninohome4.png" alt="NinoHome 4.0 Home Screen" width="100%" /><br />
      <sub><b>NinoHome 4.0:</b> Clean TV UI, Continue Watching & smart cross-service shelves</sub>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="screenshots/03_movies_filters.png" alt="Movies Tab with Service Filters" width="100%" /><br />
      <sub><b>Movies Tab:</b> Pinned streaming service filter chips & deduplicated rows</sub>
    </td>
    <td width="50%">
      <img src="screenshots/04_home_apps_grid.png" alt="All Apps Grid Mode" width="100%" /><br />
      <sub><b>No-Recs Mode:</b> Clean 6-column All Apps grid right below Favorites</sub>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="screenshots/05_move_mode.png" alt="App Reordering Mode" width="100%" /><br />
      <sub><b>App Move Mode (OLED Black):</b> Lifted tile with clean reordering arrows</sub>
    </td>
    <td width="50%">
      <img src="screenshots/06_themes_settings.png" alt="10 Themes in Settings" width="100%" /><br />
      <sub><b>Themes:</b> 10 refined color themes (Nino, HyperOS, Apple Glass, OLED Black, etc.)</sub>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="screenshots/07_weather.png" alt="Weather Dashboard" width="100%" /><br />
      <sub><b>Live Weather:</b> Open-Meteo 24h temperature spline & 5-day forecast</sub>
    </td>
    <td width="50%">
      <img src="screenshots/08_screensaver.png" alt="NinoDream Screensaver" width="100%" /><br />
      <sub><b>NinoDream Screensaver:</b> 16 bundled 1080p daypart sceneries + online gallery</sub>
    </td>
  </tr>
</table>

---

## Installation Guide (USB Flashing)

1. Format a USB flash drive as **FAT32** (MBR partition table, recommended ≤ 32 GB).
2. Copy the downloaded **`MiTVUpgrade_6886.bin`** (`wipedata` for first install from Android 9, or `keepdata` for updating Android 11) to the **root** of the USB drive. Do not rename the file.
3. **Unplug the TV completely from the power outlet** and insert the USB flash drive into the TV's USB port.
4. Locate the physical button on the **bottom edge of the TV right underneath the `MI` logo** (next to the white LED / IR receiver).
5. **Press and hold that button**, and while keeping it held down, **plug the TV power cord back into the outlet**.
6. Keep holding the button until the blue **`Upgrading…`** progress screen appears — then release the button.
7. Wait for the update to finish (typically **5–7 minutes**). **Do not unplug the TV during flashing!**
8. Once the update completes, **unplug the USB flash drive** and wait for first boot (first boot after `wipedata` takes ~3–5 minutes).

### Rolling Back to Stock Android 9

Because `MBOOT` is never modified, rolling back is completely safe: copy a stock Android 9 `MiTVUpgrade_6886.bin` to the root of a FAT32 USB drive and flash it using the exact same button-hold procedure above.
