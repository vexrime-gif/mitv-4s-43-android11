<div align="center">

<a id="top"></a>

# Xiaomi Mi TV 4S 43" · Android 11

**`machuca 1065`** · Magisk 31.1 · NinoHome 4.5.1 · Xiaomi Mi TV 4S 43" Russia (`L43M5-5ARUM` / `nino`)

<p>
  <a href="https://github.com/vexrime-gif/mitv-4s-43-android11/releases"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/downloads/vexrime-gif/mitv-4s-43-android11/total?style=for-the-badge&label=v1.7.3-perf%20Lataukset&labelColor=24292F&color=0066CC&logo=github&logoColor=FFFFFF" /><img alt="v1.7.3-perf Lataukset" src="https://img.shields.io/github/downloads/vexrime-gif/mitv-4s-43-android11/total?style=for-the-badge&label=v1.7.3-perf%20Lataukset&labelColor=1D1D1F&color=0066CC&logo=github&logoColor=FFFFFF" /></picture></a>
  <a href="#comparison"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Android-11%20(API%2030)-15803D?style=for-the-badge&labelColor=24292F&logo=android&logoColor=4ADE80" /><img alt="Android 11" src="https://img.shields.io/badge/Android-11%20(API%2030)-15803D?style=for-the-badge&labelColor=1D1D1F&logo=android&logoColor=4ADE80" /></picture></a>
  <a href="#comparison"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Kernel-4.9.243%2B-4338CA?style=for-the-badge&labelColor=24292F&logo=linux&logoColor=A5B4FC" /><img alt="Linux 4.9.243+" src="https://img.shields.io/badge/Kernel-4.9.243%2B-4338CA?style=for-the-badge&labelColor=1D1D1F&logo=linux&logoColor=A5B4FC" /></picture></a>
  <a href="#downloads"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Magisk-31.1-0F766E?style=for-the-badge&labelColor=24292F" /><img alt="Magisk 31.1" src="https://img.shields.io/badge/Magisk-31.1-0F766E?style=for-the-badge&labelColor=1D1D1F" /></picture></a>
  <a href="#gallery"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/NinoHome-4.4.0-6D28D9?style=for-the-badge&labelColor=24292F" /><img alt="NinoHome 4.4.0" src="https://img.shields.io/badge/NinoHome-4.4.0-6D28D9?style=for-the-badge&labelColor=1D1D1F" /></picture></a>
</p>

<p>
  <a href="#downloads"><kbd> Lataukset </kbd></a>
  <a href="#changes"><kbd> Sisältö </kbd></a>
  <a href="#architecture"><kbd> Päivitys ja palautus </kbd></a>
  <a href="#comparison"><kbd> A9 vs. A11 </kbd></a>
  <a href="#gallery"><kbd> Galleria </kbd></a>
  <a href="#specs"><kbd> Tekniset tiedot </kbd></a>
  <a href="#installation"><kbd> Asennus </kbd></a>
  <a href="#checksums"><kbd> Tarkistussummat </kbd></a>
  <a href="#faq"><kbd> UKK </kbd></a>
  <a href="#support"><kbd> Tuki </kbd></a>
    ·  
  <a href="README.md">RU</a> / <a href="README.en.md">EN</a> / <a href="README.zh.md">ZH</a> / <b>FI</b>
</p>

<img src="screenshots/02_home_ninohome4.png" alt="NinoHome 4.4.0 Xiaomi Mi TV 4S 43 -televisiossa" width="100%" />

</div>

| ~415 MB RAM vapautettu | 4K60 HDR ja HDMI 2.0 | 40+ turhaa poistettu | MBOOT koskematon[^1] |
| :---: | :---: | :---: | :---: |
| >250 MB tallennustilaa vapautettu | Laitteistodekooderit ja 10-bit käytössä | Telemetria ja mainokset poistettu | Paluu Android 9:ään milloin tahansa |

> [!IMPORTANT]
> **Bootloaderin eheys.** Tämä laiteohjelmisto ei koske tai kirjoita `MBOOT`- tai `mmcblk0boot0`-osioita. Alkuperäinen bootloader pysyy täysin ennallaan, joten voit palata alkuperäiseen Android 9:ään USB:n kautta milloin tahansa. Asennus omalla vastuulla.

