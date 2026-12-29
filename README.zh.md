<div align="center">

<a id="top"></a>

# Xiaomi Mi TV 4S 43″ · Android 11

**`v1.7.5`** · `machuca 1065` · Linux `4.9.243+` · Magisk `31.1` · NinoHome `4.6.0` · `L43M5-5ARUM` (`nino`)

<p>
  <a href="https://github.com/vexrime-gif/mitv-4s-43-android11/releases"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/downloads/vexrime-gif/mitv-4s-43-android11/total?style=flat-square&label=v1.7.5%20%E4%B8%8B%E8%BD%BD&labelColor=1F242C&color=2563EB" /><img alt="v1.7.5 下载" src="https://img.shields.io/github/downloads/vexrime-gif/mitv-4s-43-android11/total?style=flat-square&label=v1.7.5%20%E4%B8%8B%E8%BD%BD&labelColor=E5E7EB&color=2563EB" /></picture></a>
  <a href="#inside"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Android-11%20(API%2030)-16A34A?style=flat-square&labelColor=1F242C" /><img alt="Android 11" src="https://img.shields.io/badge/Android-11%20(API%2030)-16A34A?style=flat-square&labelColor=E5E7EB" /></picture></a>
  <a href="#inside"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Magisk-31.1-0D9488?style=flat-square&labelColor=1F242C" /><img alt="Magisk 31.1" src="https://img.shields.io/badge/Magisk-31.1-0D9488?style=flat-square&labelColor=E5E7EB" /></picture></a>
  <a href="#gallery"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/NinoHome-4.6.0-7C3AED?style=flat-square&labelColor=1F242C" /><img alt="NinoHome 4.6.0" src="https://img.shields.io/badge/NinoHome-4.6.0-7C3AED?style=flat-square&labelColor=E5E7EB" /></picture></a>
</p>

<p>
  <a href="#downloads">下载</a> ·
  <a href="#inside">系统特性</a> ·
  <a href="#gallery">截图</a> ·
  <a href="#installation">刷机步骤</a> ·
  <a href="#checksums">SHA-256</a> ·
  <a href="#faq">FAQ</a> ·
  <a href="#support">支持</a>
  &nbsp;&nbsp;|&nbsp;&nbsp;
  <a href="README.md">RU</a> · <a href="README.en.md">EN</a> · <b>ZH</b> · <a href="README.fi.md">FI</a>
</p>

<img src="screenshots/02_home_ninohome4.png" alt="Xiaomi Mi TV 4S 43 NinoHome" width="100%" />

</div>

| ~415 MB 可用内存 | 4K60 HDR · HDMI 2.0 | 精简 40+ 冗余服务 | 不修改 MBOOT |
| :---: | :---: | :---: | :---: |
| 释放 >250 MB 系统空间 | 硬件解码与 10-bit | 无广告与遥测 | 随时可回退 Android 9 |

---

<a id="downloads"></a>

## 下载 · v1.7.5

两个版本均包含 `MiTVUpgrade_6886.bin`，适用于 **Xiaomi Mi TV 4S 43″ 俄版 (`L43M5-5ARUM` / `nino`)**。请勿刷入无 `M` 后缀的 `L43M5-5ARU` 或其他主板。

| 版本 | 适用场景 | 大小 | 下载 |
| :--- | :--- | :---: | :---: |
| **`wipedata`** | 从 Android 9 升级或全新安装（**清空 `/data`**） | 1.87 GiB | [**v1.7.5-wipedata**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.5-wipedata) |
| **`keepdata`** | 升级现有 Android 11 移植版（保留应用与设置） | 1.86 GiB | [**v1.7.5-keepdata**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.5-keepdata) |

