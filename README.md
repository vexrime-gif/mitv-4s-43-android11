<div align="center">

<a id="top"></a>

# Xiaomi Mi TV 4S 43″ · Android 11

**`v1.7.5`** · `machuca 1065` · Linux `4.9.243+` · Magisk `31.1` · NinoHome `4.6.0` · `L43M5-5ARUM` (`nino`)

<p>
  <a href="https://github.com/vexrime-gif/mitv-4s-43-android11/releases"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/downloads/vexrime-gif/mitv-4s-43-android11/total?style=flat-square&label=v1.7.5%20%D0%97%D0%B0%D0%B3%D1%80%D1%83%D0%B7%D0%BA%D0%B8&labelColor=1F242C&color=2563EB" /><img alt="Загрузки v1.7.5" src="https://img.shields.io/github/downloads/vexrime-gif/mitv-4s-43-android11/total?style=flat-square&label=v1.7.5%20%D0%97%D0%B0%D0%B3%D1%80%D1%83%D0%B7%D0%BA%D0%B8&labelColor=E5E7EB&color=2563EB" /></picture></a>
  <a href="#inside"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Android-11%20(API%2030)-16A34A?style=flat-square&labelColor=1F242C" /><img alt="Android 11" src="https://img.shields.io/badge/Android-11%20(API%2030)-16A34A?style=flat-square&labelColor=E5E7EB" /></picture></a>
  <a href="#inside"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Magisk-31.1-0D9488?style=flat-square&labelColor=1F242C" /><img alt="Magisk 31.1" src="https://img.shields.io/badge/Magisk-31.1-0D9488?style=flat-square&labelColor=E5E7EB" /></picture></a>
  <a href="#gallery"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/NinoHome-4.6.0-7C3AED?style=flat-square&labelColor=1F242C" /><img alt="NinoHome 4.6.0" src="https://img.shields.io/badge/NinoHome-4.6.0-7C3AED?style=flat-square&labelColor=E5E7EB" /></picture></a>
</p>

<p>
  <a href="#downloads">Скачать</a> ·
  <a href="#inside">Что внутри</a> ·
  <a href="#gallery">Галерея</a> ·
  <a href="#installation">Установка</a> ·
  <a href="#checksums">SHA-256</a> ·
  <a href="#faq">FAQ</a> ·
  <a href="#support">Поддержать</a>
  &nbsp;&nbsp;|&nbsp;&nbsp;
  <b>RU</b> · <a href="README.en.md">EN</a> · <a href="README.zh.md">ZH</a> · <a href="README.fi.md">FI</a>
</p>

<img src="screenshots/02_home_ninohome4.png" alt="NinoHome на Xiaomi Mi TV 4S 43" width="100%" />

</div>

| ~415 МБ ОЗУ свободно | 4K60 HDR · HDMI 2.0 | 40+ служб удалено | MBOOT не тронут |
| :---: | :---: | :---: | :---: |
| >250 МБ очищено в системе | Аппаратные декодеры и 10-bit | Без рекламы и телеметрии | Откат на Android 9 в любой момент |

---

<a id="downloads"></a>

## Скачать · v1.7.5

Оба релиза содержат образ `MiTVUpgrade_6886.bin` для **Xiaomi Mi TV 4S 43″ Russia (`L43M5-5ARUM` / `nino`)**. Не устанавливайте на `L43M5-5ARU` без `M` и другие платы.

| Вариант | Когда выбирать | Размер | Скачать |
| :--- | :--- | :---: | :---: |
| **`wipedata`** | Переход с Android 9 или чистая установка (**очищает `/data`**) | 1,87 ГиБ | [**v1.7.5-wipedata**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.5-wipedata) |
| **`keepdata`** | Обновление этого порта Android 11 (сохраняет приложения и настройки) | 1,86 ГиБ | [**v1.7.5-keepdata**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.5-keepdata) |

