<div align="center">

# Xiaomi Mi TV 4S 43" · Порт Android 11

Android 11 (`machuca 1065`) с Magisk 31.1 и NinoHome 4.1 для **Xiaomi Mi TV 4S 43" Russia** (`L43M5-5ARUM` / `nino` / MStar M7322)

<p>
  <a href="#скачать-прошивку"><img src="https://img.shields.io/badge/Android-11%20(API%2030)-3DDC84?style=for-the-badge&logo=android&logoColor=white" alt="Android 11" /></a>
  <a href="#сравнение-android-9-и-android-11"><img src="https://img.shields.io/badge/Ядро-4.9.243+-FCC624?style=for-the-badge&logo=linux&logoColor=black" alt="Linux 4.9.243+" /></a>
  <a href="#скачать-прошивку"><img src="https://img.shields.io/badge/Root-Magisk%2031.1-00AF9C?style=for-the-badge" alt="Magisk 31.1" /></a>
  <a href="#скриншоты"><img src="https://img.shields.io/badge/Лаунчер-NinoHome%204.1-5B8DEF?style=for-the-badge" alt="NinoHome 4.1" /></a>
  <a href="#установка-с-флешки"><img src="https://img.shields.io/badge/MBOOT-Не%20тронут-2EA043?style=for-the-badge" alt="MBOOT Untouched" /></a>
</p>

[**🇬🇧 English (README.md)**](README.md) · **🇷🇺 Русский**