---

<a id="downloads"></a>

## Lataukset

### v1.7.5 · Esijulkaisu

> [!WARNING]
> **Vain mallille L43M5-5ARUM (nino).** Koko v1.7.5-laiteohjelmiston asennusta ei ole vielä testattu televisiossa. Varmuuskopioi tärkeät tiedot ennen asennusta.

| Lähtötilanne | v1.7.5-paketti | Vaikutus tietoihin |
| :--- | :--- | :--- |
| Tämä Android 11 -portti | [**keepdata**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.5-keepdata) | Säilyttää sovellukset, tilit ja asetukset |
| Android 9 tai puhdas asennus | [**wipedata**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.5-wipedata) | **Poistaa kaikki tiedot `/data`-osiosta** |

[Pelkkä käynnistyssovellus · APK](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/download/v1.7.5-keepdata/NinoHome-4.6.0.apk) · [Tarkista laiteohjelmisto](./tools/check_update.py) · [Julkaisutiedot ja testitulokset](./releases/v1.7.5.md) · [Version v1.7.5 SHA-256-tarkistussummat](./releases/v1.7.5-SHA256SUMS.txt)

- **NinoHome 4.6.0** näyttää tarkat osumat ensin, palauttaa kohdistuksen hakupainikkeeseen ja muistaa viimeksi käytetyn tulolähteen. Sovellusluettelo päivittyy nopeammin, koska muuttumattomien sovellusten tietoja käytetään uudelleen.
- **Varmenteet.** Android ja `tvconfig` käyttävät samoja 124 juurivarmennetta aiemman 189 sijaan. Lähteinä ovat Mozillan 3.12.2026 julkaisema varmennepaketti ja AOSP 17 QPR2.
- **Fontit.** Mukana on 1 067 uutta merkkiä ja kolme uutta Medeo Mono -leikkausta. Tietokoneella testattiin 3 972 Unicode 18 -emojiyhdistelmää.
- **Järjestelmä.** Käynnistys säilyttää käyttäjän animaatioasetukset ja siivoaa välimuistia vain, kun tallennustila on vähissä. Tiedostojärjestelmän metatiedot korjattiin osioiden `3rd_rw`, `factory_a` ja `tvservice` levykuvissa.
- Android ja ICU käyttävät nyt samoja 2026f-aikavyöhyketietoja. Kaikki 597 tunnistetta säilyvät.

### v1.7.3-perf · Vakaa julkaisu

