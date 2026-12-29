<div align="center">

<a id="top"></a>

# Xiaomi Mi TV 4S 43″ · Android 11

**`v1.7.5`** · `machuca 1065` · Linux `4.9.243+` · Magisk `31.1` · NinoHome `4.6.0` · `L43M5-5ARUM` (`nino`)

<p>
  <a href="https://github.com/vexrime-gif/mitv-4s-43-android11/releases"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/downloads/vexrime-gif/mitv-4s-43-android11/total?style=flat-square&label=v1.7.5%20Lataukset&labelColor=1F242C&color=2563EB" /><img alt="v1.7.5 Lataukset" src="https://img.shields.io/github/downloads/vexrime-gif/mitv-4s-43-android11/total?style=flat-square&label=v1.7.5%20Lataukset&labelColor=E5E7EB&color=2563EB" /></picture></a>
  <a href="#inside"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Android-11%20(API%2030)-16A34A?style=flat-square&labelColor=1F242C" /><img alt="Android 11" src="https://img.shields.io/badge/Android-11%20(API%2030)-16A34A?style=flat-square&labelColor=E5E7EB" /></picture></a>
  <a href="#inside"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Magisk-31.1-0D9488?style=flat-square&labelColor=1F242C" /><img alt="Magisk 31.1" src="https://img.shields.io/badge/Magisk-31.1-0D9488?style=flat-square&labelColor=E5E7EB" /></picture></a>
  <a href="#gallery"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/NinoHome-4.6.0-7C3AED?style=flat-square&labelColor=1F242C" /><img alt="NinoHome 4.6.0" src="https://img.shields.io/badge/NinoHome-4.6.0-7C3AED?style=flat-square&labelColor=E5E7EB" /></picture></a>
</p>

<p>
  <a href="#downloads">Lataa</a> ·
  <a href="#inside">Sisältö</a> ·
  <a href="#gallery">Kuvat</a> ·
  <a href="#installation">Asennus</a> ·
  <a href="#checksums">SHA-256</a> ·
  <a href="#faq">UKK</a> ·
  <a href="#support">Tuki</a>
  &nbsp;&nbsp;|&nbsp;&nbsp;
  <a href="README.md">RU</a> · <a href="README.en.md">EN</a> · <a href="README.zh.md">ZH</a> · <b>FI</b>
</p>

<img src="screenshots/02_home_ninohome4.png" alt="NinoHome Xiaomi Mi TV 4S 43" width="100%" />

</div>

| ~415 Mt vapaata RAM-muistia | 4K60 HDR · HDMI 2.0 | 40+ palvelua poistettu | MBOOT koskematon |
| :---: | :---: | :---: | :---: |
| >250 Mt vapautettu järjestelmästä | Laitteistodekooderit ja 10-bit | Ei mainoksia tai telemetriaa | Paluu Android 9:ään milloin tahansa |

---

<a id="downloads"></a>

## Lataa · v1.7.5

Molemmat julkaisut sisältävät tiedoston `MiTVUpgrade_6886.bin` mallille **Xiaomi Mi TV 4S 43″ Russia (`L43M5-5ARUM` / `nino`)**. Älä asenna ilman `M`-merkintää olevaan `L43M5-5ARU`-malliin tai muille emolevyille.

