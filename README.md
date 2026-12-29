<div align="center">

<a id="top"></a>

# Xiaomi Mi TV 4S 43" · Android 11

**`machuca 1065`** · Magisk 31.1 · NinoHome 4.5.1 · Xiaomi Mi TV 4S 43" Russia (`L43M5-5ARUM` / `nino`)

<p>
  <a href="https://github.com/vexrime-gif/mitv-4s-43-android11/releases"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/downloads/vexrime-gif/mitv-4s-43-android11/total?style=for-the-badge&label=v1.7.3-perf%20%D0%97%D0%B0%D0%B3%D1%80%D1%83%D0%B7%D0%BA%D0%B8&labelColor=24292F&color=0066CC&logo=github&logoColor=FFFFFF" /><img alt="Загрузки v1.7.3-perf" src="https://img.shields.io/github/downloads/vexrime-gif/mitv-4s-43-android11/total?style=for-the-badge&label=v1.7.3-perf%20%D0%97%D0%B0%D0%B3%D1%80%D1%83%D0%B7%D0%BA%D0%B8&labelColor=1D1D1F&color=0066CC&logo=github&logoColor=FFFFFF" /></picture></a>
  <a href="#comparison"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Android-11%20(API%2030)-15803D?style=for-the-badge&labelColor=24292F&logo=android&logoColor=4ADE80" /><img alt="Android 11" src="https://img.shields.io/badge/Android-11%20(API%2030)-15803D?style=for-the-badge&labelColor=1D1D1F&logo=android&logoColor=4ADE80" /></picture></a>
  <a href="#comparison"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/%D0%AF%D0%B4%D1%80%D0%BE-4.9.243%2B-4338CA?style=for-the-badge&labelColor=24292F&logo=linux&logoColor=A5B4FC" /><img alt="Linux 4.9.243+" src="https://img.shields.io/badge/%D0%AF%D0%B4%D1%80%D0%BE-4.9.243%2B-4338CA?style=for-the-badge&labelColor=1D1D1F&logo=linux&logoColor=A5B4FC" /></picture></a>
  <a href="#downloads"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Magisk-31.1-0F766E?style=for-the-badge&labelColor=24292F" /><img alt="Magisk 31.1" src="https://img.shields.io/badge/Magisk-31.1-0F766E?style=for-the-badge&labelColor=1D1D1F" /></picture></a>
  <a href="#gallery"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/NinoHome-4.4.0-6D28D9?style=for-the-badge&labelColor=24292F" /><img alt="NinoHome 4.4.0" src="https://img.shields.io/badge/NinoHome-4.4.0-6D28D9?style=for-the-badge&labelColor=1D1D1F" /></picture></a>
</p>

<p>
  <a href="#downloads"><kbd> Скачать </kbd></a>
  <a href="#changes"><kbd> Изменения </kbd></a>
  <a href="#architecture"><kbd> Схема </kbd></a>
  <a href="#comparison"><kbd> A9 и A11 </kbd></a>
  <a href="#gallery"><kbd> Галерея </kbd></a>
  <a href="#specs"><kbd> Железо </kbd></a>
  <a href="#installation"><kbd> Установка </kbd></a>
  <a href="#checksums"><kbd> SHA-256 </kbd></a>
  <a href="#faq"><kbd> FAQ </kbd></a>
  <a href="#support"><kbd> Поддержать </kbd></a>
    ·  
  <b>RU</b> / <a href="README.en.md">EN</a> / <a href="README.zh.md">ZH</a> / <a href="README.fi.md">FI</a>
</p>

<img src="screenshots/02_home_ninohome4.png" alt="NinoHome 4.4.0 на Xiaomi Mi TV 4S 43" width="100%" />

</div>