[Скачать](#скачать-прошивку) · [Скриншоты](#скриншоты) · [Сравнение](#сравнение-android-9-и-android-11) · [Установка](#установка-с-флешки) · [Проверка SHA-256](#проверка-контрольных-сумм) · [Поддержать](#поддержать-проект)

<br />

<img src="screenshots/02_home_ninohome4.png" alt="NinoHome 4.0 на Xiaomi Mi TV 4S 43" width="92%" />

</div>

---

> [!IMPORTANT]
> **Безопасность загрузчика:** разделы `MBOOT` и `mmcblk0boot0` в этой прошивке не изменяются и не прошиваются. Родной загрузчик телевизора остаётся нетронутым. Для восстановления сначала подберите USB-образ для точной модели. Все действия выполняются на свой страх и риск.

> [!WARNING]
> Проверено на L43M5-5ARUM (43″). На MSSP1 55″ сообщалось о перезапуске установки на 34%. Причина не подтверждена.

## Скачать прошивку

Скачайте четыре части одного релиза и объедините их по инструкции REASSEMBLE.txt. Итоговый файл должен называться `MiTVUpgrade_6886.bin`.

| Сборка | Назначение | Размер | SHA-256 | Релиз |
| :--- | :--- | :---: | :--- | :---: |
| **`wipedata`** | **Обязательно при переходе с Android 9.** Полностью очищает `/data`. | 1.73 ГБ | `6835535e17d1d9a17163b8a1a56b6686eff123a4c24d6a9c9ef178d63f4dbcaf` | [**Скачать `wipedata`**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.1-wipedata) |
| **`keepdata`** | Обновление поверх уже установленного порта Android 11 с сохранением приложений, аккаунтов и настроек. | 1.73 ГБ | `95aa78df906456088c54138b0d8080be1d1791be1afcc6309f7a8a7ce00a7962` | [**Скачать `keepdata`**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.1-keepdata) |

## Протестированное железо

| Компонент | Характеристики |
| :--- | :--- |
| **Модель** | Xiaomi Mi TV 4S 43" Russia (`L43M5-5ARUM`, SKU `ELA4528RU`, сборка РФ) |
| **Плата и код** | `nino` (`MiTV-MSSP1`), плата `MST148B_10ANQHT_18115` (`V57Y`, профиль `V57Y_28`) |
| **Матрица** | BOE 43" 4K UHD 3840x2160 (`UD_VB1_8LANE_BOE_H10_43.ini`). Профили CSOT 43" (`pq_F1A`) и остальные панели платы `V57Y` также включены. |
| **Платформа** | MStar / MediaTek **M7322** (4x Cortex-A55), Mali-470 MP3, 2 ГБ ОЗУ, Wi-Fi/BT MT7668 |

## Сравнение Android 9 и Android 11

| Параметр | Стоковый Android 9 (`nino 4768`) | Порт Android 11 (`machuca 1065`) |
| :--- | :--- | :--- |
| **ОС и ядро** | Android 9 (API 28), Linux `4.9.118` | **Android 11 (API 30), Linux `4.9.243+`** |
| **Root** | Нет | **Magisk 31.1** в SAR ramdisk (бинарник ядра не патчен) |
| **Аппаратное шифрование** | Только программно на CPU | **4 модуля ARMv8 CE** (`aes-ce-cipher`, `ghash-ce`, `sha1-ce`, `crc32-arm64`) ускоряют VPN и HTTPS |
| **Лаунчер** | Тяжёлый PatchWall + Google TV с рекламой | **NinoHome 4.1** (`priv-app`): автоматический язык системы (11 языков), четыре темы с разной геометрией, дедупликация рекомендаций, фильтры кинотеатров, сортировка приложений пультом, погода Open-Meteo, заставка 1080p |
| **Мусор и ОЗУ** | 40+ рекламных и фоновых служб (`TVManager`, `MiTVGallery`, `PatchWall` и др.) | **Удалено >40 пакетов и демонов** (~415 МБ ОЗУ свободно, >250 МБ в системе) + системный `hosts`-блокер рекламы |
| **4K-видео и настройка** | Просадки кадров и нехватка памяти в 4K | **Mali-470 зафиксирован на 600 МГц**, ZRAM 900 МБ LZ4 (`swappiness=60`, `page-cluster=0`), тюнинг SurfaceFlinger, ключ `hashKey_Merlin_RU.bin` (4K60 VP9/HEVC/AVC), стек Wi-Fi `cubic` + `pfifo_fast` |
| **Экран и HDMI 2.0** | Расширенный режим HDMI скрыт | **Разблокирован HDMI 2.0 Enhanced Mode** (4K 60Hz HDR / 10-bit) + цветовые матрицы BOE 43" на таблицах MIU от A11 |
| **Google и WebView** | Сборки 2020 года | **WebView 139** (`speed` AOT), Google-подписанные Play Store, YouTube, GMS, Gboard TV, Katniss, GoogleTTS и компоненты HyperOS TV |
| **Сертификаты HTTPS** | Устаревшая база 2020 года | **189 актуальных корневых CA** (Mozilla CA Bundle + AOSP 17 + действующие корни A11) в `/system` и `/tvconfig` |
| **Шрифты и геймпады** | Старый Roboto, базовые конфиги A9 | **Medeo v1.1.0** (`MedeoSans` + `MedeoMono`), **Noto 3D Emoji**, **177 `keylayout` и 21 `idc` конфиг** (AOSP 17 + HyperOS TV) |

<details>
<summary><b>Технические подробности: языки NinoHome 4.1, модули ядра и список удалённого</b></summary>

<br />

- **Локализация NinoHome 4.1 (11 языков):** интерфейс автоматически подстраивается под выбранный язык Android TV: русский, английский, украинский, французский, немецкий, испанский, итальянский, польский, турецкий, белорусский и казахский.
- **Аппаратные декодеры 4K:** в `/tvconfig/config/HASHKEY_SIGN/` встроен родной ключ `hashKey_Merlin_RU.bin` для стабильной работы аппаратных декодеров AVC, HEVC, VP9 (4K60), AAC и AC3.
- **Модули и утилиты:** `aes-ce-cipher.ko`, `ghash-ce.ko`, `sha1-ce.ko`, `crc32-arm64.ko` и статический BusyBox 1.37.0 в `/system/xbin` (67 апплетов).
- **Удалённые пакеты и демоны:** `updateservice` (OTA), `MiTVBiAnalytics`, `MiTVStat`, `MNetflixObserver`, `MiChannel`, `mitvplus`, `PlayAutoInstallConfig`, `Netflix`, `Primevideo`, `PlayGamesPano`, `VideosPano`, `Backdrop`, `GoogleFeedback`, `TVMusic`, `TVLauncher`, `TVRecommendations`, `TvHome` (PatchWall), `FloatingFrame`, `TvLock`, `BackgroundDetectionService`, `MiTVGallery`, `MiTVDream`, `TVManager`, `CalendarProvider`, `ContactsProvider`, `SecureElement`, `RetailDisplay`, `DeskClock`, `iorapd`, `perfetto`, `traced`, `incidentd`, `k2logcat`, `mtk_dynamic_swappiness`, дубликат `/vendor/etc/recovery.img` (33 МБ).

</details>

## Скриншоты

<table>
  <tr>
    <td width="50%">
      <img src="screenshots/01_about_android11.png" alt="Об устройстве Android 11" width="100%" /><br />
      <sub><b>О системе:</b> Android 11, ядро 4.9.243+, сборка RTT2.211214.001.1065</sub>
    </td>
    <td width="50%">
      <img src="screenshots/02_home_ninohome4.png" alt="Главный экран NinoHome 4.1" width="100%" /><br />
      <sub><b>NinoHome 4.1:</b> избранные приложения, «Продолжить просмотр» и полки сервисов</sub>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="screenshots/03_movies_filters.png" alt="Вкладка Фильмы и фильтры" width="100%" /><br />
      <sub><b>Вкладка «Фильмы»:</b> фильтры по кинотеатрам без повторяющихся карточек</sub>
    </td>
    <td width="50%">
      <img src="screenshots/04_home_apps_grid.png" alt="Сетка всех приложений" width="100%" /><br />
      <sub><b>Режим без рекомендаций:</b> 6-колоночная сетка «Все приложения» под избранным</sub>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="screenshots/05_move_mode.png" alt="Режим перемещения приложений" width="100%" /><br />
      <sub><b>Перемещение (OLED Black):</b> перестановка плиток стрелками пульта</sub>
    </td>
    <td width="50%">
      <img src="screenshots/06_themes_settings.png" alt="Темы оформления в настройках" width="100%" /><br />
      <sub><b>Настройки:</b> 10 цветовых тем (Nino, HyperOS, Apple Glass, OLED Black и др.)</sub>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="screenshots/07_weather.png" alt="Погода Open-Meteo" width="100%" /><br />
      <sub><b>Погода:</b> 24-часовой график температуры Open-Meteo и прогноз на 5 дней</sub>
    </td>
    <td width="50%">
      <img src="screenshots/08_screensaver.png" alt="Заставка NinoDream" width="100%" /><br />
      <sub><b>Заставка NinoDream:</b> 16 встроенных 1080p пейзажей по времени суток + онлайн-галерея</sub>
    </td>
  </tr>
</table>

## Установка с флешки

1. Отформатируйте USB-флешку в **FAT32** с таблицей разделов **MBR** (рекомендуется объём до 32 ГБ).
2. Скопируйте файл `MiTVUpgrade_6886.bin` (`wipedata` при переходе с Android 9 или `keepdata` при обновлении Android 11) в корень флешки, не меняя имя файла.
3. **Выключите телевизор из розетки** и вставьте флешку в USB-порт телевизора.
4. Найдите физическую кнопку снизу корпуса прямо **под логотипом `MI`**, рядом с белым индикатором и ИК-приёмником.
5. **Зажмите и удерживайте эту кнопку**, после чего вставьте вилку телевизора обратно в розетку, не отпуская кнопку.
6. Держите кнопку до появления синего экрана **`Upgrading…`**, затем отпустите.
7. Дождитесь завершения прошивки (**5–7 минут**). **Не отключайте питание во время процесса.**
8. После окончания прошивки **вытащите флешку** и дождитесь загрузки (первый запуск после `wipedata` занимает 3–5 минут).
9. Magisk 31.1 установится автоматически при первом запуске. Если при открытии Magisk выскочит окно про дополнительную настройку и перезагрузку, просто нажмите **Отмена (Cancel)**.

Для отката на Android 9 достаточно записать стоковый `MiTVUpgrade_6886.bin` в корень FAT32-флешки и повторить ту же процедуру с удержанием кнопки.

## Проверка контрольных сумм

Перед записью на флешку можно сверить SHA-256 скачанного файла:

```bash
# Linux / macOS
sha256sum MiTVUpgrade_6886.bin

# Windows (PowerShell)
Get-FileHash MiTVUpgrade_6886.bin -Algorithm SHA256
```

Актуальные суммы также хранятся в файле [`SHA256SUMS.txt`](SHA256SUMS.txt).

## Поддержать проект

Если порт оказался полезным и вы хотите поддержать разработку:

| Сеть | Адрес |
| :--- | :--- |
| **Bitcoin (BTC)** | `bc1p9hw3zsg6aqqjct0zhtfn8vqga7kf2j0uk53njqgcdk29w76jv5fsxz5t96` |
| **Ethereum (ETH)** | `0x9a1E4DBa47b5936b6800d4Ed747f13F36446C872` |
| **Solana (SOL)** | `2uwejiVRqYUuVV6kkcRa1AFoaQwGfqb6CG1R93u9mXmj` |
| **Hyperliquid** | `0x9a1E4DBa47b5936b6800d4Ed747f13F36446C872` |
| **TON** | `UQAXKr-WhuKkPcy4P0SUe3golvYKPbPJxuCNvMvcwffrkgLc` |

## Используемые компоненты

- Базовая прошивка: Xiaomi `machuca 1065` (Android TV 11, Linux `4.9.243+`)
- Root: [Magisk](https://github.com/topjohnwu/Magisk) 31.1
- Шрифты и эмодзи: Medeo v1.1.0, Google Noto 3D Emoji
- Источники погоды и заставки: [Open-Meteo](https://open-meteo.com/), [Wikimedia Commons](https://commons.wikimedia.org/)
- Консольные утилиты: Alpine BusyBox 1.37.0 (статическая сборка `armv7`)