[Проверить образ перед прошивкой](./tools/check_update.py) · [Подробный список изменений v1.7.5](./releases/v1.7.5.md) · [Контрольные суммы SHA-256](#checksums)

### Что нового в v1.7.5

- **NinoHome 4.6.0** — поиск по названию и пакету (точные совпадения первыми, `е` = `ё`), возврат фокуса после закрытия поиска, запоминание последнего входа HDMI/TV, кэширование карточек приложений, 180 синхронизированных строк в 11 языках.
- **Сертификаты TLS** — единый набор из 124 актуальных корней в Android и `tvconfig` (Mozilla от 3 декабря 2026 + AOSP 17 QPR2).
- **Шрифты и время** — `+1 067` символов из Noto Sans Symbols 2, три новых начертания Medeo Mono (Medium Italic, SemiBold, SemiBold Italic), Noto 3D Emoji 3.054 и часовые пояса `2026f` для Android и ICU (597 зон).
- **Система** — сохранение выбранной скорости анимаций при загрузке, автоочистка кэшей только при нехватке места (`<384 МиБ`), исправленные метаданные `3rd_rw`, `factory_a` и `tvservice`, восстановленные SELinux-метки Oasis.

---

<a id="inside"></a>

## Что внутри · Android 9 против Android 11

| Компонент | Стоковый Android 9 (`nino 4768`) | Порт Android 11 (`v1.7.5`) |
| :--- | :--- | :--- |
| **ОС и ядро** | Android 9 (API 28), Linux `4.9.118` | **Android 11 (API 30), Linux `4.9.243+`** (`machuca 1065`) |
| **Root и система** | Нет | **Magisk 31.1** в SAR ramdisk (ядро не патчено) + менеджер **Oasis 1.1.0** + BusyBox 1.37.0 |
| **Шифрование** | Программно на CPU | **4 модуля ARMv8 CE** (`aes-ce-cipher`, `ghash-ce`, `sha1-ce`, `crc32-arm64`) |
| **Лаунчер** | PatchWall + реклама Google TV | **NinoHome 4.6.0** (`priv-app`): 11 языков, 20 тем, фильтры кинотеатров, погода Open-Meteo, заставка 1080p |
| **ОЗУ и фоновый мусор** | 40+ служб Xiaomi и Google | **Удалено >40 пакетов и демонов** (~415 МБ ОЗУ свободно) + системный `hosts`-блокер |
| **4K и графика** | Просадки кадров в 4K | **Mali-470 @ 600 МГц**, ZRAM 900 МБ LZ4, `hashKey_Merlin_RU.bin` (4K60 VP9/HEVC/AVC), Wi-Fi `cubic` + `pfifo_fast` |
| **Экран и HDMI** | Расширенный режим скрыт | **HDMI 2.0 Enhanced Mode** (4K 60Hz HDR / 10-bit), профили матриц BOE 43″ и CSOT 43″ (`V57Y`) |
| **Google и WebView** | Сборки 2020 года | **WebView 141** + `TrichromeLibrary 141` (ES2 fallback для Mali-470), Play Store, YouTube, GMS, Gboard TV |
| **TLS, шрифты и ввод** | Корни 2020 года, старый Roboto | **124 корня CA**, **tzdata 2026f**, **Medeo 1.1.0**, **Noto 3D Emoji**, **177 `keylayout` + 21 `idc`** |

<details>
<summary><b>Удалённые службы (40+) и проверенное железо</b></summary>

<br />

**Удалено из прошивки:**
- **OTA, телеметрия и логи:** `updateservice`, `MiTVBiAnalytics`, `MiTVStat`, `MNetflixObserver`, `GoogleFeedback`, `BackgroundDetectionService`, `k2logcat`.
- **Лаунчеры и сервисы Mi:** `TvHome` (PatchWall), `TVLauncher`, `TVRecommendations`, `MiChannel`, `mitvplus`, `MiTVGallery`, `MiTVDream`, `TVManager`, `TVMusic`, `FloatingFrame`, `TvLock`.
- **Предустановленное и промо:** `PlayAutoInstallConfig`, `Netflix`, `Primevideo`, `PlayGamesPano`, `VideosPano`, `Backdrop`, `RetailDisplay`.
- **Лишние демоны и дубли:** `CalendarProvider`, `ContactsProvider`, `SecureElement`, `DeskClock`, `iorapd`, `perfetto`, `traced`, `incidentd`, `mtk_dynamic_swappiness`, дубликат `/vendor/etc/recovery.img` (−33 МБ).

**Проверенное железо:**
- **Модель:** Xiaomi Mi TV 4S 43″ Russia (`L43M5-5ARUM`, SKU `ELA4528RU`)
- **Плата:** `nino` (`MiTV-MSSP1`), `MST148B_10ANQHT_18115` (`V57Y`, профиль `V57Y_28`)
- **Матрица:** BOE 43″ 4K UHD (`UD_VB1_8LANE_BOE_H10_43.ini`); профили CSOT 43″ (`pq_F1A`) и остальных панелей `V57Y` также включены
- **Платформа:** MStar / MediaTek **M7322** (4× Cortex-A55), Mali-470 MP3, 2 ГБ ОЗУ, MT7668 Wi-Fi/BT

</details>

---

<a id="gallery"></a>

## Галерея

<table>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/01_about_android11.png" alt="О системе Android 11" width="100%" /><br />
      <sub><b>О системе</b> — Android 11 · ядро 4.9.243+ · <code>RTT2.211214.001.1065</code></sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/02_home_ninohome4.png" alt="Главный экран NinoHome" width="100%" /><br />
      <sub><b>Главный экран</b> — избранные приложения и рекомендации</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/03_movies_filters.png" alt="Вкладка Фильмы" width="100%" /><br />
      <sub><b>Фильмы</b> — фильтры по кинотеатрам без дублей</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/04_home_apps_grid.png" alt="Сетка приложений" width="100%" /><br />
      <sub><b>Приложения</b> — поиск, установка APK и сетка 8 колонок</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/05_move_mode.png" alt="Перемещение приложений" width="100%" /><br />
      <sub><b>Сортировка</b> — порядок приложений пультом</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/06_themes_settings.png" alt="Темы оформления" width="100%" /><br />
      <sub><b>Оформление</b> — 20 тем, на экране «Швейцарская ночь»</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/07_weather.png" alt="Погода Open-Meteo" width="100%" /><br />
      <sub><b>Погода</b> — почасовой прогноз и осадки (Open-Meteo)</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/08_screensaver.png" alt="Заставка NinoDream" width="100%" /><br />
      <sub><b>Заставка NinoDream</b> — часы, дата и погода поверх фото</sub>
    </td>
  </tr>
</table>

---

<a id="installation"></a>

## Установка с флешки

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontFamily": "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif", "fontSize": "13px", "lineColor": "#484F58", "edgeLabelBackground": "#0D1117", "textColor": "#C9D1D9"}, "flowchart": {"curve": "basis", "nodeSpacing": 28, "rankSpacing": 44, "padding": 14}}}%%
flowchart LR
    A9("<b>Android 9</b><br/>nino 4768"):::muted --> WIPE(["<b>wipedata</b><br/>Очищает /data"]):::blue
    A11("<b>Android 11</b><br/>Этот порт"):::muted --> KEEP(["<b>keepdata</b><br/>Сохраняет /data"]):::indigo
    WIPE --> FLASH("<b>USB FAT32 MBR</b><br/>MiTVUpgrade_6886.bin<br/>Кнопка MI + питание"):::hub
    KEEP --> FLASH
    FLASH --> SYS("<b>Android 11 v1.7.5</b><br/>Magisk 31.1 · NinoHome 4.6.0"):::green
    FLASH -.->|"MBOOT не тронут"| SAFE(["<b>Откат на A9</b><br/>в любой момент"]):::teal

    classDef muted fill:#161B22,stroke:#30363D,stroke-width:1.5px,color:#E6EDF3
    classDef blue fill:#0B2545,stroke:#0A84FF,stroke-width:1.5px,color:#FFFFFF
    classDef indigo fill:#1D1B4B,stroke:#6366F1,stroke-width:1.5px,color:#FFFFFF
    classDef hub fill:#1C2128,stroke:#8B949E,stroke-width:1.5px,color:#F0F6FC
    classDef green fill:#0B2E1E,stroke:#30D158,stroke-width:2px,color:#FFFFFF
    classDef teal fill:#0B2929,stroke:#2DD4BF,stroke-width:1.5px,stroke-dasharray:4 3,color:#E6EDF3
```

1. Отформатируйте флешку (до 32 ГБ) в **FAT32** с таблицей **MBR** и запишите `MiTVUpgrade_6886.bin` в корень без переименования.
2. Сверьте SHA-256 файла с таблицей ниже.
3. Выключите телевизор из розетки и вставьте флешку в USB-порт.
4. Зажмите кнопку снизу корпуса под логотипом **MI** (рядом с индикатором) и включите вилку в розетку, не отпуская кнопку.
5. Отпустите кнопку после появления синего экрана `Upgrading…`. Прошивка занимает **5–7 минут** — не отключайте питание.
6. Извлеките флешку и дождитесь загрузки (после `wipedata` первый старт длится **3–5 минут**).
7. Если Magisk предложит дополнительную настройку и перезагрузку, нажмите **Отмена (Cancel)**.

Разделы `MBOOT`, `MBOOTB` и `mmcblk0boot0` в образе не изменяются — родной загрузчик остаётся на месте. Все действия выполняются на ваш риск.

---

<a id="checksums"></a>

## Контрольные суммы · SHA-256

Актуальные хэши для **v1.7.5** (также в [`SHA256SUMS.txt`](SHA256SUMS.txt)):

```text
# v1.7.5-wipedata (MiTVUpgrade_6886.bin, 1 890 959 392 B)
acb34b02afecd043f3c4a5c2ae9f7fba321156cf02d35fc31fb0c83aec0e4936

# v1.7.5-keepdata (MiTVUpgrade_6886.bin, 1 889 906 720 B)
aa3f51e9a32ab288d6544e18632745ab5e16736b7e7107d7e99b36633ac22d0f
```

```bash
# Linux / macOS
sha256sum MiTVUpgrade_6886.bin

# Windows (PowerShell)
Get-FileHash MiTVUpgrade_6886.bin -Algorithm SHA256

# Автопроверка образа (+ опциональная проверка разметки и eMMC по ADB с --device)
python tools/check_update.py MiTVUpgrade_6886.bin --expect keepdata
```

---

<a id="faq"></a>

## FAQ

<details>
<summary><b>Как откатиться на стоковый Android 9?</b></summary>

<br />

`MBOOT` не затрагивается, поэтому откат выполняется тем же способом: запишите стоковый `MiTVUpgrade_6886.bin` для вашей точной модели в корень флешки FAT32 (MBR), выключите ТВ из розетки, зажмите кнопку под логотипом MI и включите питание до `Upgrading…`.

</details>

<details>
<summary><b>Magisk просит дополнительную настройку — что нажимать?</b></summary>

<br />

Нажмите **Отмена (Cancel)**. Magisk 31.1 уже встроен в SAR ramdisk и работает без патчинга ядра.

</details>

<details>
<summary><b>Подойдёт ли для матриц CSOT и других панелей V57Y?</b></summary>

<br />

Да. Сборка проверена на BOE 43″ (`UD_VB1_8LANE_BOE_H10_43.ini`), профили CSOT 43″ (`pq_F1A`) и остальных панелей платы `V57Y` включены.

</details>

---

<a id="support"></a>

## Компоненты и поддержка

- **База:** Xiaomi `machuca 1065` (Android TV 11, Linux `4.9.243+`)
- **Root и система:** [Magisk](https://github.com/topjohnwu/Magisk) 31.1 · Oasis 1.1.0 · Alpine BusyBox 1.37.0 (`armv7`)
- **Шрифты и данные:** Medeo 1.1.0 · Noto 3D Emoji · Noto Sans Symbols 2 · [Open-Meteo](https://open-meteo.com/) · [Wikimedia Commons](https://commons.wikimedia.org/)

| Сеть | Адрес |
| :--- | :--- |
| **Bitcoin (BTC)** | `bc1p9hw3zsg6aqqjct0zhtfn8vqga7kf2j0uk53njqgcdk29w76jv5fsxz5t96` |
| **Ethereum (ETH)** | `0x9a1E4DBa47b5936b6800d4Ed747f13F36446C872` |
| **Solana (SOL)** | `2uwejiVRqYUuVV6kkcRa1AFoaQwGfqb6CG1R93u9mXmj` |
| **Hyperliquid** | `0x9a1E4DBa47b5936b6800d4Ed747f13F36446C872` |
| **TON** | `UQAXKr-WhuKkPcy4P0SUe3golvYKPbPJxuCNvMvcwffrkgLc` |

<div align="center">
  <sub>Xiaomi Mi TV 4S 43″ (<code>nino</code>) · <a href="#top">Наверх</a></sub>
</div>
