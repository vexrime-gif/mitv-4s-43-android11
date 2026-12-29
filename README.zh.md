<div align="center">

<a id="top"></a>

# 小米电视 4S 43" · Android 11

**`machuca 1065`** · Magisk 31.1 · NinoHome 4.5.1 · Xiaomi Mi TV 4S 43" Russia（`L43M5-5ARUM` / `nino`）

<p>
  <a href="https://github.com/vexrime-gif/mitv-4s-43-android11/releases"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/downloads/vexrime-gif/mitv-4s-43-android11/total?style=for-the-badge&label=v1.7.3-perf%20%E4%B8%8B%E8%BD%BD%E9%87%8F&labelColor=24292F&color=0066CC&logo=github&logoColor=FFFFFF" /><img alt="v1.7.3-perf 下载量" src="https://img.shields.io/github/downloads/vexrime-gif/mitv-4s-43-android11/total?style=for-the-badge&label=v1.7.3-perf%20%E4%B8%8B%E8%BD%BD%E9%87%8F&labelColor=1D1D1F&color=0066CC&logo=github&logoColor=FFFFFF" /></picture></a>
  <a href="#comparison"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Android-11%20(API%2030)-15803D?style=for-the-badge&labelColor=24292F&logo=android&logoColor=4ADE80" /><img alt="Android 11" src="https://img.shields.io/badge/Android-11%20(API%2030)-15803D?style=for-the-badge&labelColor=1D1D1F&logo=android&logoColor=4ADE80" /></picture></a>
  <a href="#comparison"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/%E5%86%85%E6%A0%B8-4.9.243%2B-4338CA?style=for-the-badge&labelColor=24292F&logo=linux&logoColor=A5B4FC" /><img alt="Linux 4.9.243+" src="https://img.shields.io/badge/%E5%86%85%E6%A0%B8-4.9.243%2B-4338CA?style=for-the-badge&labelColor=1D1D1F&logo=linux&logoColor=A5B4FC" /></picture></a>
  <a href="#downloads"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Magisk-31.1-0F766E?style=for-the-badge&labelColor=24292F" /><img alt="Magisk 31.1" src="https://img.shields.io/badge/Magisk-31.1-0F766E?style=for-the-badge&labelColor=1D1D1F" /></picture></a>
  <a href="#gallery"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/NinoHome-4.4.0-6D28D9?style=for-the-badge&labelColor=24292F" /><img alt="NinoHome 4.4.0" src="https://img.shields.io/badge/NinoHome-4.4.0-6D28D9?style=for-the-badge&labelColor=1D1D1F" /></picture></a>
</p>

<p>
  <a href="#downloads"><kbd> 下载 </kbd></a>
  <a href="#changes"><kbd> 变更 </kbd></a>
  <a href="#architecture"><kbd> 升级流程 </kbd></a>
  <a href="#comparison"><kbd> A9 与 A11 </kbd></a>
  <a href="#gallery"><kbd> 图库 </kbd></a>
  <a href="#specs"><kbd> 硬件 </kbd></a>
  <a href="#installation"><kbd> 安装 </kbd></a>
  <a href="#checksums"><kbd> SHA-256 </kbd></a>
  <a href="#faq"><kbd> FAQ </kbd></a>
  <a href="#support"><kbd> 支持 </kbd></a>
  ·  
  <a href="README.md">RU</a> / <a href="README.en.md">EN</a> / <b>ZH</b> / <a href="README.fi.md">FI</a>
</p>

<img src="screenshots/02_home_ninohome4.png" alt="Xiaomi Mi TV 4S 43 上的 NinoHome 4.4.0" width="100%" />

</div>

| 释放约 415 MB 内存 | 4K60 HDR 与 HDMI 2.0 | 移除 40+ 项服务 | MBOOT 未改动[^1] |
| :---: | :---: | :---: | :---: |
| 系统分区释放 >250 MB | 硬件解码与 10-bit | 无遥测与广告 | 随时回退 Android 9 |

> [!IMPORTANT]
> **引导程序安全。** 本固件不会修改或刷写 `MBOOT` 和 `mmcblk0boot0`。电视的原厂引导程序保持完全不变。恢复前请先为准确型号选择正确的 USB 镜像。所有操作风险自负。

---

<a id="downloads"></a>

