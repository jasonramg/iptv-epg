<div align="center">

# 📺 IPTV EPG

**Automatic, reliable XMLTV guides for your favourite channels.**

[![License](https://img.shields.io/github/license/jasonramg/iptv-epg?style=for-the-badge)](LICENSE)
[![Last Commit](https://img.shields.io/github/last-commit/jasonramg/iptv-epg?style=for-the-badge)](https://github.com/jasonramg/iptv-epg/commits/main)
[![Repo Size](https://img.shields.io/github/repo-size/jasonramg/iptv-epg?style=for-the-badge)](https://github.com/jasonramg/iptv-epg)

[**📥 Browse EPG files**](https://github.com/jasonramg/iptv-epg/tree/main/epg) •
[**❓ FAQ**](#-faq) •
[**📜 License**](#-license)

</div>

---

## 📊 EPG Status

<!-- EPG_STATUS_START -->
| Sr. No. | Provider | EPG Days | Last Updated | Size (GZ) | Status | Download |
|--------:|:---------|---------:|:-------------|-----------:|:------:|:---------|
| 1 | **Airtel** | 3 days | 13h ago | 2.9 MB | 🟢 Fresh | [XML](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/airtel.xml) · [GZ](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/airtel.xml.gz) |
| 2 | **Dish TV** | 3 days | 1h ago | 2.1 MB | 🟢 Fresh | [XML](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/dishtv.xml) · [GZ](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/dishtv.xml.gz) |
| 3 | **JioTV** | 2 days | 3h ago | 2.8 MB | 🟢 Fresh | [XML](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/jiotv.xml) · [GZ](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/jiotv.xml.gz) |
| 4 | **Plex TV** | 7 days | 1h ago | 2.2 MB | 🟢 Fresh | [XML](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/plextv.xml) · [GZ](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/plextv.xml.gz) |
| 5 | **RunNTV** | 7 days | 3h ago | 942 KB | 🟢 Fresh | [XML](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/runntv.xml) · [GZ](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/runntv.xml.gz) |
| 6 | **Sling TV** | 1 day | 4h ago | 10 KB | 🟢 Fresh | [XML](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/slingtv.xml) · [GZ](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/slingtv.xml.gz) |
| 7 | **SunDirect GO** | 2 days | 5h ago | 2.2 MB | 🟢 Fresh | [XML](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/sundirectgo.xml) · [GZ](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/sundirectgo.xml.gz) |
| 8 | **Sun NXT** | 4 days | 7h ago | 196 KB | 🟢 Fresh | [XML](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/sunnxt.xml) · [GZ](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/sunnxt.xml.gz) |
| 9 | **Swift TV** | 2 days | 2h ago | 250 KB | 🟢 Fresh | [XML](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/swifttv.xml) · [GZ](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/swifttv.xml.gz) |
| 10 | **Tata Play** | 3 days | 1h ago | 1.8 MB | 🟢 Fresh | [XML](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/tataplay.xml) · [GZ](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/tataplay.xml.gz) |
| 11 | **TataPlay Smart** | 3 days | 2h ago | 1.3 MB | 🟢 Fresh | [XML](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/tataplaysmart.xml) · [GZ](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/tataplaysmart.xml.gz) |
| 12 | **VZY** | 2 days | 7h ago | 740 KB | 🟢 Fresh | [XML](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/vzy.xml) · [GZ](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/vzy.xml.gz) |
| 13 | **YuppTV** | 2 days | 8h ago | 359 KB | 🟢 Fresh | [XML](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/yupptv.xml) · [GZ](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/yupptv.xml.gz) |
| 14 | **ZEE5** | 4 days | 10h ago | 898 KB | 🟢 Fresh | [XML](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/zee5.xml) · [GZ](https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/zee5.xml.gz) |

_Status last checked: 23 Dec 2026, 16:10 UTC_
<!-- EPG_STATUS_END -->

**Legend:** 🟢 updated within the last 24 hours · 🔴 older than 24 hours · **EPG Days** is the guide's coverage window from the earliest programme start to the latest programme stop, rounded to the nearest whole day.

---

## 🚀 Quick Start

1. Pick a provider from the table above and open its raw `.xml.gz` link.
2. Paste the URL into your IPTV player's **EPG / XMLTV** settings.
3. Refresh the guide.

> 💡 Prefer **`.xml.gz`** when your player supports it — it downloads faster and
> contains the same guide data as `.xml`.

Example raw guide URL:

```text
https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/airtel.xml.gz
```

---

## ✨ What's Inside

- 📺 XMLTV-compatible guides for multiple IPTV providers
- 🔄 Refreshed automatically by GitHub Actions and Termux jobs
- 📦 Both `.xml` and `.xml.gz` formats for every provider
- 🧭 Channel icons, categories, descriptions, languages and schedule metadata
  where the provider supplies them
- 🧹 Zero-programme channels pruned automatically from the final guide
- 📱 Works with most IPTV players, media servers and XMLTV tools

---

## 📱 Compatible Players

IPTV Smarters · TiviMate · OTT Navigator · Sparkle TV · Kodi · VLC · Jellyfin · Emby · Plex

---

## 📁 Repository Layout

```text
epg/
├── airtel.xml         airtel.xml.gz
├── dishtv.xml         dishtv.xml.gz
├── jiotv.xml          jiotv.xml.gz
├── plextv.xml         plextv.xml.gz
├── runntv.xml         runntv.xml.gz
├── slingtv.xml        slingtv.xml.gz
├── sundirectgo.xml    sundirectgo.xml.gz
├── sunnxt.xml         sunnxt.xml.gz
├── swifttv.xml        swifttv.xml.gz
├── tataplay.xml       tataplay.xml.gz
├── tataplaysmart.xml  tataplaysmart.xml.gz
├── vzy.xml            vzy.xml.gz
├── yupptv.xml         yupptv.xml.gz
└── zee5.xml           zee5.xml.gz
```

Each provider also has a `.history.json` file that tracks channel lineups and
renames between runs.

---

## ❓ FAQ

### What is XMLTV?

XMLTV is the standard XML format used by IPTV players and media servers for
Electronic Program Guide (EPG) data.

### Should I use `.xml` or `.xml.gz`?

Both contain the same guide data. Use **`.xml.gz`** if your player supports
GZIP; otherwise use **`.xml`**.

### Does this repository include IPTV playlists or streams?

No. This repository provides EPG metadata only.

---

## ⚠️ Disclaimer

This repository distributes Electronic Program Guide (EPG) metadata only and
does not host IPTV playlists, live streams, DRM keys, or any video/audio
content.

---

## 📜 License

Licensed under the [MIT License](LICENSE).

---

<div align="center">

Made with ❤️ by **JasonRamG**

</div>