[刷机前校验脚本](./tools/check_update.py) · [v1.7.5 详细更新日志](./releases/v1.7.5.md) · [SHA-256 校验值](#checksums)

### v1.7.5 更新内容

- **NinoHome 4.6.0** — 搜索支持应用名与包名组合且精确匹配置顶，关闭搜索自动恢复焦点，记住上次选择的 HDMI/TV 输入源，更新列表时复用未变更应用缓存，同步 11 种语言的 180 条文案。
- **TLS 根证书** — Android 与 `tvconfig` 共用 124 个最新根证书（Mozilla 2026-12-03 + AOSP 17 QPR2）。
- **字体与时区** — 新增 1,067 个 Noto Sans Symbols 2 字符与三款 Medeo Mono 字重，内置 Noto 3D Emoji 3.054，Android 与 ICU 同步升级至 `2026f` 时区数据（597 个时区）。
- **系统** — 开机保留自定义动画速度，仅在 `/data` 可用空间低于 384 MiB 时自动清理缓存，修复 `3rd_rw`、`factory_a` 与 `tvservice` 文件系统元数据，恢复 Oasis SELinux 标签。

---

<a id="inside"></a>

## 系统特性 · Android 9 对比 Android 11

| 项目 | 官方 Android 9 (`nino 4768`) | Android 11 移植版 (`v1.7.5`) |
| :--- | :--- | :--- |
| **系统与内核** | Android 9 (API 28), Linux `4.9.118` | **Android 11 (API 30), Linux `4.9.243+`** (`machuca 1065`) |
| **Root 与工具** | 无 | **Magisk 31.1**（SAR ramdisk，未改动内核二进制）+ **Oasis 1.1.0** + BusyBox 1.37.0 |
| **硬件加密** | 仅 CPU 软件计算 | **4 个 ARMv8 CE 模块**（`aes-ce-cipher`、`ghash-ce`、`sha1-ce`、`crc32-arm64`） |
| **桌面** | PatchWall + Google TV 广告 | **NinoHome 4.6.0**（`priv-app`）：11 种语言、20 套主题、影视源筛选、Open-Meteo 天气、1080p 屏保 |
| **内存与精简** | 40+ 小米/Google 后台服务 | **移除 40+ 冗余包与守护进程**（约 415 MB 可用内存）+ 系统级 `hosts` 去广告 |
| **4K 与图形** | 4K 播放掉帧 | **Mali-470 锁定 600 MHz**、900 MB LZ4 ZRAM、`hashKey_Merlin_RU.bin`（4K60 VP9/HEVC/AVC）、`cubic` + `pfifo_fast` Wi-Fi |
| **显示与 HDMI** | 隐藏 HDMI 增强模式 | **解锁 HDMI 2.0 增强模式**（4K 60Hz HDR / 10-bit），支持 BOE 43″ 与 CSOT 43″ (`V57Y`) 面板 |
| **Google 与 WebView** | 2020 年旧版组件 | **WebView 141** + `TrichromeLibrary 141`（Mali-470 ES2 回退）、Play 商店、YouTube、GMS、Gboard TV |
| **证书、字体与输入** | 2020 年根证书、旧版 Roboto | **124 个根证书**、**tzdata 2026f**、**Medeo 1.1.0**、**Noto 3D Emoji**、**177 个 keylayout + 21 个 IDC 配置** |

<details>
<summary><b>已移除服务 (40+) 与已验证硬件</b></summary>

<br />

**已移除包与守护进程：**
- **OTA、遥测与日志：** `updateservice`、`MiTVBiAnalytics`、`MiTVStat`、`MNetflixObserver`、`GoogleFeedback`、`BackgroundDetectionService`、`k2logcat`。
- **小米桌面与服务：** `TvHome` (PatchWall)、`TVLauncher`、`TVRecommendations`、`MiChannel`、`mitvplus`、`MiTVGallery`、`MiTVDream`、`TVManager`、`TVMusic`、`FloatingFrame`、`TvLock`。
- **预装与推广：** `PlayAutoInstallConfig`、`Netflix`、`Primevideo`、`PlayGamesPano`、`VideosPano`、`Backdrop`、`RetailDisplay`。
- **冗余进程与重复文件：** `CalendarProvider`、`ContactsProvider`、`SecureElement`、`DeskClock`、`iorapd`、`perfetto`、`traced`、`incidentd`、`mtk_dynamic_swappiness`，移除重复的 `/vendor/etc/recovery.img`（释放 33 MB）。

**已验证硬件：**
- **型号：** Xiaomi Mi TV 4S 43″ Russia（`L43M5-5ARUM`，SKU `ELA4528RU`）
- **主板：** `nino`（`MiTV-MSSP1`），`MST148B_10ANQHT_18115`（`V57Y`，配置 `V57Y_28`）
- **面板：** BOE 43″ 4K UHD（`UD_VB1_8LANE_BOE_H10_43.ini`）；同时包含 CSOT 43″（`pq_F1A`）及其他 `V57Y` 面板配置
- **芯片与无线：** MStar / MediaTek **M7322**（4× Cortex-A55），Mali-470 MP3，2 GB RAM，MT7668 Wi-Fi/蓝牙

</details>

---

<a id="gallery"></a>

## 截图

<table>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/01_about_android11.png" alt="Android 11 系统信息" width="100%" /><br />
      <sub><b>系统信息</b> — Android 11 · 内核 4.9.243+ · <code>RTT2.211214.001.1065</code></sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/02_home_ninohome4.png" alt="NinoHome 主页" width="100%" /><br />
      <sub><b>主页</b> — 常用应用与推荐内容</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/03_movies_filters.png" alt="影视筛选" width="100%" /><br />
      <sub><b>影视</b> — 按来源筛选并自动去重</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/04_home_apps_grid.png" alt="应用网格" width="100%" /><br />
      <sub><b>应用</b> — 搜索、APK 安装与 8 列网格</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/05_move_mode.png" alt="应用排序" width="100%" /><br />
      <sub><b>排序模式</b> — 使用遥控器调整顺序</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/06_themes_settings.png" alt="主题设置" width="100%" /><br />
      <sub><b>外观</b> — 20 套主题，当前为 Swiss Night</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/07_weather.png" alt="天气" width="100%" /><br />
      <sub><b>天气</b> — 逐小时预报与降水（Open-Meteo）</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/08_screensaver.png" alt="NinoDream 屏保" width="100%" /><br />
      <sub><b>NinoDream</b> — 风景背景时钟与天气</sub>
    </td>
  </tr>
</table>

---

<a id="installation"></a>

## 刷机步骤

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontFamily": "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif", "fontSize": "13px", "lineColor": "#484F58", "edgeLabelBackground": "#0D1117", "textColor": "#C9D1D9"}, "flowchart": {"curve": "basis", "nodeSpacing": 28, "rankSpacing": 44, "padding": 14}}}%%
flowchart LR
    A9("<b>Android 9</b><br/>nino 4768"):::muted --> WIPE(["<b>wipedata</b><br/>清空 /data"]):::blue
    A11("<b>Android 11</b><br/>当前移植版"):::muted --> KEEP(["<b>keepdata</b><br/>保留 /data"]):::indigo
    WIPE --> FLASH("<b>USB FAT32 MBR</b><br/>MiTVUpgrade_6886.bin<br/>按住 MI 键通电"):::hub
    KEEP --> FLASH
    FLASH --> SYS("<b>Android 11 v1.7.5</b><br/>Magisk 31.1 · NinoHome 4.6.0"):::green
    FLASH -.->|"不改动 MBOOT"| SAFE(["<b>回退 Android 9</b><br/>随时可恢复"]):::teal

    classDef muted fill:#161B22,stroke:#30363D,stroke-width:1.5px,color:#E6EDF3
    classDef blue fill:#0B2545,stroke:#0A84FF,stroke-width:1.5px,color:#FFFFFF
    classDef indigo fill:#1D1B4B,stroke:#6366F1,stroke-width:1.5px,color:#FFFFFF
    classDef hub fill:#1C2128,stroke:#8B949E,stroke-width:1.5px,color:#F0F6FC
    classDef green fill:#0B2E1E,stroke:#30D158,stroke-width:2px,color:#FFFFFF
    classDef teal fill:#0B2929,stroke:#2DD4BF,stroke-width:1.5px,stroke-dasharray:4 3,color:#E6EDF3
```

1. 将 U 盘（建议 ≤32 GB）格式化为 **FAT32**（**MBR** 分区表），把 `MiTVUpgrade_6886.bin` 复制到根目录且不要改名。
2. 核对下方 SHA-256 校验值。
3. 拔掉电视电源，将 U 盘插入电视 USB 口。
4. 按住电视底部 **MI** 标志正下方的实体按键，保持按住并重新插上电源。
5. 屏幕出现蓝色 `Upgrading…` 界面后松开按键。刷机耗时 **5–7 分钟**，期间切勿断电。
6. 刷机完成后拔出 U 盘等待开机（`wipedata` 首次开机需 **3–5 分钟**）。
7. 若 Magisk 提示“额外设置”并要求重启，点击 **取消 (Cancel)**。

刷机脚本不写入 `MBOOT`、`MBOOTB` 和 `mmcblk0boot0`，原厂引导保持完整。刷机风险自负。

---

<a id="checksums"></a>

## SHA-256 校验值

**v1.7.5** 官方校验值（同步保存在 [`SHA256SUMS.txt`](SHA256SUMS.txt)）：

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

# 自动校验镜像（附加 --device 可通过 ADB 只读检查分区与 eMMC）
python tools/check_update.py MiTVUpgrade_6886.bin --expect keepdata
```

---

<a id="faq"></a>

## FAQ

<details>
<summary><b>如何回退到官方 Android 9？</b></summary>

<br />

由于未修改 `MBOOT`，回退方式完全相同：将对应型号的官方 `MiTVUpgrade_6886.bin` 放入 FAT32 (MBR) U 盘根目录，断电插入 U 盘，按住 MI 标志下方按键通电直至出现 `Upgrading…`。

</details>

<details>
<summary><b>Magisk 弹出“额外设置”怎么办？</b></summary>

<br />

选择 **取消 (Cancel)**。Magisk 31.1 已集成在 SAR ramdisk 中，无需修补内核即可工作。

</details>

<details>
<summary><b>是否支持 CSOT 及其他 V57Y 面板？</b></summary>

<br />

支持。固件已在 BOE 43″（`UD_VB1_8LANE_BOE_H10_43.ini`）上验证，并包含 CSOT 43″（`pq_F1A`）和其他 `V57Y` 面板配置。

</details>

---

<a id="support"></a>

## 组件与支持

- **底包：** Xiaomi `machuca 1065`（Android TV 11，Linux `4.9.243+`）
- **Root 与工具：** [Magisk](https://github.com/topjohnwu/Magisk) 31.1 · Oasis 1.1.0 · Alpine BusyBox 1.37.0（`armv7`）
- **字体与数据源：** Medeo 1.1.0 · Noto 3D Emoji · Noto Sans Symbols 2 · [Open-Meteo](https://open-meteo.com/) · [Wikimedia Commons](https://commons.wikimedia.org/)

| 网络 | 地址 |
| :--- | :--- |
| **Bitcoin (BTC)** | `bc1p9hw3zsg6aqqjct0zhtfn8vqga7kf2j0uk53njqgcdk29w76jv5fsxz5t96` |
| **Ethereum (ETH)** | `0x9a1E4DBa47b5936b6800d4Ed747f13F36446C872` |
| **Solana (SOL)** | `2uwejiVRqYUuVV6kkcRa1AFoaQwGfqb6CG1R93u9mXmj` |
| **Hyperliquid** | `0x9a1E4DBa47b5936b6800d4Ed747f13F36446C872` |
| **TON** | `UQAXKr-WhuKkPcy4P0SUe3golvYKPbPJxuCNvMvcwffrkgLc` |

<div align="center">
  <sub>Xiaomi Mi TV 4S 43″ (<code>nino</code>) · <a href="#top">返回顶部</a></sub>
</div>