## 下载固件

### v1.7.5 · 预发布版

> [!WARNING]
> **仅适用于 L43M5-5ARUM（nino）。** 尚未在电视上完成 v1.7.5 整包刷机测试。安装前请备份重要数据。

| 当前系统或安装方式 | v1.7.5 固件包 | 数据处理方式 |
| :--- | :--- | :--- |
| 已安装本项目的 Android 11 移植版 | [**keepdata**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.5-keepdata) | 保留应用、账号和设置 |
| Android 9 或全新安装 | [**wipedata**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.5-wipedata) | **清空 `/data` 分区中的所有数据** |

[仅下载启动器 · APK](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/download/v1.7.5-keepdata/NinoHome-4.6.0.apk) · [校验固件包](./tools/check_update.py) · [更新说明与测试结果](./releases/v1.7.5.md) · [v1.7.5 SHA-256 校验值](./releases/v1.7.5-SHA256SUMS.txt)

- **NinoHome 4.6.0** 优先显示完全匹配的结果，退出搜索时将焦点移回搜索按钮，并记住上次选择的信号源。刷新应用列表时会复用未变更的应用信息，减少重复加载。
- **证书。** Android 和 `tvconfig` 使用相同的根证书集，数量从 189 个调整为 124 个，来源为 Mozilla 2026 年 12 月 3 日的证书包和 AOSP 17 QPR2。
- **字体。** 新增 1,067 个符号和三种 Medeo Mono 字体样式。在电脑上测试了 3,972 个 Unicode 18 表情符号序列。
- **系统。** 启动时保留自定义动画设置，仅在存储空间不足时清理缓存。修复了 `3rd_rw`、`factory_a` 和 `tvservice` 三个分区镜像的文件系统元数据。
- Android 和 ICU 已同步至 2026f 版时区数据，保留了全部 597 个时区标识符。

### v1.7.3-perf · 稳定版