| ~415 МБ ОЗУ свободно | 4K60 HDR и HDMI 2.0 | Удалено 40+ служб | MBOOT не тронут[^1] |
| :---: | :---: | :---: | :---: |
| >250 МБ очищено в системе | Аппаратные декодеры и 10-bit | Без телеметрии и рекламы | Откат на Android 9 в любой момент |

> [!IMPORTANT]
> **Безопасность загрузчика.** Разделы `MBOOT` и `mmcblk0boot0` в этой прошивке не изменяются и не прошиваются. Родной загрузчик телевизора остаётся нетронутым. Для восстановления сначала подберите USB-образ для точной модели. Все действия выполняются на свой страх и риск.

---

<a id="downloads"></a>

## Скачать прошивку

### v1.7.5 · Тестовая сборка

> [!WARNING]
> **Только для L43M5-5ARUM (nino).** Полную прошивку v1.7.5 на телевизоре ещё не проверяли. Сохраните важные данные перед установкой.

| Какая система установлена | Пакет v1.7.5 | Что будет с данными |
| :--- | :--- | :--- |
| Этот порт Android 11 | [**keepdata**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.5-keepdata) | Приложения, аккаунты и настройки сохраняются |
| Android 9 или нужна чистая установка | [**wipedata**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.5-wipedata) | **Все данные в `/data` будут удалены** |

[Только лаунчер · APK](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/download/v1.7.5-keepdata/NinoHome-4.6.0.apk) · [Проверить образ](./tools/check_update.py) · [Описание и результаты проверок](./releases/v1.7.5.md) · [SHA-256 для v1.7.5](./releases/v1.7.5-SHA256SUMS.txt)

- **NinoHome 4.6.0** показывает точные совпадения первыми, возвращает фокус на кнопку поиска и запоминает последний источник сигнала. Для ускорения обновления списка лаунчер повторно использует данные неизменившихся приложений.
- **Сертификаты.** Android и `tvconfig` используют один набор из 124 корневых сертификатов вместо 189. Источники — Mozilla от 3 декабря 2026 года и AOSP 17 QPR2.
- **Шрифты.** Добавлены 1 067 символов и три начертания Medeo Mono. На компьютере проверены 3 972 последовательности эмодзи Unicode 18.
- **Система.** При загрузке сохраняются выбранные настройки анимации, а кэш очищается только при нехватке места. Исправлены метаданные файловых систем в образах `3rd_rw`, `factory_a` и `tvservice`.
- Часовые пояса Android и ICU синхронизированы на версии 2026f. Сохранены 597 идентификаторов.

### v1.7.3-perf · Стабильная сборка

