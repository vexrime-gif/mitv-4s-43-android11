<div align="center">

# Xiaomi Mi TV 4S 43" — Порт Android 11

**Кастомный порт Android 11 (`machuca 1065`) + Magisk 31.1 + NinoHome 4.0**  
для **Xiaomi Mi TV 4S 43" Russia (`L43M5-5ARUM` / `nino` / MStar M7322)**

<p>
  <img src="https://img.shields.io/badge/Android-11%20(API%2030)-3DDC84?style=for-the-badge&logo=android&logoColor=white" alt="Android 11" />
  <img src="https://img.shields.io/badge/Ядро-4.9.243+-FCC624?style=for-the-badge&logo=linux&logoColor=black" alt="Linux 4.9.243+" />
  <img src="https://img.shields.io/badge/Root-Magisk%2031.1-00AF9C?style=for-the-badge" alt="Magisk 31.1" />
  <img src="https://img.shields.io/badge/Лаунчер-NinoHome%204.0-7AA2F7?style=for-the-badge" alt="NinoHome 4.0" />
  <img src="https://img.shields.io/badge/Загрузчик-MBOOT%20не%20тронут-2EA043?style=for-the-badge" alt="MBOOT Untouched" />
</p>

[**🇬🇧 English Version (README.md)**](README.md) · **🇷🇺 Русский**

</div>

---

> [!IMPORTANT]
> **Безопасность загрузчика:** разделы `MBOOT` и `mmcblk0boot0` в прошивке **НЕ затрагиваются**. Родной загрузчик телевизора остаётся нетронутым — при желании всегда можно безопасно откатиться на стоковый Android 9 через USB-флешку. Все действия вы выполняете на свой страх и риск.

---

## Скачать прошивку

Выберите **один** из двух релизов ниже. В каждом релизе файл уже называется ровно **`MiTVUpgrade_6886.bin`** — переименовывать ничего не нужно:

| Сборка | Когда использовать | Размер | SHA-256 | Скачать |
| :--- | :--- | :---: | :--- | :---: |
| **`wipedata`** *(Чистая установка)* | **Обязательно при переходе со стокового Android 9.** Чисто сбрасывает `/data`. | 1.71 ГБ | `895d7ac3251281ff23a77ebad9a54c27d17fe4133f78f59856ec1a981b8c1aab` | [**Скачать `wipedata`**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.0-wipedata) |
| **`keepdata`** *(Обновление)* | Обновление поверх уже установленного порта Android 11 с сохранением всех данных и приложений. | 1.71 ГБ | `40487ffddf312116b0c1d1320aa536ce41c4801a8d4c60f64c15d9b5234e2c83` | [**Скачать `keepdata`**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.0-keepdata) |

---

## Протестированное железо

| Параметр | Значение |
| :--- | :--- |
| **Телевизор** | Xiaomi Mi TV 4S 43" Russia (`L43M5-5ARUM`, SKU `ELA4528RU`, сборка РФ) |
| **Устройство / плата** | `nino` (`MiTV-MSSP1`), плата `MST148B_10ANQHT_18115` (`V57Y`, профиль `V57Y_28`) |
| **Матрица** | BOE 43" 4K UHD 3840×2160 (`UD_VB1_8LANE_BOE_H10_43.ini`) — также включены профили CSOT 43" (`pq_F1A`) и остальные панели платы `V57Y` |
| **Железо** | MStar / MediaTek **M7322** (4× ARMv8 Cortex-A55), Mali-470 MP3, 2 ГБ ОЗУ, Wi-Fi/BT MT7668 |

---

## Сравнение со стоковым Android 9 (`nino 4768`)