两个 Release 均包含 `MiTVUpgrade_6886.bin`。写入 U 盘前，请在 [校验 SHA-256](#checksums) 中核对哈希。

| 版本 | 适用场景 | 大小 | Release |
| :--- | :--- | :---: | :---: |
| **`wipedata`** | **从 Android 9 升级时必选。** 会完全清空 `/data`，进行全新安装。[^2] | 1.87 GiB | [<picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/%E4%B8%8B%E8%BD%BD-v1.7.3-perf%20wipedata-0066CC?style=for-the-badge&labelColor=24292F&logo=github&logoColor=FFFFFF" /><img alt="下载 v1.7.3-perf wipedata" src="https://img.shields.io/badge/%E4%B8%8B%E8%BD%BD-v1.7.3-perf%20wipedata-0066CC?style=for-the-badge&labelColor=1D1D1F&logo=github&logoColor=FFFFFF" /></picture>](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.3-perf-wipedata) |
| **`keepdata`** | **更新已安装的 Android 11 移植版。** 保留应用、账号和设置。 | 1.86 GiB | [<picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/%E4%B8%8B%E8%BD%BD-v1.7.3-perf%20keepdata-4338CA?style=for-the-badge&labelColor=24292F&logo=github&logoColor=FFFFFF" /><img alt="下载 v1.7.3-perf keepdata" src="https://img.shields.io/badge/%E4%B8%8B%E8%BD%BD-v1.7.3-perf%20keepdata-4338CA?style=for-the-badge&labelColor=1D1D1F&logo=github&logoColor=FFFFFF" /></picture>](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.3-perf-keepdata) |

---

<a id="changes"></a>

## 包含内容 · v1.7.3-perf

| 方面 | 内容 |
| :--- | :--- |
| **系统** | Android 11（`machuca 1065`）、Magisk 31.1、NinoHome 4.5.1；移除广告和 40+ 项小米/Google 服务。 |
| **Oasis** | 系统管理器 Oasis 1.1.0：内存、缓存、进程、应用与自启动；瑞士排版，默认深色主题，两个横幅。 |
| **WebView** | `141.0.7390.122` + `TrichromeLibrary` 141：ES2 回退，Mali-470 可硬件渲染；158/160 需要 GLES3。 |
| **字体** | `/product/fonts` 中的 Noto Color Emoji 3.054，修复的 `fonts.xml`，Medeo 1.1.0。 |
| **主题** | 12 套主题：浅色、深色、纯 OLED、瑞士网格、单色与包豪斯；屏幕上的壁纸署名已移除；应用横幅保持矩形。 |
| **时间** | tzdata `2025c`（597 个时区），默认时区 `Europe/Moscow`；所选时区会保留，切换时区后桌面时钟立即更新。 |
| **性能** | 更积极的 `interactive`、0.5× 动画，开机立即应用设置并清理缓存；启动后 NinoHome：1.85% 掉帧，p50 5 ms。 |
| **安装** | 写入前 `wdt_enable 0`；`MBOOT`、`MBOOTB` 和 `mmcblk0boot0` 不会被写入。 |
| **兼容性** | 43″ nino；5ARU/55″ 随测试推进。 |

---

<a id="architecture"></a>

## 升级与回退流程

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
    A9("<b>原厂 Android 9</b><br/>nino 4768"):::muted
    A11("<b>Android 11 移植版</b><br/>当前版本"):::muted

    WIPE(["<b>wipedata</b><br/>全新安装 · 清空 /data"]):::blue
    KEEP(["<b>keepdata</b><br/>原地更新 · 保留 /data"]):::indigo

    FLASH("<b>U 盘刷机 · FAT32 MBR</b><br/>MiTVUpgrade_6886.bin<br/>按住 MI 键 + 通电"):::hub

    SYS("<b>Android 11 · machuca 1065</b><br/>Magisk 31.1 · NinoHome 4.5.1"):::green
    SAFE(["<b>MBOOT 未改动</b><br/>可随时回退原厂 A9"]):::teal

    A9 --> WIPE
    A11 --> KEEP
    WIPE --> FLASH
    KEEP --> FLASH
    FLASH --> SYS
    FLASH -.->|"不涉及引导程序"| SAFE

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

## Android 9 与 Android 11 对比

| 项目 | 原厂 Android 9（`nino 4768`） | Android 11 移植版（`machuca 1065`） |
| :--- | :--- | :--- |
| **系统与内核** | Android 9（API 28），Linux `4.9.118` | **Android 11（API 30），Linux `4.9.243+`** |
| **Root** | 无 | **Magisk 31.1** 位于 SAR ramdisk（未修改内核二进制） |
| **硬件加密** | 仅由 CPU 软件实现 | **4 个 ARMv8 CE 模块**（`aes-ce-cipher`、`ghash-ce`、`sha1-ce`、`crc32-arm64`）加速 VPN 与 HTTPS |
| **启动器** | 臃肿的 PatchWall + 带广告的 Google TV | **NinoHome 4.5.1**（`priv-app`）：自动跟随系统语言（11 种语言）、12 种主题、推荐去重、影院筛选、遥控器排序应用、Open-Meteo 天气、1080p 屏保 |
| **预装与内存** | 40+ 个广告与后台服务（`TVManager`、`MiTVGallery`、`PatchWall` 等） | **移除 40+ 个应用包与守护进程**（约 415 MB 可用内存，系统分区节省 >250 MB）+ 系统级 `hosts` 广告拦截 |
| **4K 视频与调优** | 4K 下掉帧、内存不足 | **Mali-470 锁定 600 MHz**，ZRAM 900 MB LZ4（`swappiness=60`、`page-cluster=0`），SurfaceFlinger 调优，`hashKey_Merlin_RU.bin` 密钥（4K60 VP9/HEVC/AVC），Wi-Fi 拥塞控制 `cubic` + `pfifo_fast` |
| **屏幕与 HDMI 2.0** | HDMI 增强模式被隐藏 | **解锁 HDMI 2.0 增强模式**（4K 60Hz HDR / 10-bit）+ 基于 A11 MIU 表的 BOE 43" 色彩矩阵 |
| **Google 与 WebView** | 2020 年版本 | **WebView 141** + **TrichromeLibrary 141**、Google 签名的 Play Store、YouTube、GMS、Gboard TV、Katniss、GoogleTTS 及 HyperOS TV 组件 |
| **HTTPS 证书** | 过时的 2020 年证书库 | **189 个有效根 CA**（Mozilla CA Bundle + AOSP 17 + A11 有效根证书），位于 `/system` 和 `/tvconfig` |
| **字体与手柄** | 旧版 Roboto，基础 A9 配置 | **Medeo v1.1.0**（`MedeoSans` + `MedeoMono`）、**Noto 3D Emoji**、**177 个 `keylayout` 和 21 个 `idc` 配置**（AOSP 17 + HyperOS TV） |

<details>
<summary><b>技术细节 — 内核调优、语言、解码器与移除列表</b></summary>

<br />

**新增与变更：**
- **Root：** Magisk 31.1 位于 SAR ramdisk，未修改内核二进制。
- **加密：** 4 个 ARMv8 CE 模块（`aes-ce-cipher`、`ghash-ce`、`sha1-ce`、`crc32-arm64`），加速 VPN 与 HTTPS。
- **启动器：** NinoHome 4.5.1（`priv-app`）——11 种语言、12 种主题、推荐去重、影院筛选、遥控器排序、Open-Meteo 天气、1080p 屏保。
- **内存与 GPU：** Mali-470 锁定 600 MHz；ZRAM 900 MB LZ4（`swappiness=60`、`page-cluster=0`）；SurfaceFlinger 调优。
- **网络：** Wi-Fi 栈 `cubic` + `pfifo_fast`。
- **屏幕：** HDMI 2.0 增强模式（4K 60Hz HDR / 10-bit）；基于 A11 MIU 表的 BOE 43" 色彩矩阵。
- **Google：** WebView 141 + TrichromeLibrary 141、Play Store、YouTube、GMS、Gboard TV、Katniss、GoogleTTS、HyperOS TV 组件。
- **证书：** 189 个根 CA（Mozilla CA Bundle + AOSP 17 + A11），位于 `/system` 和 `/tvconfig`。
- **字体与输入：** Medeo v1.1.0、Noto 3D Emoji、177 个 `keylayout` 和 21 个 `idc` 配置。
- **4K 解码器：** `/tvconfig/config/HASHKEY_SIGN/` 中的 `hashKey_Merlin_RU.bin`。

```diff
- Linux 4.9.118 · CPU 软件加密 · 原厂 GPU/ZRAM 策略
+ Linux 4.9.243+ · ARMv8 CE（aes-ce-cipher, ghash-ce, sha1-ce, crc32-arm64）
+ Mali-470 @ 600 MHz · ZRAM 900 MB LZ4（swappiness=60, page-cluster=0）
+ SurfaceFlinger 调优 · Wi-Fi 栈 cubic + pfifo_fast · BusyBox 1.37.0（67 个 applet）
```

<dl>
  <dt>NinoHome 4.5.1 本地化（11 种语言）</dt>
  <dd>界面会自动适配 Android TV 所选语言：俄语、英语、乌克兰语、法语、德语、西班牙语、意大利语、波兰语、土耳其语、白俄罗斯语和哈萨克语。</dd>
  <dt>4K 硬件解码器</dt>
  <dd>在 <code>/tvconfig/config/HASHKEY_SIGN/</code> 中内置原厂 <code>hashKey_Merlin_RU.bin</code> 密钥，用于稳定运行 AVC、HEVC、VP9（4K60）、AAC 和 AC3 硬件解码器。</dd>
  <dt>字体与工具</dt>
  <dd><code>MedeoSans</code> + <code>MedeoMono</code>（Medeo v1.1.0）、Google Noto 3D Emoji，以及 <code>/system/xbin</code> 中的静态 BusyBox 1.37.0（<code>armv7</code>）。</dd>
</dl>

**已移除（40+ 个应用包与守护进程）：**

| 类别 | 移除的应用包与守护进程 |
| :--- | :--- |
| **OTA、遥测与日志** | `updateservice`、`MiTVBiAnalytics`、`MiTVStat`、`MNetflixObserver`、`GoogleFeedback`、`BackgroundDetectionService`、`k2logcat`——关闭 OTA、遥测与后台日志。 |
| **启动器与小米服务** | `TvHome`（PatchWall）、`TVLauncher`、`TVRecommendations`、`MiChannel`、`mitvplus`、`MiTVGallery`、`MiTVDream`、`TVManager`、`TVMusic`、`FloatingFrame`、`TvLock`——移除 PatchWall、推广推荐和未使用的小米服务。 |
| **预装与推广** | `PlayAutoInstallConfig`、`Netflix`、`Primevideo`、`PlayGamesPano`、`VideosPano`、`Backdrop`、`RetailDisplay`——移除预装流媒体、推广和自动安装。 |
| **未使用的系统服务** | `CalendarProvider`、`ContactsProvider`、`SecureElement`、`DeskClock`、`iorapd`、`perfetto`、`traced`、`incidentd`、`mtk_dynamic_swappiness`——降低后台负载与内存占用。 |
| **存储清理** | 重复的 `/vendor/etc/recovery.img`（释放 33 MB）——释放 `/vendor` 空间。 |

</details>

---

<a id="gallery"></a>

## 图库 · NinoHome 4.4.0

<table>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/01_about_android11.png" alt="关于 Android 11" width="100%" /><br />
      <sub><b>系统信息</b> — Android 11 · 内核 4.9.243+ · 版本 <code>RTT2.211214.001.1065</code></sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/02_home_ninohome4.png" alt="NinoHome 4.4.0 主屏幕" width="100%" /><br />
      <sub><b>NinoHome 4.4.0</b> — 常用应用和推荐内容</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/03_movies_filters.png" alt="电影标签页与筛选" width="100%" /><br />
      <sub><b>电影</b> — 按流媒体服务筛选，不重复显示影片</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/04_home_apps_grid.png" alt="所有应用网格" width="100%" /><br />
      <sub><b>应用</b> — 搜索、安装 APK 和八列应用网格</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/05_move_mode.png" alt="应用移动模式" width="100%" /><br />
      <sub><b>移动模式</b> — 用遥控器调整常用应用顺序</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/06_themes_settings.png" alt="NinoHome 4.4.0 主题设置" width="100%" /><br />
      <sub><b>外观</b> — 已选择瑞士之夜主题</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/07_weather.png" alt="天气面板" width="100%" /><br />
      <sub><b>天气</b> — 逐小时预报和降水量</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/08_screensaver.png" alt="NinoDream 屏保" width="100%" /><br />
      <sub><b>NinoDream 屏保</b> — 风景背景上的时钟、日期和天气</sub>
    </td>
  </tr>
</table>

---

<a id="specs"></a>

## 已测试硬件

> [!CAUTION]
> 刷机前请确认电视型号（`L43M5-5ARUM`）和主板代码（`nino`）完全一致。不要将此镜像安装到其他尺寸或非 `V57Y` 主板上。

| 组件 | 规格 |
| :--- | :--- |
| **型号** | Xiaomi Mi TV 4S 43" Russia（`L43M5-5ARUM`，SKU `ELA4528RU`，俄罗斯版） |
| **主板与代号** | `nino`（`MiTV-MSSP1`），主板 `MST148B_10ANQHT_18115`（`V57Y`，配置文件 `V57Y_28`） |
| **面板** | 已在 BOE 43" 4K UHD 3840×2160（`UD_VB1_8LANE_BOE_H10_43.ini`）上测试[^3] |
| **平台与内存** | MStar / MediaTek **M7322**（4× Cortex-A55），Mali-470 MP3，2 GB RAM |
| **无线模块** | MediaTek MT7668 Wi-Fi / Bluetooth |

---

<a id="installation"></a>

## 从 U 盘安装

**开始前**
- [ ] U 盘已格式化为 <kbd>FAT32</kbd>，分区表为 <kbd>MBR</kbd>（建议容量不超过 32 GB）
- [ ] 已下载对应的 `MiTVUpgrade_6886.bin`（从 Android 9 升级用 `wipedata`，更新 Android 11 用 `keepdata`）
- [ ] 已在 [校验 SHA-256](#checksums) 中核对哈希

**安装步骤**
1. 将 `MiTVUpgrade_6886.bin` 复制到 U 盘的**根目录**，不要修改文件名。
2. **拔掉电视电源**，然后将 U 盘插入电视的 USB 接口。
3. 在机身底部 **<kbd>MI</kbd> 标志正下方**、白色指示灯和红外接收器旁边，找到物理按键。
4. **按住该按键**，然后将电源插头重新插入插座，过程中不要松手。
5. 一直按住，直到出现蓝色 <kbd>Upgrading…</kbd> 界面，再松开。
6. 等待刷机完成（**5–7 分钟**）。
7. 刷机完成后 **拔出 U 盘**，等待 Android 11 启动。`wipedata` 首次启动需要 **3–5 分钟**。
8. Magisk 31.1 会在首次启动时自动安装。如果弹出“需要额外设置并重启”的提示，请点 <kbd>取消（Cancel）</kbd>。

> [!WARNING]
> **<kbd>Upgrading…</kbd> 界面显示期间不要断电。** 中断刷机可能损坏系统分区。

---

<a id="checksums"></a>

## 校验 SHA-256

**v1.7.5** 请使用[单独的 SHA-256 校验值](./releases/v1.7.5-SHA256SUMS.txt)。下方数值及 [`SHA256SUMS.txt`](SHA256SUMS.txt) 仅适用于 **v1.7.3-perf**。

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

## 常见问题与回退

<details>
<summary><b>如何回退到原厂 Android 9？</b></summary>

<br />

由于 `MBOOT` 分区未被修改，回退方式完全相同：
1. 为你的准确型号找到原厂 `MiTVUpgrade_6886.bin`，写入 <kbd>FAT32</kbd>（<kbd>MBR</kbd>）U 盘根目录。
2. 断开电视电源，插入 U 盘，按住 <kbd>MI</kbd> 标志下方的按键，再接通电源，直到出现 <kbd>Upgrading…</kbd> 界面。

</details>

<details>
<summary><b>Magisk 提示需要额外设置并重启，应该点哪个？</b></summary>

<br />

直接点 <kbd>取消（Cancel）</kbd>。Magisk 31.1 已内置在 SAR ramdisk 中，无需修改内核二进制即可使用。

</details>

<details>
<summary><b>是否支持 CSOT 面板和 V57Y 主板的其他面板？</b></summary>

<br />

支持。固件已在 BOE 43" 4K UHD（`UD_VB1_8LANE_BOE_H10_43.ini`）上测试，但 CSOT 43"（`pq_F1A`）及 `V57Y` 主板的其他面板配置也已包含在构建中。

</details>

---

<a id="support"></a>

## 支持项目

如果这个移植版对你有帮助，并希望支持后续开发：

| 网络 | 地址 |
| :--- | :--- |
| **Bitcoin (BTC)** | `bc1p9hw3zsg6aqqjct0zhtfn8vqga7kf2j0uk53njqgcdk29w76jv5fsxz5t96` |
| **Ethereum (ETH)** | `0x9a1E4DBa47b5936b6800d4Ed747f13F36446C872` |
| **Solana (SOL)** | `2uwejiVRqYUuVV6kkcRa1AFoaQwGfqb6CG1R93u9mXmj` |
| **Hyperliquid** | `0x9a1E4DBa47b5936b6800d4Ed747f13F36446C872` |
| **TON** | `UQAXKr-WhuKkPcy4P0SUe3golvYKPbPJxuCNvMvcwffrkgLc` |

---

## 使用组件

<dl>
  <dt>基础固件</dt>
  <dd>Xiaomi <code>machuca 1065</code>（Android TV 11 · Linux <code>4.9.243+</code>）</dd>
  <dt>Root</dt>
  <dd><a href="https://github.com/topjohnwu/Magisk">Magisk</a> 31.1</dd>
  <dt>字体与 emoji</dt>
  <dd>Medeo v1.1.0 · Google Noto 3D Emoji</dd>
  <dt>天气与屏保来源</dt>
  <dd><a href="https://open-meteo.com/">Open-Meteo</a> · <a href="https://commons.wikimedia.org/">Wikimedia Commons</a></dd>
  <dt>命令行工具</dt>
  <dd>Alpine BusyBox 1.37.0（<code>armv7</code> 静态构建）</dd>
</dl>

---

[^1]: `MBOOT` 和 `mmcblk0boot0` 分区已从刷机脚本中排除——原厂引导程序保持不改动。
[^2]: `wipedata` 安装后的首次启动需要 3–5 分钟来初始化系统缓存。
[^3]: CSOT 43"（`pq_F1A`）和 `V57Y` 主板的其他面板配置与 BOE 43" 一同包含在构建中。

<div align="center">
  <sub>Xiaomi Mi TV 4S 43"（<code>nino</code>） · <a href="#top">回到顶部</a></sub>
</div>