| Versio | Milloin valita | Koko | Lataa |
| :--- | :--- | :---: | :---: |
| **`wipedata`** | Päivitys Android 9:stä tai puhdas asennus (**tyhjentää `/data`**) | 1,87 GiB | [**v1.7.5-wipedata**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.5-wipedata) |
| **`keepdata`** | Nykyisen Android 11 -portin päivitys (säilyttää sovellukset ja asetukset) | 1,86 GiB | [**v1.7.5-keepdata**](https://github.com/vexrime-gif/mitv-4s-43-android11/releases/tag/v1.7.5-keepdata) |

[Tarkista tiedosto ennen asennusta](./tools/check_update.py) · [Muutosloki v1.7.5](./releases/v1.7.5.md) · [SHA-256-tarkistussummat](#checksums)

### Uutta versiossa v1.7.5

- **NinoHome 4.6.0** — tarkat osumat ensin nimellä ja pakettinimellä haettaessa, kohdistuksen palautus hakupainikkeeseen, viimeksi valitun HDMI/TV-tulon muisti, nopeampi sovelluslistan välimuisti, 180 synkronoitua merkkijonoa 11 kielellä.
- **TLS-varmenteet** — Android ja `tvconfig` jakavat 124 ajantasaista juurivarmennetta (Mozilla 3.12.2026 + AOSP 17 QPR2).
- **Fontit ja aikavyöhykkeet** — `+1 067` symbolia (Noto Sans Symbols 2), kolme uutta Medeo Mono -leikkausta, Noto 3D Emoji 3.054 sekä `2026f`-aikavyöhykkeet Androidille ja ICU:lle (597 vyöhykettä).
- **Järjestelmä** — animaationopeus säilyy käynnistyksessä, välimuisti tyhjennetään vain vapaan tilan alittaessa 384 MiB, `3rd_rw`-, `factory_a`- ja `tvservice`-metatiedot korjattu ja Oasisin SELinux-tunnisteet palautettu.

---

<a id="inside"></a>

## Sisältö · Android 9 vs. Android 11

| Osa-alue | Alkuperäinen Android 9 (`nino 4768`) | Android 11 -portti (`v1.7.5`) |
| :--- | :--- | :--- |
| **Käyttöjärjestelmä** | Android 9 (API 28), Linux `4.9.118` | **Android 11 (API 30), Linux `4.9.243+`** (`machuca 1065`) |
| **Root ja työkalut** | Ei | **Magisk 31.1** SAR-ramdiskissä (ytimen binääri koskematon) + **Oasis 1.1.0** + BusyBox 1.37.0 |
| **Laitteistosalaus** | Vain CPU-ohjelmisto | **4 ARMv8 CE -moduulia** (`aes-ce-cipher`, `ghash-ce`, `sha1-ce`, `crc32-arm64`) |
| **Käynnistysohjelma** | PatchWall + Google TV -mainokset | **NinoHome 4.6.0** (`priv-app`): 11 kieltä, 20 teemaa, suoratoistosuodattimet, Open-Meteo-sää, 1080p-näytönsäästäjä |
| **RAM ja siivous** | 40+ Xiaomi/Google-palvelua | **Yli 40 pakettia ja taustapalvelua poistettu** (~415 Mt RAM vapaana) + `hosts`-esto |
| **4K ja grafiikka** | 4K-kuvan nykiminen | **Mali-470 @ 600 MHz**, 900 Mt LZ4 ZRAM, `hashKey_Merlin_RU.bin` (4K60 VP9/HEVC/AVC), `cubic` + `pfifo_fast` Wi-Fi |
| **Näyttö ja HDMI** | Laajennettu tila piilotettu | **HDMI 2.0 Enhanced Mode** (4K 60Hz HDR / 10-bit), BOE 43″ ja CSOT 43″ (`V57Y`) -paneeliprofiilit |
| **Google ja WebView** | Vuoden 2020 versiot | **WebView 141** + `TrichromeLibrary 141` (ES2-varatila Mali-470:lle), Play Kauppa, YouTube, GMS, Gboard TV |
| **TLS, fontit ja ohjaimet** | 2020-varmenteet, vanha Roboto | **124 juurivarmennetta**, **tzdata 2026f**, **Medeo 1.1.0**, **Noto 3D Emoji**, **177 keylayout + 21 IDC** |

<details>
<summary><b>Poistetut palvelut (40+) ja testattu laitteisto</b></summary>

<br />

**Poistetut paketit ja prosessit:**
- **OTA, telemetria ja lokit:** `updateservice`, `MiTVBiAnalytics`, `MiTVStat`, `MNetflixObserver`, `GoogleFeedback`, `BackgroundDetectionService`, `k2logcat`.
- **Mi-palvelut:** `TvHome` (PatchWall), `TVLauncher`, `TVRecommendations`, `MiChannel`, `mitvplus`, `MiTVGallery`, `MiTVDream`, `TVManager`, `TVMusic`, `FloatingFrame`, `TvLock`.
- **Esiasennetut ja mainokset:** `PlayAutoInstallConfig`, `Netflix`, `Primevideo`, `PlayGamesPano`, `VideosPano`, `Backdrop`, `RetailDisplay`.
- **Tarpeettomat taustaprosessit:** `CalendarProvider`, `ContactsProvider`, `SecureElement`, `DeskClock`, `iorapd`, `perfetto`, `traced`, `incidentd`, `mtk_dynamic_swappiness`, kaksoiskappale `/vendor/etc/recovery.img` (−33 Mt).

**Testattu laitteisto:**
- **Malli:** Xiaomi Mi TV 4S 43″ Russia (`L43M5-5ARUM`, SKU `ELA4528RU`)
- **Emolevy:** `nino` (`MiTV-MSSP1`), `MST148B_10ANQHT_18115` (`V57Y`, profiili `V57Y_28`)
- **Paneeli:** BOE 43″ 4K UHD (`UD_VB1_8LANE_BOE_H10_43.ini`); CSOT 43″ (`pq_F1A`) ja muut `V57Y`-profiilit mukana
- **Piiri ja yhteydet:** MStar / MediaTek **M7322** (4× Cortex-A55), Mali-470 MP3, 2 Gt RAM, MT7668 Wi-Fi/BT

</details>

---

<a id="gallery"></a>

## Kuvat

<table>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/01_about_android11.png" alt="Android 11 järjestelmätiedot" width="100%" /><br />
      <sub><b>Järjestelmätiedot</b> — Android 11 · ydin 4.9.243+ · <code>RTT2.211214.001.1065</code></sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/02_home_ninohome4.png" alt="NinoHome aloitusnäyttö" width="100%" /><br />
      <sub><b>Aloitusnäyttö</b> — suosikkisovellukset ja suositukset</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/03_movies_filters.png" alt="Elokuvat-välilehti" width="100%" /><br />
      <sub><b>Elokuvat</b> — palvelusuodattimet ilman kaksoiskappaleita</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/04_home_apps_grid.png" alt="Sovellusruudukko" width="100%" /><br />
      <sub><b>Sovellukset</b> — haku, APK-asennus ja 8 sarakkeen ruudukko</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/05_move_mode.png" alt="Sovellusten järjestäminen" width="100%" /><br />
      <sub><b>Järjestelytila</b> — järjestys kaukosäätimellä</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/06_themes_settings.png" alt="Teema-asetukset" width="100%" /><br />
      <sub><b>Ulkoasu</b> — 20 teemaa, Swiss Night valittuna</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/07_weather.png" alt="Sääennuste" width="100%" /><br />
      <sub><b>Sää</b> — tuntiennuste ja sademäärä (Open-Meteo)</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/08_screensaver.png" alt="NinoDream-näytönsäästäjä" width="100%" /><br />
      <sub><b>NinoDream</b> — kello, päivämäärä ja sää maisemakuvan päällä</sub>
    </td>
  </tr>
</table>

---

<a id="installation"></a>

## Asennus USB-tikulta

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontFamily": "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif", "fontSize": "13px", "lineColor": "#484F58", "edgeLabelBackground": "#0D1117", "textColor": "#C9D1D9"}, "flowchart": {"curve": "basis", "nodeSpacing": 28, "rankSpacing": 44, "padding": 14}}}%%
flowchart LR
    A9("<b>Android 9</b><br/>nino 4768"):::muted --> WIPE(["<b>wipedata</b><br/>Tyhjentää /data"]):::blue
    A11("<b>Android 11</b><br/>Tämä portti"):::muted --> KEEP(["<b>keepdata</b><br/>Säilyttää /data"]):::indigo
    WIPE --> FLASH("<b>USB FAT32 MBR</b><br/>MiTVUpgrade_6886.bin<br/>MI-painike + virta"):::hub
    KEEP --> FLASH
    FLASH --> SYS("<b>Android 11 v1.7.5</b><br/>Magisk 31.1 · NinoHome 4.6.0"):::green
    FLASH -.->|"MBOOT koskematon"| SAFE(["<b>Paluu A9:ään</b><br/>milloin tahansa"]):::teal

    classDef muted fill:#161B22,stroke:#30363D,stroke-width:1.5px,color:#E6EDF3
    classDef blue fill:#0B2545,stroke:#0A84FF,stroke-width:1.5px,color:#FFFFFF
    classDef indigo fill:#1D1B4B,stroke:#6366F1,stroke-width:1.5px,color:#FFFFFF
    classDef hub fill:#1C2128,stroke:#8B949E,stroke-width:1.5px,color:#F0F6FC
    classDef green fill:#0B2E1E,stroke:#30D158,stroke-width:2px,color:#FFFFFF
    classDef teal fill:#0B2929,stroke:#2DD4BF,stroke-width:1.5px,stroke-dasharray:4 3,color:#E6EDF3
```

1. Alusta USB-tikku (enintään 32 Gt) **FAT32**-muotoon **MBR**-osiotaululla ja kopioi `MiTVUpgrade_6886.bin` juurihakemistoon muuttamatta nimeä.
2. Tarkista SHA-256-summa alta.
3. Irrota TV sähköverkosta ja kytke USB-tikku.
4. Pidä pohjassa alareunan fyysistä painiketta **MI**-logon alla ja kytke virtajohto takaisin.
5. Vapauta painike, kun sininen `Upgrading…`-näyttö ilmestyy. Asennus kestää **5–7 minuuttia** — älä katkaise virtaa.
6. Irrota USB-tikku valmistumisen jälkeen (`wipedata`-ensikäynnistys kestää **3–5 minuuttia**).
7. Jos Magisk kysyy lisäasetuksia ja uudelleenkäynnistystä, valitse **Cancel**.

Osioita `MBOOT`, `MBOOTB` ja `mmcblk0boot0` ei kirjoiteta, joten alkuperäinen käynnistyslatain säilyy. Asennus omalla vastuulla.

---

<a id="checksums"></a>

## Tarkistussummat · SHA-256

Viralliset **v1.7.5**-summat (myös tiedostossa [`SHA256SUMS.txt`](SHA256SUMS.txt)):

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

# Automaattinen tarkistus (+ valinnainen ADB-osio- ja eMMC-tarkistus --device-lipulla)
python tools/check_update.py MiTVUpgrade_6886.bin --expect keepdata
```

---

<a id="faq"></a>

## UKK

<details>
<summary><b>Miten palaan alkuperäiseen Android 9:ään?</b></summary>

<br />

Koska `MBOOT` on koskematon, palautus tapahtuu samalla tavalla: kopioi oman mallisi alkuperäinen `MiTVUpgrade_6886.bin` FAT32 (MBR) -tikun juureen, irrota virta, pidä MI-logon alla oleva painike pohjassa ja kytke virta takaisin kunnes `Upgrading…` näkyy.

</details>

<details>
<summary><b>Magisk pyytää lisäasetuksia — mitä valitsen?</b></summary>

<br />

Valitse **Cancel**. Magisk 31.1 on valmiiksi integroitu SAR-ramdiskiin ilman ytimen muokkaamista.

</details>

<details>
<summary><b>Toimiiko CSOT- ja muilla V57Y-paneeleilla?</b></summary>

<br />

Kyllä. Testattu BOE 43″ -paneelilla (`UD_VB1_8LANE_BOE_H10_43.ini`); CSOT 43″ (`pq_F1A`) ja muut `V57Y`-paneeliprofiilit sisältyvät pakettiin.

</details>

---

<a id="support"></a>

## Komponentit ja tuki

- **Pohja:** Xiaomi `machuca 1065` (Android TV 11, Linux `4.9.243+`)
- **Root ja työkalut:** [Magisk](https://github.com/topjohnwu/Magisk) 31.1 · Oasis 1.1.0 · Alpine BusyBox 1.37.0 (`armv7`)
- **Fontit ja lähteet:** Medeo 1.1.0 · Noto 3D Emoji · Noto Sans Symbols 2 · [Open-Meteo](https://open-meteo.com/) · [Wikimedia Commons](https://commons.wikimedia.org/)

| Verkko | Osoite |
| :--- | :--- |
| **Bitcoin (BTC)** | `bc1p9hw3zsg6aqqjct0zhtfn8vqga7kf2j0uk53njqgcdk29w76jv5fsxz5t96` |
| **Ethereum (ETH)** | `0x9a1E4DBa47b5936b6800d4Ed747f13F36446C872` |
| **Solana (SOL)** | `2uwejiVRqYUuVV6kkcRa1AFoaQwGfqb6CG1R93u9mXmj` |
| **Hyperliquid** | `0x9a1E4DBa47b5936b6800d4Ed747f13F36446C872` |
| **TON** | `UQAXKr-WhuKkPcy4P0SUe3golvYKPbPJxuCNvMvcwffrkgLc` |

<div align="center">
  <sub>Xiaomi Mi TV 4S 43″ (<code>nino</code>) · <a href="#top">Takaisin ylös</a></sub>
</div>