Оба релиза содержат образ `MiTVUpgrade_6886.bin`. Перед записью на флешку сверьте контрольную сумму в разделе [Проверка SHA-256](#checksums).

| Сборка | Назначение | Размер | Релиз |
| :--- | :--- | :---: | :---: |
| **`wipedata`** | **Обязательно при переходе с Android 9.** Полностью очищает `/data` для чистой установки.[^2] | 1,87 ГиБ | [<picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/%D0%A1%D0%BA%D0%B0%D1%87%D0%B0%D1%82%D1%8C-v1.7.3-perf%20wipedata-0066CC?style=for-the-badge&labelColor=24292F&logo=github&logoColor=FFFFFF" /><img alt="Скачать v1.7.3-perf wipedata" src="https://img.shields.io/badge/%D0%A1%D0%BA%D0%B0%D1%87%D0%B0%D1%82%D1%8C-v1.7.3-perf%20wipedata-0066CC?style=for-the-badge&labelColor=1D1D1F&logo=github&logoColor=FFFFFF" /></picture>](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.3-perf-wipedata) |
| **`keepdata`** | **Обновление уже установленного порта Android 11.** Сохраняет приложения, аккаунты и настройки. | 1,86 ГиБ | [<picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/%D0%A1%D0%BA%D0%B0%D1%87%D0%B0%D1%82%D1%8C-v1.7.3-perf%20keepdata-4338CA?style=for-the-badge&labelColor=24292F&logo=github&logoColor=FFFFFF" /><img alt="Скачать v1.7.3-perf keepdata" src="https://img.shields.io/badge/%D0%A1%D0%BA%D0%B0%D1%87%D0%B0%D1%82%D1%8C-v1.7.3-perf%20keepdata-4338CA?style=for-the-badge&labelColor=1D1D1F&logo=github&logoColor=FFFFFF" /></picture>](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.3-perf-keepdata) |

---

<a id="changes"></a>

## Что сделано · v1.7.3-perf

| Область | Что сделано |
| :--- | :--- |
| **Система** | Android 11 (`machuca 1065`), Magisk 31.1, NinoHome 4.5.1; удалены реклама и 40+ служб Xiaomi/Google. |
| **Oasis** | Системный менеджер Oasis 1.1.0: память, кэш, процессы, приложения и автозапуск; швейцарская типографика, тёмная тема по умолчанию, два баннера. |
| **WebView** | `141.0.7390.122` + `TrichromeLibrary` 141: ES2-fallback, GPU-рендер на Mali-470; версии 158/160 требуют GLES3. |
| **Шрифты** | Noto Color Emoji 3.054 в `/product/fonts`, исправленный `fonts.xml`, Medeo 1.1.0. |
| **Темы** | 20 тем: светлые, тёмные, чистый OLED, швейцарская сетка, моно, Баухаус, Графит, Лён, Полночь, Угли, Мох, Карбон, Океан и Фиалка; обои из Wikimedia не тонируются темой, заставка запускается после простоя; баннеры приложений остались прямоугольными. |
| **Время** | tzdata `2025c` (597 зон), пояс по умолчанию `Europe/Moscow`; выбранный пояс сохраняется; часы лаунчера переключаются сразу при смене пояса. |
| **Производительность** | Агрессивный `interactive`, анимации 0.5×, мгновенная настройка и очистка кэша при загрузке; NinoHome после загрузки: 1,85% janky, p50 5 мс. |
| **Установка** | `wdt_enable 0` перед записью; `MBOOT`, `MBOOTB` и `mmcblk0boot0` не пишутся. |
| **Совместимость** | 43″ nino; 5ARU/55″ — по мере тестов. |

---

<a id="architecture"></a>

## Схема обновления и отката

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
    A9("<b>Стоковый Android 9</b><br/>nino 4768"):::muted
    A11("<b>Порт Android 11</b><br/>Текущая сборка"):::muted

    WIPE(["<b>wipedata</b><br/>Чистая установка · очистка /data"]):::blue
    KEEP(["<b>keepdata</b><br/>Обновление · сохраняет /data"]):::indigo

    FLASH("<b>Прошивка с USB · FAT32 MBR</b><br/>MiTVUpgrade_6886.bin<br/>Кнопка MI + питание"):::hub

    SYS("<b>Android 11 · machuca 1065</b><br/>Magisk 31.1 · NinoHome 4.5.1"):::green
    SAFE(["<b>MBOOT не тронут</b><br/>Откат на сток A9 в любой момент"]):::teal

    A9 --> WIPE
    A11 --> KEEP
    WIPE --> FLASH
    KEEP --> FLASH
    FLASH --> SYS
    FLASH -.->|"Загрузчик не затрагивается"| SAFE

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

## Сравнение Android 9 и Android 11

| Параметр | Стоковый Android 9 (`nino 4768`) | Порт Android 11 (`machuca 1065`) |
| :--- | :--- | :--- |
| **ОС и ядро** | Android 9 (API 28), Linux `4.9.118` | **Android 11 (API 30), Linux `4.9.243+`** |
| **Root** | Нет | **Magisk 31.1** в SAR ramdisk (бинарник ядра не патчен) |
| **Аппаратное шифрование** | Только программно на CPU | **4 модуля ARMv8 CE** (`aes-ce-cipher`, `ghash-ce`, `sha1-ce`, `crc32-arm64`) ускоряют VPN и HTTPS |
| **Лаунчер** | Тяжёлый PatchWall + Google TV с рекламой | **NinoHome 4.5.1** (`priv-app`): автоматический язык системы (11 языков), 20 тем с разной геометрией, дедупликация рекомендаций, фильтры кинотеатров, сортировка приложений пультом, погода Open-Meteo, заставка 1080p |
| **Мусор и ОЗУ** | 40+ рекламных и фоновых служб (`TVManager`, `MiTVGallery`, `PatchWall` и др.) | **Удалено >40 пакетов и демонов** (~415 МБ ОЗУ свободно, >250 МБ в системе) + системный `hosts`-блокер рекламы |
| **4K-видео и настройка** | Просадки кадров и нехватка памяти в 4K | **Mali-470 зафиксирован на 600 МГц**, ZRAM 900 МБ LZ4 (`swappiness=60`, `page-cluster=0`), тюнинг SurfaceFlinger, ключ `hashKey_Merlin_RU.bin` (4K60 VP9/HEVC/AVC), стек Wi-Fi `cubic` + `pfifo_fast` |
| **Экран и HDMI 2.0** | Расширенный режим HDMI скрыт | **Разблокирован HDMI 2.0 Enhanced Mode** (4K 60Hz HDR / 10-bit) + цветовые матрицы BOE 43" на таблицах MIU от A11 |
| **Google и WebView** | Сборки 2020 года | **WebView 141** + **TrichromeLibrary 141**, Google-подписанные Play Store, YouTube, GMS, Gboard TV, Katniss, GoogleTTS и компоненты HyperOS TV |
| **Сертификаты HTTPS** | Устаревшая база 2020 года | **189 актуальных корневых CA** (Mozilla CA Bundle + AOSP 17 + действующие корни A11) в `/system` и `/tvconfig` |
| **Шрифты и геймпады** | Старый Roboto, базовые конфиги A9 | **Medeo v1.1.0** (`MedeoSans` + `MedeoMono`), **Noto 3D Emoji**, **177 `keylayout` и 21 `idc` конфиг** (AOSP 17 + HyperOS TV) |

<details>
<summary><b>Технические подробности — Тюнинг ядра, языки, декодеры и список удалённого</b></summary>

<br />

**Что добавлено и изменено:**
- **Root:** Magisk 31.1 в SAR ramdisk, бинарник ядра не патчен.
- **Шифрование:** 4 модуля ARMv8 CE (`aes-ce-cipher`, `ghash-ce`, `sha1-ce`, `crc32-arm64`) для VPN и HTTPS.
- **Лаунчер:** NinoHome 4.5.1 (`priv-app`) — 11 языков, 20 тем, дедупликация рекомендаций, фильтры кинотеатров, сортировка пультом, погода Open-Meteo, заставка 1080p.
- **Память и GPU:** Mali-470 на 600 МГц, ZRAM 900 МБ LZ4 (`swappiness=60`, `page-cluster=0`), тюнинг SurfaceFlinger.
- **Сеть:** Wi-Fi стек `cubic` + `pfifo_fast`.
- **Экран:** HDMI 2.0 Enhanced Mode (4K 60Hz HDR / 10-bit), цветовые матрицы BOE 43" на таблицах MIU от A11.
- **Google:** WebView 141 + TrichromeLibrary 141, Play Store, YouTube, GMS, Gboard TV, Katniss, GoogleTTS, компоненты HyperOS TV.
- **Сертификаты:** 189 корневых CA (Mozilla CA Bundle + AOSP 17 + A11) в `/system` и `/tvconfig`.
- **Шрифты и ввод:** Medeo v1.1.0, Noto 3D Emoji, 177 `keylayout` и 21 `idc`-конфиг.
- **4K-декодеры:** `hashKey_Merlin_RU.bin` в `/tvconfig/config/HASHKEY_SIGN/`.

```diff
- Linux 4.9.118 · Программное шифрование CPU · Стоковый GPU/ZRAM
+ Linux 4.9.243+ · ARMv8 CE (aes-ce-cipher, ghash-ce, sha1-ce, crc32-arm64)
+ Mali-470 @ 600 МГц · ZRAM 900 МБ LZ4 (swappiness=60, page-cluster=0)
+ Тюнинг SurfaceFlinger · Wi-Fi стек cubic + pfifo_fast · BusyBox 1.37.0 (67 апплетов)
```

<dl>
  <dt>Локализация NinoHome 4.5.1 (11 языков)</dt>
  <dd>Интерфейс автоматически подстраивается под выбранный язык Android TV: русский, английский, украинский, французский, немецкий, испанский, итальянский, польский, турецкий, белорусский и казахский.</dd>
  <dt>Аппаратные декодеры 4K</dt>
  <dd>В <code>/tvconfig/config/HASHKEY_SIGN/</code> встроен родной ключ <code>hashKey_Merlin_RU.bin</code> для стабильной работы аппаратных декодеров AVC, HEVC, VP9 (4K60), AAC и AC3.</dd>
  <dt>Шрифты и утилиты</dt>
  <dd><code>MedeoSans</code> + <code>MedeoMono</code> (Medeo v1.1.0), Google Noto 3D Emoji и статический BusyBox 1.37.0 (<code>armv7</code>) в <code>/system/xbin</code>.</dd>
</dl>

**Что удалено (40+ пакетов и демонов):**

| Категория | Удалённые пакеты и демоны |
| :--- | :--- |
| **OTA, телеметрия и логи** | `updateservice`, `MiTVBiAnalytics`, `MiTVStat`, `MNetflixObserver`, `GoogleFeedback`, `BackgroundDetectionService`, `k2logcat` — отключают OTA, аналитику и фоновые логи. |
| **Лаунчеры и службы Mi** | `TvHome` (PatchWall), `TVLauncher`, `TVRecommendations`, `MiChannel`, `mitvplus`, `MiTVGallery`, `MiTVDream`, `TVManager`, `TVMusic`, `FloatingFrame`, `TvLock` — убирают PatchWall, рекламные рекомендации и неиспользуемые службы Mi. |
| **Предустановленное и промо** | `PlayAutoInstallConfig`, `Netflix`, `Primevideo`, `PlayGamesPano`, `VideosPano`, `Backdrop`, `RetailDisplay` — убирают предустановленные кинотеатры, промо и автоустановку. |
| **Неиспользуемые службы** | `CalendarProvider`, `ContactsProvider`, `SecureElement`, `DeskClock`, `iorapd`, `perfetto`, `traced`, `incidentd`, `mtk_dynamic_swappiness` — снижают фоновую нагрузку и потребление ОЗУ. |
| **Очистка памяти** | Дубликат `/vendor/etc/recovery.img` (освобождено 33 МБ) — освобождает место в `/vendor`. |

</details>

---

<a id="gallery"></a>

## Галерея · NinoHome 4.4.0

<table>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/01_about_android11.png" alt="Об устройстве Android 11" width="100%" /><br />
      <sub><b>О системе</b> — Android 11 · ядро 4.9.243+ · сборка <code>RTT2.211214.001.1065</code></sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/02_home_ninohome4.png" alt="Главный экран NinoHome 4.4.0" width="100%" /><br />
      <sub><b>NinoHome 4.4.0</b> — Избранные приложения и рекомендации</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/03_movies_filters.png" alt="Вкладка Фильмы и фильтры" width="100%" /><br />
      <sub><b>Вкладка «Фильмы»</b> — фильтры по кинотеатрам без повторяющихся карточек</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/04_home_apps_grid.png" alt="Сетка всех приложений" width="100%" /><br />
      <sub><b>Приложения</b> — Поиск, установка APK и сетка в восемь колонок</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/05_move_mode.png" alt="Режим перемещения приложений" width="100%" /><br />
      <sub><b>Перемещение</b> — Порядок приложений на главном экране</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/06_themes_settings.png" alt="Темы оформления в настройках" width="100%" /><br />
      <sub><b>Оформление</b> — Выбрана тема «Швейцарская ночь»</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/07_weather.png" alt="Погода Open-Meteo" width="100%" /><br />
      <sub><b>Погода</b> — Почасовой прогноз и осадки</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/08_screensaver.png" alt="Заставка NinoDream" width="100%" /><br />
      <sub><b>Заставка NinoDream</b> — Часы, дата и погода на фоне пейзажа</sub>
    </td>
  </tr>
</table>

---

<a id="specs"></a>

## Протестированное железо

> [!CAUTION]
> Перед прошивкой убедитесь, что модель телевизора (`L43M5-5ARUM`) и код платы (`nino`) точно совпадают. Не устанавливайте этот образ на другие диагонали или платы, отличные от `V57Y`.

| Компонент | Характеристики |
| :--- | :--- |
| **Модель** | Xiaomi Mi TV 4S 43" Russia (`L43M5-5ARUM`, SKU `ELA4528RU`, сборка РФ) |
| **Плата и код** | `nino` (`MiTV-MSSP1`), плата `MST148B_10ANQHT_18115` (`V57Y`, профиль `V57Y_28`) |
| **Матрица** | Проверено на BOE 43" 4K UHD 3840×2160 (`UD_VB1_8LANE_BOE_H10_43.ini`)[^3] |
| **Платформа и память** | MStar / MediaTek **M7322** (4× Cortex-A55), Mali-470 MP3, 2 ГБ ОЗУ |
| **Беспроводные модули** | MediaTek MT7668 Wi-Fi / Bluetooth |

---

<a id="installation"></a>

## Установка с флешки

**Перед началом**
- [ ] USB-флешка отформатирована в <kbd>FAT32</kbd> с таблицей разделов <kbd>MBR</kbd> (рекомендуется объём до 32 ГБ)
- [ ] Скачан нужный файл `MiTVUpgrade_6886.bin` (`wipedata` при переходе с Android 9 или `keepdata` для обновления Android 11)
- [ ] Контрольная сумма сверена в разделе [Проверка SHA-256](#checksums)

**Пошаговая установка**
1. Скопируйте `MiTVUpgrade_6886.bin` в **корневой каталог** флешки, не меняя имя файла.
2. **Выключите телевизор из розетки** и вставьте флешку в USB-порт телевизора.
3. Найдите физическую кнопку снизу корпуса прямо **под логотипом <kbd>MI</kbd>**, рядом с белым индикатором и ИК-приёмником.
4. **Зажмите и удерживайте эту кнопку**, после чего вставьте вилку обратно в розетку, не отпуская её.
5. Держите кнопку до появления синего экрана <kbd>Upgrading…</kbd>, затем отпустите.
6. Дождитесь завершения прошивки (**5–7 минут**).
7. После окончания **извлеките флешку** и дождитесь загрузки Android 11. Первый запуск после `wipedata` занимает **3–5 минут**.
8. Magisk 31.1 установится автоматически при первом запуске. Если появится окно о дополнительной настройке и перезагрузке, нажмите <kbd>Отмена (Cancel)</kbd>.

> [!WARNING]
> **Не отключайте питание во время экрана <kbd>Upgrading…</kbd>.** Прерывание прошивки может повредить системные разделы.

---

<a id="checksums"></a>

## Проверка контрольных сумм

Для **v1.7.5** используйте [отдельные суммы SHA-256](./releases/v1.7.5-SHA256SUMS.txt). Значения ниже и файл [`SHA256SUMS.txt`](SHA256SUMS.txt) относятся к **v1.7.3-perf**.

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

## Вопросы и откат

<details>
<summary><b>Как откатиться обратно на стоковый Android 9?</b></summary>

<br />

Поскольку раздел `MBOOT` не затрагивается, откат выполняется точно так же:
1. Подберите стоковый `MiTVUpgrade_6886.bin` для вашей точной модели и запишите его в корень флешки <kbd>FAT32</kbd> (<kbd>MBR</kbd>).
2. Отключите телевизор от розетки, вставьте флешку, зажмите кнопку под логотипом <kbd>MI</kbd> и включите питание до появления экрана <kbd>Upgrading…</kbd>.

</details>

<details>
<summary><b>Magisk просит выполнить дополнительную настройку и перезагрузиться — что нажимать?</b></summary>

<br />

Просто нажмите <kbd>Отмена (Cancel)</kbd>. Magisk 31.1 уже встроен в SAR ramdisk и работает из коробки без патчинга бинарника ядра.

</details>

<details>
<summary><b>Поддерживаются ли матрицы CSOT и другие панели платы V57Y?</b></summary>

<br />

Да. Прошивка протестирована на BOE 43" 4K UHD (`UD_VB1_8LANE_BOE_H10_43.ini`), но профили CSOT 43" (`pq_F1A`) и остальные панели платы `V57Y` также включены в сборку.

</details>

---

<a id="support"></a>

## Поддержать проект

Если порт оказался полезным и вы хотите поддержать дальнейшую разработку:

| Сеть | Адрес |
| :--- | :--- |
| **Bitcoin (BTC)** | `bc1p9hw3zsg6aqqjct0zhtfn8vqga7kf2j0uk53njqgcdk29w76jv5fsxz5t96` |
| **Ethereum (ETH)** | `0x9a1E4DBa47b5936b6800d4Ed747f13F36446C872` |
| **Solana (SOL)** | `2uwejiVRqYUuVV6kkcRa1AFoaQwGfqb6CG1R93u9mXmj` |
| **Hyperliquid** | `0x9a1E4DBa47b5936b6800d4Ed747f13F36446C872` |
| **TON** | `UQAXKr-WhuKkPcy4P0SUe3golvYKPbPJxuCNvMvcwffrkgLc` |

---

## Используемые компоненты

<dl>
  <dt>Базовая прошивка</dt>
  <dd>Xiaomi <code>machuca 1065</code> (Android TV 11 · Linux <code>4.9.243+</code>)</dd>
  <dt>Root</dt>
  <dt>Менеджер системы</dt>
  <dd>Oasis 1.1.0 (priv-app, швейцарская типографика)</dd>
  <dd><a href="https://github.com/topjohnwu/Magisk">Magisk</a> 31.1</dd>
  <dt>Шрифты и эмодзи</dt>
  <dd>Medeo v1.1.0 · Google Noto 3D Emoji</dd>
  <dt>Источники погоды и заставки</dt>
  <dd><a href="https://open-meteo.com/">Open-Meteo</a> · <a href="https://commons.wikimedia.org/">Wikimedia Commons</a></dd>
  <dt>Консольные утилиты</dt>
  <dd>Alpine BusyBox 1.37.0 (статическая сборка <code>armv7</code>)</dd>
</dl>

---

[^1]: Разделы `MBOOT` и `mmcblk0boot0` исключены из скрипта прошивки — заводской загрузчик остаётся нетронутым.
[^2]: Первый запуск после установки `wipedata` занимает 3–5 минут на инициализацию системных кэшей.
[^3]: Профили CSOT 43" (`pq_F1A`) и остальных панелей платы `V57Y` включены в сборку наряду с BOE 43".

<div align="center">
  <sub>Xiaomi Mi TV 4S 43" (<code>nino</code>) · <a href="#top">Наверх</a></sub>
</div>