Molemmat julkaisut sisältävät `MiTVUpgrade_6886.bin` -tiedoston. Tarkista SHA-256-tiiviste kohdasta [Tarkistussummat](#checksums) ennen USB-muistille kopiointia.

| Asennus | Suositeltu tilanne | Koko | Julkaisu |
| :--- | :--- | :---: | :---: |
| **`wipedata`** | **Pakollinen siirryttäessä Android 9:stä.** Tyhjentää `/data`-osion puhdasta asennusta varten.[^2] | 1,87 GiB | [<picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Lataa-v1.7.3-perf%20wipedata-0066CC?style=for-the-badge&labelColor=24292F&logo=github&logoColor=FFFFFF" /><img alt="Lataa v1.7.3-perf wipedata" src="https://img.shields.io/badge/Lataa-v1.7.3-perf%20wipedata-0066CC?style=for-the-badge&labelColor=1D1D1F&logo=github&logoColor=FFFFFF" /></picture>](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.3-perf-wipedata) |
| **`keepdata`** | **Jo asennetun Android 11 -portin päivitys.** Säilyttää sovellukset, tilit ja asetukset. | 1,86 GiB | [<picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Lataa-v1.7.3-perf%20keepdata-4338CA?style=for-the-badge&labelColor=24292F&logo=github&logoColor=FFFFFF" /><img alt="Lataa v1.7.3-perf keepdata" src="https://img.shields.io/badge/Lataa-v1.7.3-perf%20keepdata-4338CA?style=for-the-badge&labelColor=1D1D1F&logo=github&logoColor=FFFFFF" /></picture>](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.3-perf-keepdata) |

---

<a id="changes"></a>

## Mitä mukana · v1.7.3-perf

| Alue | Sisältö |
| :--- | :--- |
| **Järjestelmä** | Android 11 (`machuca 1065`), Magisk 31.1, NinoHome 4.5.1; mainokset ja yli 40 Xiaomi/Google-palvelua poistettu. |
| **Oasis** | Järjestelmänhallinta Oasis 1.1.0: muisti, välimuisti, prosessit, sovellukset ja autokäynnistys; sveitsiläinen typografia, tumma teema oletuksena. |
| **WebView** | `141.0.7390.122` + `TrichromeLibrary` 141: ES2-varakatkaisu, GPU-renderöinti Mali-470:llä; 158/160 vaativat GLES3:n. |
| **Fontit** | Noto Color Emoji 3.054 hakemistossa `/product/fonts`, korjattu `fonts.xml`, Medeo 1.1.0. |
| **Teemat** | 12 teemaa: vaaleat, tummat, puhdas OLED, sveitsiläinen ruudukko, Mono ja Bauhaus; taustakuvan tekijämerkintä on poistettu näytöltä; sovellusten bannerit pysyvät suorakaiteen muotoisina. |
| **Aika** | tzdata `2025c` (597 aikavyöhykettä), oletusvyöhyke `Europe/Moscow`; valittu vyöhyke säilyy ja kotinäytön kello päivittyy heti vyöhykkeen vaihdossa. |
| **Suorituskyky** | Aggressiivisempi `interactive`, 0.5× animaatiot, asetukset ja välimuistin siivutus heti käynnistyksessä; NinoHome käynnistyksen jälkeen: 1,85 % nykiviä, p50 5 ms. |
| **Asennus** | `wdt_enable 0` ennen kirjoitusta; `MBOOT`, `MBOOTB` ja `mmcblk0boot0` eivät koskaan kirjoitu. |
| **Yhteensopivuus** | 43″ nino; 5ARU/55″ testien edetessä. |

---

<a id="architecture"></a>

## Päivitys- ja palautusvirta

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
    A9("<b>Alkuperäinen Android 9</b><br/>nino 4768"):::muted
    A11("<b>Android 11 -portti</b><br/>Nykyinen asennus"):::muted

    WIPE(["<b>wipedata</b><br/>Puhdas asennus · tyhjentää /data"]):::blue
    KEEP(["<b>keepdata</b><br/>Päivitys paikallaan · säilyttää /data"]):::indigo

    FLASH("<b>USB-asennus · FAT32 MBR</b><br/>MiTVUpgrade_6886.bin<br/>Pidä MI-painiketta + virta"):::hub

    SYS("<b>Android 11 · machuca 1065</b><br/>Magisk 31.1 · NinoHome 4.5.1"):::green
    SAFE(["<b>MBOOT koskematon</b><br/>Paluu alkuperäiseen A9:ään milloin tahansa"]):::teal

    A9 --> WIPE
    A11 --> KEEP
    WIPE --> FLASH
    KEEP --> FLASH
    FLASH --> SYS
    FLASH -.->|"Bootloader ohitettu"| SAFE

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

| Alue | Alkuperäinen Android 9 (`nino 4768`) | Android 11 -portti (`machuca 1065`) |
| :--- | :--- | :--- |
| **Käyttöjärjestelmä ja ydin** | Android 9 (API 28), Linux `4.9.118` | **Android 11 (API 30), Linux `4.9.243+`** |
| **Root** | Ei | **Magisk 31.1** SAR-ramdiskissa (alkuperäinen ydinbinääri koskematon) |
| **Laitteistosalaus** | Vain ohjelmistopohjainen CPU-salaus | **4 ARMv8 CE -moduulia** (`aes-ce-cipher`, `ghash-ce`, `sha1-ce`, `crc32-arm64`) nopeampaan VPN- ja HTTPS-käyttöön |
| **Käynnistin** | PatchWall ja mainospainotteinen Google TV | **NinoHome 4.5.1** (`priv-app`): seuraa Android TV:n järjestelmäkieltä (11 kieltä), 12 teemaa eri asetteluilla, duplikaatit poistava Watch Next, palvelusuodattimet, sovellusten järjestely kaukosäätimellä, Open-Meteo-sää, 1080p-näytönsäästäjä |
| **Turhat palvelut ja RAM** | Yli 40 telemetria-, mainos- ja taustapalvelua (`TVManager`, `MiTVGallery`, `PatchWall` ym.) | **Yli 40 pakettia ja taustaprosessia poistettu** (~415 MB RAM vapautettu, >250 MB tallennustilaa) sekä järjestelmän `hosts`-mainos- ja telemetriasuodatus |
| **4K-toisto ja viritys** | 4K-kuvan nykimistä ja muistin jumittumista | **Mali-470 lukittu 600 MHz:iin**, ZRAM 900 MB LZ4 (`swappiness=60`, `page-cluster=0`), SurfaceFlinger-viritys, `hashKey_Merlin_RU.bin`-laitteistodekooderit (4K60 VP9/HEVC/AVC), `cubic` + `pfifo_fast` -Wi-Fi-pino |
| **Näyttö ja HDMI 2.0** | HDMI Enhanced Mode piilotettu | **HDMI 2.0 Enhanced Mode avattu** (4K 60Hz HDR / 10-bit) + BOE 43" -värimatriisit A11 MIU -tauluilla |
| **Google-sovellukset ja WebView** | Vuoden 2020 järjestelmäversiot | **WebView 141** + **TrichromeLibrary 141**, Google-allekirjoitettu Play Store, YouTube, GMS, Gboard TV, Katniss, GoogleTTS ja HyperOS TV -komponentit |
| **Juurivarmenteet** | Vanhentuneet vuoden 2020 varmenteet | **189 ajantasaista juurivarmennetta** (Mozilla CA Bundle + AOSP 17 + kelvolliset A11-juuret) hakemistoissa `/system` ja `/tvconfig` |
| **Fontit ja ohjaimet** | Vanha Roboto, perus-A9-näppäinasettelut | **Medeo v1.1.0** (`MedeoSans` + `MedeoMono`), **Noto 3D Emoji** ja **177 näppäinasettelua + 21 IDC-määritystä** (AOSP 17 + HyperOS TV) |

<details>
<summary><b>Tekniset yksityiskohdat — ytimen viritys, lokalisointi, dekooderit ja poistetut paketit</b></summary>

<br />

**Lisätty ja muutettu:**
- **Root:** Magisk 31.1 SAR-ramdiskissa; alkuperäinen ydinbinääri on koskematon.
- **Salaus:** 4 ARMv8 CE -moduulia (`aes-ce-cipher`, `ghash-ce`, `sha1-ce`, `crc32-arm64`) VPN:ää ja HTTPS:ää varten.
- **Käynnistin:** NinoHome 4.5.1 (`priv-app`) — 11 kieltä, 12 teemaa, duplikaatit poistava Watch Next, palvelusuodattimet, järjestely kaukosäätimellä, Open-Meteo-sää, 1080p-näytönsäästäjä.
- **Muisti ja GPU:** Mali-470 lukittu 600 MHz:iin; 900 MB LZ4 ZRAM (`swappiness=60`, `page-cluster=0`); SurfaceFlinger-viritys.
- **Verkko:** `cubic` + `pfifo_fast` -Wi-Fi-pino.
- **Näyttö:** HDMI 2.0 Enhanced Mode (4K 60Hz HDR / 10-bit); BOE 43" -värimatriisit A11 MIU -tauluilla.
- **Google:** WebView 141 + TrichromeLibrary 141, Play Store, YouTube, GMS, Gboard TV, Katniss, GoogleTTS, HyperOS TV -komponentit.
- **Varmenteet:** 189 juurivarmennetta (Mozilla CA Bundle + AOSP 17 + A11) hakemistoissa `/system` ja `/tvconfig`.
- **Fontit ja syöte:** Medeo v1.1.0, Noto 3D Emoji, 177 näppäinasettelua ja 21 IDC-määritystä.
- **4K-dekooderit:** `hashKey_Merlin_RU.bin` hakemistossa `/tvconfig/config/HASHKEY_SIGN/`.

```diff
- Kernel 4.9.118 · Software CPU crypto · Stock dynamic GPU/ZRAM
+ Kernel 4.9.243+ · ARMv8 CE (aes-ce-cipher, ghash-ce, sha1-ce, crc32-arm64)
+ Mali-470 locked @ 600 MHz · 900 MB LZ4 ZRAM (swappiness=60, page-cluster=0)
+ SurfaceFlinger tuning · cubic + pfifo_fast Wi-Fi stack · BusyBox 1.37.0 (67 applets)
```

<dl>
  <dt>NinoHome 4.5.1 -lokalisointi (11 kieltä)</dt>
  <dd>Vaihtuu automaattisesti Android TV:n järjestelmäasetusten mukana: englanti, venäjä, ukraina, ranska, saksa, espanja, italia, puola, turkki, valkovenäjä ja kazakki.</dd>
  <dt>Laitteistopohjaiset 4K-dekooderit</dt>
  <dd>Sisältää alkuperäisen <code>hashKey_Merlin_RU.bin</code> -tiedoston hakemistossa <code>/tvconfig/config/HASHKEY_SIGN/</code> vakaaseen laitteistopohjaiseen AVC-, HEVC-, VP9 (4K60)-, AAC- ja AC3-toistoon.</dd>
  <dt>Typografia ja komentotulkki</dt>
  <dd><code>MedeoSans</code> + <code>MedeoMono</code> (Medeo v1.1.0), Google Noto 3D Emoji ja staattinen <code>armv7</code> BusyBox 1.37.0 hakemistossa <code>/system/xbin</code>.</dd>
</dl>

**Poistettu (yli 40 pakettia ja taustaprosessia):**

| Luokka | Poistetut paketit ja taustaprosessit |
| :--- | :--- |
| **OTA, telemetria ja lokit** | `updateservice`, `MiTVBiAnalytics`, `MiTVStat`, `MNetflixObserver`, `GoogleFeedback`, `BackgroundDetectionService`, `k2logcat` — poistaa OTA-päivitykset, analytiikan ja taustalokit. |
| **Käynnistimet ja Mi-palvelut** | `TvHome` (PatchWall), `TVLauncher`, `TVRecommendations`, `MiChannel`, `mitvplus`, `MiTVGallery`, `MiTVDream`, `TVManager`, `TVMusic`, `FloatingFrame`, `TvLock` — poistaa PatchWallin, suositukset ja käyttämättömät Mi-palvelut. |
| **Esiasennetut ja mainokset** | `PlayAutoInstallConfig`, `Netflix`, `Primevideo`, `PlayGamesPano`, `VideosPano`, `Backdrop`, `RetailDisplay` — poistaa mukana tulevat suoratoistosovellukset, mainokset ja automaattiasennuksen. |
| **Käyttämättömät järjestelmäprosessit** | `CalendarProvider`, `ContactsProvider`, `SecureElement`, `DeskClock`, `iorapd`, `perfetto`, `traced`, `incidentd`, `mtk_dynamic_swappiness` — vähentää taustakuormaa ja RAM-käyttöä. |
| **Tallennustilan siivous** | Ylimääräinen `/vendor/etc/recovery.img` (33 MB vapautettu) — vapauttaa tilaa `/vendor`-osiossa. |

</details>

---

<a id="gallery"></a>

## Galleria · NinoHome 4.4.0

<table>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/01_about_android11.png" alt="Android 11 -tietoja laitteesta" width="100%" /><br />
      <sub><b>Järjestelmätiedot</b> — Android 11 · Kernel 4.9.243+ · Build <code>RTT2.211214.001.1065</code></sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/02_home_ninohome4.png" alt="NinoHome 4.4.0 -aloitusnäyttö" width="100%" /><br />
      <sub><b>NinoHome 4.4.0</b> — Kiinnitetyt sovellukset ja suositukset</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/03_movies_filters.png" alt="Elokuvat-välilehti ja palvelusuodattimet" width="100%" /><br />
      <sub><b>Elokuvat</b> — suoratoistopalveluiden suodattimet ja duplikaatit poistettu</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/04_home_apps_grid.png" alt="Kaikki sovellukset -ruudukko" width="100%" /><br />
      <sub><b>Sovellukset</b> — Haku, APK-asennus ja kahdeksan sarakkeen ruudukko</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/05_move_mode.png" alt="Sovellusten järjestelytila" width="100%" /><br />
      <sub><b>Siirtotila</b> — Kiinnitettyjen sovellusten järjestäminen kaukosäätimellä</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/06_themes_settings.png" alt="NinoHome 4.4.0 -teema-asetukset" width="100%" /><br />
      <sub><b>Ulkoasu</b> — Swiss Night -teema valittuna</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/07_weather.png" alt="Sääpaneeli" width="100%" /><br />
      <sub><b>Sää</b> — Tuntiennuste ja sademäärä</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/08_screensaver.png" alt="NinoDream-näytönsäästäjä" width="100%" /><br />
      <sub><b>NinoDream</b> — Kello, päivämäärä ja sää maisemakuvan päällä</sub>
    </td>
  </tr>
</table>

---

<a id="specs"></a>

## Tekniset tiedot

> [!CAUTION]
> Varmista television tarkka malli (`L43M5-5ARUM`) ja piirilevyn koodinimi (`nino`) ennen asennusta. Älä asenna tätä versiota muihin näyttökokoihin tai muihin kuin `V57Y`-emolevyihin.

| Komponentti | Määritys |
| :--- | :--- |
| **Malli** | Xiaomi Mi TV 4S 43" Russia (`L43M5-5ARUM`, SKU `ELA4528RU`) |
| **Emolevy ja koodinimi** | `nino` (`MiTV-MSSP1`), emolevy `MST148B_10ANQHT_18115` (`V57Y`, profiili `V57Y_28`) |
| **Näyttöpaneeli** | Varmistettu BOE 43" 4K UHD 3840×2160 (`UD_VB1_8LANE_BOE_H10_43.ini`)[^3] |
| **Järjestelmäpiiri ja muisti** | MStar / MediaTek **M7322** (4× Cortex-A55), Mali-470 MP3, 2 GB RAM |
| **Langaton** | MediaTek MT7668 Wi-Fi / Bluetooth |

---

<a id="installation"></a>

## Asennus

**Tarkistuslista ennen asennusta**
- [ ] USB-muisti alustettu <kbd>FAT32</kbd>-tiedostojärjestelmään ja <kbd>MBR</kbd>-osiotauluun (suositus 32 GB tai pienempi)
- [ ] Oikea `MiTVUpgrade_6886.bin` ladattu (`wipedata` Android 9:stä siirryttäessä tai `keepdata` Android 11:tä päivitettäessä)
- [ ] SHA-256 tarkistettu kohdasta [Tarkistussummat](#checksums)

**Asennusvaiheet**
1. Kopioi `MiTVUpgrade_6886.bin` USB-muistin **juurihakemistoon** nimeämättä sitä uudelleen.
2. **Irrota televisio pistorasiasta**, kytke USB-muisti television USB-porttiin.
3. Etsi television **alaosassa <kbd>MI</kbd>-logon alla** oleva painike valkoisen LEDin ja infrapunavastaanottimen vierestä.
4. **Paina painike pohjaan** ja kytke virtajohto takaisin painiketta vapauttamatta.
5. Pidä painiketta painettuna, kunnes sininen <kbd>Upgrading…</kbd> -näyttö ilmestyy, ja vapauta se.
6. Odota **5–7 minuuttia**, kunnes asennus valmistuu.
7. Kun asennus on valmis, **irrota USB-muisti** ja anna Android 11:n käynnistyä. Ensimmäinen käynnistys `wipedata`-asennuksen jälkeen kestää **3–5 minuuttia**.
8. Magisk 31.1 asentuu automaattisesti ensimmäisellä käynnistyksellä. Jos *"Additional Setup"* / uudelleenkäynnistys -valinta tulee näkyviin, paina <kbd>Cancel</kbd>.

> [!WARNING]
> **Älä katkaise virtaa, kun <kbd>Upgrading…</kbd> on käynnissä.** Virran katkeaminen asennuksen aikana voi jättää järjestelmäosiot puutteellisiksi.

---

<a id="checksums"></a>

## Tarkistussummat

Käytä versiolle **v1.7.5** [erillisiä SHA-256-tarkistussummia](./releases/v1.7.5-SHA256SUMS.txt). Alla olevat arvot ja tiedosto [`SHA256SUMS.txt`](SHA256SUMS.txt) koskevat versiota **v1.7.3-perf**.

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

## UKK ja palautus

<details>
<summary><b>Miten palaan alkuperäiseen Android 9:ään?</b></summary>

<br />

Koska `MBOOT`-osioon ei kosketa, palautus tehdään täsmälleen samalla USB-menettelyllä:
1. Sijoita alkuperäinen Android 9 -tiedosto `MiTVUpgrade_6886.bin` <kbd>FAT32</kbd> (<kbd>MBR</kbd>) -USB-muistin juureen.
2. Irrota televisio pistorasiasta, kytke USB-muisti, pidä <kbd>MI</kbd>-logon alla olevaa painiketta painettuna ja kytke virta takaisin, kunnes <kbd>Upgrading…</kbd> ilmestyy.

</details>

<details>
<summary><b>Magisk näyttää "Additional Setup" / uudelleenkäynnistys -valinnan — mitä teen?</b></summary>

<br />

Paina <kbd>Cancel</kbd>. Magisk 31.1 on valmiiksi integroitu SAR-ramdiskiin ja toimii ilman alkuperäisen ydinbinäärin muokkaamista.

</details>

<details>
<summary><b>Tuetaanko muita kuin BOE-näyttöpaneeleita?</b></summary>

<br />

Kyllä. BOE 43" 4K UHD -paneelin (`UD_VB1_8LANE_BOE_H10_43.ini`) lisäksi laiteohjelmisto sisältää CSOT 43" (`pq_F1A`) -profiilin ja muita `V57Y`-paneeliprofiileja.

</details>

---

<a id="support"></a>

## Tuki

Jos tästä portista on hyötyä ja haluat tukea sen kehitystä:

| Verkko | Osoite |
| :--- | :--- |
| **Bitcoin (BTC)** | `bc1p9hw3zsg6aqqjct0zhtfn8vqga7kf2j0uk53njqgcdk29w76jv5fsxz5t96` |
| **Ethereum (ETH)** | `0x9a1E4DBa47b5936b6800d4Ed747f13F36446C872` |
| **Solana (SOL)** | `2uwejiVRqYUuVV6kkcRa1AFoaQwGfqb6CG1R93u9mXmj` |
| **Hyperliquid** | `0x9a1E4DBa47b5936b6800d4Ed747f13F36446C872` |
| **TON** | `UQAXKr-WhuKkPcy4P0SUe3golvYKPbPJxuCNvMvcwffrkgLc` |

---

## Tekijät

<dl>
  <dt>Pohjalaiteohjelmisto</dt>
  <dd>Xiaomi <code>machuca 1065</code> (Android TV 11 · Linux <code>4.9.243+</code>)</dd>
  <dt>Root-kehys</dt>
  <dd><a href="https://github.com/topjohnwu/Magisk">Magisk</a> 31.1</dd>
  <dt>Typografia ja emoji</dt>
  <dd>Medeo v1.1.0 · Google Noto 3D Emoji</dd>
  <dt>Sää- ja näytönsäästäjäsyötteet</dt>
  <dd><a href="https://open-meteo.com/">Open-Meteo</a> · <a href="https://commons.wikimedia.org/">Wikimedia Commons</a></dd>
  <dt>Shell-työkalut</dt>
  <dd>Alpine BusyBox 1.37.0 (staattinen <code>armv7</code>)</dd>
</dl>

---

[^1]: `MBOOT` ja `mmcblk0boot0` on jätetty asennusskriptin ulkopuolelle, joten alkuperäinen bootloader pysyy koskemattomana.
[^2]: Ensimmäinen käynnistys `wipedata`-asennuksen jälkeen kestää 3–5 minuuttia järjestelmän välimuistien alustuksen vuoksi.
[^3]: CSOT 43" (`pq_F1A`) ja muut `V57Y`-paneeliprofiilit toimitetaan BOE 43":n rinnalla.

<div align="center">
  <sub>Xiaomi Mi TV 4S 43" (<code>nino</code>) · <a href="#top">Takaisin alkuun</a></sub>
</div>