| Параметр | Стоковый Android 9 | Порт Android 11 (`machuca 1065`) |
| :--- | :--- | :--- |
| **Система и ядро** | Android 9 (API 28) · Linux `4.9.118` | **Android 11 (API 30) · Linux `4.9.243+`** |
| **Root-доступ** | Нет | **Встроенный Magisk 31.1** (SAR ramdisk, ядро не модифицировано) |
| **Аппаратное шифрование (ARMv8 CE)** | Программная обработка на CPU | **4 активных модуля ядра** (`aes-ce-cipher`, `ghash-ce`, `sha1-ce`, `crc32-arm64`) — ускоряют VPN и HTTPS |
| **Лаунчер** | Тяжёлый PatchWall + Google TV с рекламой | **NinoHome 4.0** (`priv-app` + Cortex-A55 `speed` AOT): шрифт Medeo, 10 тем, умные рекомендации без дублей, фильтры кинотеатров, плавное перемещение плиток, погода и заставка |
| **Чистота системы и ОЗУ** | 40+ рекламных и фоновых сервисов (`TVManager`, `MiTVGallery`, `PatchWall` и др.) | **Вырезано >40 мусорных пакетов и демонов** (~415 МБ ОЗУ свободно, >250 МБ в системе) + системный `hosts`-блокер рекламы |
| **Плавность и 4K-видео** | Просадки и фризы в 4K | **Mali-470 зафиксирован на 600 МГц**, ZRAM 900 МБ LZ4 (`swappiness=60`, `page-cluster=0`), тюнинг SurfaceFlinger, ключ `hashKey_Merlin_RU.bin` (4K60 VP9/HEVC/AVC), стабильный Wi-Fi (`cubic` + `pfifo_fast`) |
| **Экран и HDMI 2.0** | Расширенный режим HDMI скрыт | **Разблокирован HDMI 2.0 Enhanced Mode** (4K 60Hz HDR / 10-bit) + цветовые матрицы BOE 43" на стабильной шине MIU от A11 |
| **Приложения Google и WebView** | Устаревшие версии 2020 года | **WebView 139** (`speed` AOT), свежие Google-подписанные Play Store, YouTube, GMS, Gboard TV, Katniss, GoogleTTS + компоненты HyperOS TV |
| **Сертификаты HTTPS** | Устаревшая база 2020 года | **189 актуальных корневых сертификатов** (Mozilla CA Bundle + AOSP 17 + валидные корни A11) в `/system` и `/tvconfig` |
| **Шрифты и геймпады** | Старый Roboto, базовые конфиги A9 | **Medeo v1.1.0** (`MedeoSans` + `MedeoMono`) + **Noto 3D Emoji** + **177 `keylayout` и 21 `idc` конфиг** (AOSP 17 + HyperOS TV) |

---

## Скриншоты

<table>
  <tr>
    <td width="50%">
      <img src="screenshots/01_about_android11.png" alt="Об устройстве — Android 11" width="100%" /><br />
      <sub><b>О системе:</b> Android 11, ядро 4.9.243+, сборка RTT2.211214.001.1065</sub>
    </td>
    <td width="50%">
      <img src="screenshots/02_home_ninohome4.png" alt="Главный экран NinoHome 4.0" width="100%" /><br />
      <sub><b>NinoHome 4.0:</b> главный экран, «Продолжить просмотр» и умные полки</sub>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="screenshots/03_movies_filters.png" alt="Вкладка Фильмы и фильтры сервисов" width="100%" /><br />
      <sub><b>Вкладка «Фильмы»:</b> чипы фильтрации по кинотеатрам без дубликатов</sub>
    </td>
    <td width="50%">
      <img src="screenshots/04_home_apps_grid.png" alt="Сетка всех приложений" width="100%" /><br />
      <sub><b>Без рекомендаций:</b> удобная 6-колоночная сетка «Все приложения»</sub>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="screenshots/05_move_mode.png" alt="Режим перемещения приложений" width="100%" /><br />
      <sub><b>Перемещение приложений (OLED Black):</b> чистый баннер и аккуратные стрелки</sub>
    </td>
    <td width="50%">
      <img src="screenshots/06_themes_settings.png" alt="Темы оформления в настройках" width="100%" /><br />
      <sub><b>Оформление:</b> 10 выверенных цветовых тем (Nino, HyperOS, Apple Glass, OLED Black и др.)</sub>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="screenshots/07_weather.png" alt="Экран погоды" width="100%" /><br />
      <sub><b>Погода Live:</b> Open-Meteo, 24-часовой график и прогноз на 5 дней</sub>
    </td>
    <td width="50%">
      <img src="screenshots/08_screensaver.png" alt="Заставка сна NinoDream" width="100%" /><br />
      <sub><b>Заставка NinoDream:</b> 16 встроенных 1080p пейзажей по времени суток + онлайн-галерея</sub>
    </td>
  </tr>
</table>

---

## Инструкция по прошивке

1. Отформатируйте USB-флешку в **FAT32** (таблица разделов MBR, желательно объёмом до 32 ГБ).
2. Скопируйте скачанный файл **`MiTVUpgrade_6886.bin`** (`wipedata` для перехода с Android 9 или `keepdata` для обновления Android 11) в **корень флешки** (имя файла менять нельзя).
3. Полностью **выключите телевизор из розетки** и вставьте флешку в USB-порт телевизора.
4. Найдите физическую кнопку снизу корпуса телевизора — прямо **под логотипом MI** (рядом с белым индикатором / ИК-приёмником).
5. Зажмите и **удерживайте эту кнопку**, и **не отпуская её**, вставьте вилку телевизора обратно в розетку.
6. Продолжайте держать кнопку, пока на экране не появится синее окно **`Upgrading…`** — как только оно появилось, кнопку можно отпустить.
7. Дождитесь окончания прошивки (обычно **5–7 минут**). **Не отключайте питание во время процесса!**
8. После завершения прошивки **вытащите флешку из телевизора** и дождитесь первой загрузки системы (первый запуск после `wipedata` занимает 3–5 минут).

### Как откатиться обратно на Android 9

Поскольку загрузчик `MBOOT` не затрагивается, для отката достаточно записать в корень FAT32-флешки файл прошивки Android 9 (`MiTVUpgrade_6886.bin`) и прошить его точно таким же способом через кнопку под логотипом MI.
