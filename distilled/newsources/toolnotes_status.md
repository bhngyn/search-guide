# Tool-note status check against the Bellingcat Online Investigations Toolkit

Checked 2026-12-06 against https://bellingcat.gitbook.io/toolkit (GitBook; robots.txt allows crawling). The user approved the toolkit on 2026-12-06 only for checking tool-note status; it is not cited in the guide. Pages were fetched with curl into `distilled/newsources/raw/toolkit/` (git-ignored). "Last updated" is the GitBook page timestamp (`dateTime` of the page footer), not necessarily a full review of the tool. 153 tool notes checked; numbers are the note's position in the tool-notes sections of `distilled/lessons.md`, top to bottom.

A status chip refers to the guide's specific trick, so a tool merely being listed in the toolkit did not count as confirmation. Changes are proposed only where a toolkit page clearly describes the feature working today or clearly says it has gone.

## Proposed changes (13)

Old prefix is the exact start of the line in `lessons.md`, up to and including its first status chip. Replace only the chip text.

| # | Chapter | Old line prefix (exact) | Current | Proposed | Toolkit page (last updated) |
|---|---|---|---|---|---|
| 15 | Images & video | `- "Visual matches" section below the AI overview (2025): [unverified]` | unverified | **still works** | https://bellingcat.gitbook.io/toolkit/more/all-tools/google-lens (2026-11-17) |
| 34 | Images & video | `- **Open Source Munitions Portal** (2024): [unverified]` | unverified | **still works** | https://bellingcat.gitbook.io/toolkit/more/all-tools/open-source-munitions-portal (2026-10-21) |
| 37 | Images & video | `- **InVID verification plug-in** (2020): [unverified]` | unverified | **still works** | https://bellingcat.gitbook.io/toolkit/more/all-tools/invid (2026-10-30) |
| 45 | Geolocation & maps | `- Maps Globe view and 3D fly-through (Ctrl+drag), 2020–2023: [unverified]` | unverified | **still works** | https://bellingcat.gitbook.io/toolkit/more/all-tools/google-maps (2026-10-21) |
| 47 | Geolocation & maps | `- Wikimapia, 2013–2025: [unverified]` | unverified | **still works** | https://bellingcat.gitbook.io/toolkit/more/all-tools/wikimapia (2026-10-29) |
| 53 | Geolocation & maps | `- **Free Sentinel satellite imagery** (2022): [unverified]` | unverified | **still works** | https://bellingcat.gitbook.io/toolkit/more/all-tools/sentinal-hub-playground (2026-04-22) |
| 61 | Geolocation & maps | `- **Bing Streetside and Yandex Panorama** (2020): [unverified]` | unverified | **changed** | https://bellingcat.gitbook.io/toolkit/more/all-tools/bing-maps (2026-09-01); https://bellingcat.gitbook.io/toolkit/more/all-tools/yandex-maps (2026-10-25) |
| 85 | Collecting & preserving | `- **Bellingcat's Auto Archiver** (2022, 2025): [unverified]` | unverified | **still works** | https://bellingcat.gitbook.io/toolkit/more/all-tools/auto-archiver (2026-10-30) |
| 100 | People, organizations & specialized collections | `- **Companies House** (2017) and **OpenCorporates** (2023) company registries: [unverified]` | unverified | **still works** | https://bellingcat.gitbook.io/toolkit/more/all-tools/companies-house (2026-10-31); https://bellingcat.gitbook.io/toolkit/more/all-tools/opencorporates (2026-07-09) |
| 101 | People, organizations & specialized collections | `- **EDGAR full-text search of US securities filings** (2023): [unverified]` | unverified | **still works** | https://bellingcat.gitbook.io/toolkit/more/all-tools/edgar (2026-07-09); https://bellingcat.gitbook.io/toolkit/more/all-tools/edgar-suite (2026-10-30) |
| 103 | People, organizations & specialized collections | `- **ADS-B Exchange flight tracking** (2019): [unverified]` | unverified | **still works** | https://bellingcat.gitbook.io/toolkit/more/all-tools/ads-b-exchange (2026-10-23) |
| 106 | People, organizations & specialized collections | `- **urlscan.io** (2020, 2021): [unverified]` | unverified | **still works** | https://bellingcat.gitbook.io/toolkit/more/all-tools/urlscan (2026-09-28) |
| 150 | Sensemaking & the research process | `- **Bellingcat's Online Investigations Toolkit** (2024): [unverified]` | unverified | **still works** | https://bellingcat.gitbook.io/toolkit (home page; new-tools page updated 2026-11-05) |

Machine-readable copy of the same changes (JSON lines: old prefix, new prefix):

```jsonl
{"n": 15, "old": "- \"Visual matches\" section below the AI overview (2025): [unverified]", "new": "- \"Visual matches\" section below the AI overview (2025): [still works]"}
{"n": 34, "old": "- **Open Source Munitions Portal** (2024): [unverified]", "new": "- **Open Source Munitions Portal** (2024): [still works]"}
{"n": 37, "old": "- **InVID verification plug-in** (2020): [unverified]", "new": "- **InVID verification plug-in** (2020): [still works]"}
{"n": 45, "old": "- Maps Globe view and 3D fly-through (Ctrl+drag), 2020–2023: [unverified]", "new": "- Maps Globe view and 3D fly-through (Ctrl+drag), 2020–2023: [still works]"}
{"n": 47, "old": "- Wikimapia, 2013–2025: [unverified]", "new": "- Wikimapia, 2013–2025: [still works]"}
{"n": 53, "old": "- **Free Sentinel satellite imagery** (2022): [unverified]", "new": "- **Free Sentinel satellite imagery** (2022): [still works]"}
{"n": 61, "old": "- **Bing Streetside and Yandex Panorama** (2020): [unverified]", "new": "- **Bing Streetside and Yandex Panorama** (2020): [changed]"}
{"n": 85, "old": "- **Bellingcat's Auto Archiver** (2022, 2025): [unverified]", "new": "- **Bellingcat's Auto Archiver** (2022, 2025): [still works]"}
{"n": 100, "old": "- **Companies House** (2017) and **OpenCorporates** (2023) company registries: [unverified]", "new": "- **Companies House** (2017) and **OpenCorporates** (2023) company registries: [still works]"}
{"n": 101, "old": "- **EDGAR full-text search of US securities filings** (2023): [unverified]", "new": "- **EDGAR full-text search of US securities filings** (2023): [still works]"}
{"n": 103, "old": "- **ADS-B Exchange flight tracking** (2019): [unverified]", "new": "- **ADS-B Exchange flight tracking** (2019): [still works]"}
{"n": 106, "old": "- **urlscan.io** (2020, 2021): [unverified]", "new": "- **urlscan.io** (2020, 2021): [still works]"}
{"n": 150, "old": "- **Bellingcat's Online Investigations Toolkit** (2024): [unverified]", "new": "- **Bellingcat's Online Investigations Toolkit** (2024): [still works]"}
```

## Other findings worth acting on (no chip change proposed)

- **archive.today (note 83):** the toolkit warns about February 2026 reports that the site ran a DDoS attack and altered web captures, after which Wikipedia banned it. That bears directly on using it to preserve evidence. The guide cannot cite the toolkit, so any text change needs an approved source.
- **Google Earth Pro (notes 43, 75, 137, and techniques that rely on it):** the toolkit says that from 25 June 2027 Google will no longer support downloading Earth Pro desktop; installed copies keep working.
- **Bing Maps Streetside and Bird's Eye (note 61):** gone as of January 2026, per the toolkit. Note 61 is the only place in `lessons.md` that mentions Streetside.
- **Wikimapia (note 47):** the toolkit says editing is daily and the place count keeps growing, so "users add few updates" overstates the decline.
- **Shadowmap (notes 5, 49):** the free version is fixed to today's date; timing a past shadow needs a paid plan.
- **InVID (note 37):** Twitter-related features may no longer work, per the toolkit; the note lists Twitter as a reverse-search target.
- **NASA FIRMS (note 21):** data updates can stop during US federal funding lapses.
- **Bellingcat radar damage map (note 56):** not in the toolkit. Do not confuse it with Bellingcat's Radar Interference Tracker, which the toolkit flags for inconsistent data loading.

## Full per-note record


### Verification & provenance

- 1. **Note:** **FotoForensics error level analysis** (2015)
  - Current: `still works`
  - Toolkit: FotoForensics appears only as a row in the Image/Metadata category table ("Image forensics tool. Free", "Guide not available"); no page, no status. Forensically (separate page) offers Error Level Analysis today. ImageEdited.com and ReviewSkeptic are not in the toolkit.
  - Page(s): https://bellingcat.gitbook.io/toolkit/categories/image-video/metadata (category list); https://bellingcat.gitbook.io/toolkit/more/all-tools/forensically (2026-10-21)
  - Proposed: **keep**. Listing without a page is not confirmation; current chip already says still works.
- 2. **Video search with the "past week" filter for confirming current events** (2013) [still works]: not in toolkit.
- 3. **Wikipedia Talk page and View history to gauge how contested an article is** (2013–2014) [still works]: not in toolkit.
- 4. **Google Books full-text and snippet search, HathiTrust, Newspapers.com via public libraries, Quote Investigator** (2012–2025) [still works]: not in toolkit.
- 5. **Note:** **SunCalc for shadow-based timing** (2021)
  - Current: `still works`
  - Toolkit: SunCalc page describes the date/time/location sun-position and shadow tool working, free, no login; maintainer note dated October 2026. Shadowmap page: works today, but the free version is fixed to today's date; choosing a past date (needed to time an old shadow) requires the paid Explorer version or above.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/suncalc (2026-10-29); https://bellingcat.gitbook.io/toolkit/more/all-tools/shadowmap (2026-10-29)
  - Proposed: **keep**. SunCalc chip already correct. Shadowmap sub-chip: toolkit shows the tool alive but the trick needs a paid plan; consider adding that to the text rather than changing the chip.
- 6. **Note:** **Domain registration lookup to identify site owners** (2014)
  - Current: `still works`
  - Toolkit: ICANN Lookup (free) gives current registration data; says WHOIS records were widely redacted after GDPR in 2018. Whoxy page says RDAP has replaced the WHOIS protocol since January 2025 and offers free WHOIS history. DomainTools and Domain Research Suite sell historical WHOIS.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/icann-lookup (2026-11-17); https://bellingcat.gitbook.io/toolkit/more/all-tools/whoxy (2026-11-07); https://bellingcat.gitbook.io/toolkit/more/all-tools/domaintools-whois-lookup (2026-11-17); https://bellingcat.gitbook.io/toolkit/more/all-tools/domain-research-suite (2026-11-07)
  - Proposed: **keep**. Confirms the note as written.
- 7. **"About this result" menu** (2014) [still works]: not in toolkit.
- 8. **Searching fact-checkers directly** (2020) [still works]: not in toolkit.
- 9. **Note:** **Reverse image search from the browser** (2015)
  - Current: `still works`
  - Toolkit: Google Lens page: right-click any photo in Chrome and choose "Search with Google Lens"; results show on the right. Lens gives AI overviews via Gemini.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/google-lens (2026-11-17)
  - Proposed: **keep**. Confirms current chip.
- 10. **Note:** **Content Credentials (C2PA)** (2025)
  - Current: `unverified`
  - Toolkit: No C2PA page. Forensically has a "C2PA Content Analysis" feature, and the Lens page says Lens now flags AI-generated images using SynthID watermarks and C2PA Content Credentials. Nothing on whether YouTube, LinkedIn or Adobe keep or show credentials after upload.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/forensically (2026-10-21); https://bellingcat.gitbook.io/toolkit/more/all-tools/google-lens (2026-11-17)
  - Proposed: **keep**. The note's claim (platform adoption and retention) is not addressed.

### Images & video

- 11. Image colour filters, including black-and-white (2011, 2024) [still works]: not in toolkit.
- 12. Bing Visual Search live-crop handles (2018) [still works]: not in toolkit.
- 13. **Note:** Yandex reverse image search (2019)
  - Current: `still works`
  - Toolkit: No Yandex reverse-image-search page. Yandex is one of the engines in the Search by Image browser extension and in the InVID plug-in; Yandex Maps has its own page.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/search-by-image (2026-10-23); https://bellingcat.gitbook.io/toolkit/more/all-tools/invid (2026-10-30)
  - Proposed: **keep**. Inclusion in multi-engine extensions is not a check of Yandex itself.
- 14. **Note:** TinEye for earliest copies (2021)
  - Current: `still works`
  - Toolkit: TinEye page: free for non-commercial use, limited to 100 searches a day and 300 a week; helps locate the original source of an image. It does not mention sorting by oldest/earliest copy.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/tineye (2026-10-19)
  - Proposed: **keep**. Tool confirmed; the "earliest copies" sort is not mentioned. Consider adding the search limits to the text.
- 15. **Note:** "Visual matches" section below the AI overview (2025)
  - Current: `unverified`
  - Toolkit: Google Lens page (updated 2026-11-17): Lens "will sometimes provide you with an AI overview", and "you can filter your results into 'Visual matches' and 'Exact matches'". Also mentions AI mode.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/google-lens (2026-11-17)
  - Proposed: **change to `still works`**. The page describes both the AI overview and the Visual matches results today. Keep the note's warning that the layout changes often.
- 16. **Note:** Lens refusing to identify faces (2026)
  - Current: `still works`
  - Toolkit: Google Lens page does not mention faces or face identification.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/google-lens (2026-11-17)
  - Proposed: **keep**. Not addressed.
- 17. **Note:** ImageEdited.com metadata and editing check (2015)
  - Current: `unverified`
  - Toolkit: As note 1: FotoForensics listed only (Free, no guide); Forensically offers ELA. ImageEdited.com not in toolkit.
  - Page(s): https://bellingcat.gitbook.io/toolkit/categories/image-video/metadata; https://bellingcat.gitbook.io/toolkit/more/all-tools/forensically (2026-10-21)
  - Proposed: **keep**. Not confirmed either way.
- 18. GifMaker.me for making animated GIFs that flip between two images (2015) [unverified]: not in toolkit.
- 19. Shapecatcher and the Google Docs special-character draw box (2018) [still works]: not in toolkit.
- 20. WhatTheFont font identification (2013) [still works]: not in toolkit.
- 21. **Note:** NASA Worldview and FIRMS time-lapse snapshots (2020)
  - Current: `still works`
  - Toolkit: NASA Worldview page: near-real-time and historical imagery, with a "Timelapse animation: create animated gifs" tool. NASA FIRMS page: working fire map with timeframe controls; warns that during US federal funding lapses data updates can be suspended.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/nasa-worldview (2026-07-09); https://bellingcat.gitbook.io/toolkit/more/all-tools/nasa-firms (2026-10-25)
  - Proposed: **keep**. Confirms current chip. Consider adding the funding-lapse caveat.
- 22. FrameFinder historical aerial-photo index (2024) [unverified]: not in toolkit.
- 23. Copying text from images with built-in tools: macOS Live Text and Preview, Windows Snipping Tool, Lens copy text (2024) [still works]: not in toolkit.
- 24. Gemini and other vision LLMs for shelf OCR (2025) [unverified]: not in toolkit.
- 25. LLM transcripts and chaptered summaries of YouTube videos (2026) [unverified]: not in toolkit.
- 26. **Note:** **Google Lens for similar images, exact copies and refined searches** (2010–2023)
  - Current: `still works`
  - Toolkit: Google Lens page: results can be filtered into "Visual matches" and "Exact matches"; AI mode available. "Add to your search" is not mentioned.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/google-lens (2026-11-17)
  - Proposed: **keep**. Confirms current chip for visual/exact matches.
- 27. **Podcast search engines** (2022) [unverified]: not in toolkit.
- 28. **YouTube transcript panel** (2025) [unverified]: not in toolkit.
- 29. **MATLAB `imfindcircles` circle detection** (2016) [unverified]: not in toolkit.
- 30. **xeno-canto and the Macaulay Library for reference sounds** (2022) [unverified]: not in toolkit.
- 31. **Note:** **TikTok page-source fields createTime and playCount** (2022)
  - Current: `still works`
  - Toolkit: No page on the TikTok page-source trick. The TikTok category lists "Bellingcat TikTok Date Extract" (exact upload date and time from a TikTok URL; Free; no guide).
  - Page(s): https://bellingcat.gitbook.io/toolkit/categories/social-media/tiktok
  - Proposed: **keep**. Not the same trick; current chip rests on the guide's own 4 December 2026 test.
- 32. **TikTok app versus web** (2022) [unverified]: not in toolkit.
- 33. **Searching TikTok from a web search engine** (2020) [unverified]: not in toolkit.
- 34. **Note:** **Open Source Munitions Portal** (2024)
  - Current: `unverified`
  - Toolkit: Open Source Munitions Portal page: a searchable library of more than 1,000 verified images of munitions, each reviewed by at least two specialists; 17 filters including "Reported Location" (country or territory where the image was reported) and "Year" (year the image is reported to have been taken), plus a search bar.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/open-source-munitions-portal (2026-10-21)
  - Proposed: **change to `still works`**. Confirms the note's specific feature (search by where and when reported). The note's line about the site refusing an automated check can stay.
- 35. **Camopedia camouflage database** (2018) [unverified]: not in toolkit.
- 36. **Arms databases named in the handbook** (2023) [unverified]: not in toolkit.
- 37. **Note:** **InVID verification plug-in** (2020)
  - Current: `unverified`
  - Toolkit: InVID-WeVerify page: current Chrome extension 0.93, updated 2026-07-28; source check 2026-10-29. Video Analysis gives "contextual information and metadata" for YouTube and public Facebook videos; Thumbnails extracts YouTube thumbnails and reverse-searches them on Google, Lens, Bing, TinEye, Yandex, Baidu and others. It also says "Some Twitter-related features may not work anymore due to the API policy change."
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/invid (2026-10-30)
  - Proposed: **change to `still works`**. Plug-in and thumbnail reverse search confirmed working. "Exact upload time" is not named explicitly. The note's text is in the past tense and lists Twitter as a reverse-search engine; the toolkit lists no Twitter engine and warns Twitter features may fail, so the text needs a light edit if the chip changes.
- 38. **Note:** **AI makers' own detectors, such as Google's SynthID detector** (2026)
  - Current: `unverified`
  - Toolkit: No SynthID-detector page. The Google Lens page says Lens "will now flag AI-generated content and images using SynthID watermarks and C2PA Content Credentials".
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/google-lens (2026-11-17)
  - Proposed: **keep**. Shows SynthID checks are exposed through Lens, but says nothing about the separate detector or about the WITNESS test.
- 39. **How long platforms kept livestreams** (2021) [unverified]: not in toolkit.

### Geolocation & maps

- 40. **Note:** Right-click "What's here?" and "Measure distance" in Google Maps, 2012–2021
  - Current: `still works`
  - Toolkit: Google Maps page: right-click the map and choose "Measure Distance"; describes it working. "What's here?" is not mentioned.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/google-maps (2026-10-21)
  - Proposed: **keep**. Measure distance confirmed; current chip fine.
- 41. Adding "coordinates" to a place name in web search to get the latitude and longitude, 2014 [unverified]: not in toolkit.
- 42. **Note:** Blue dots that mark photospheres, shown when you drag the Pegman (the yellow Street View figure) and zoom in, 2014–2017
  - Current: `still works`
  - Toolkit: Google Maps page: drag and drop the yellow Pegman onto the map for Street View. Blue photosphere dots are not mentioned.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/google-maps (2026-10-21)
  - Proposed: **keep**. Specific feature not confirmed.
- 43. **Note:** Google Earth historical imagery slider, 2011–2025
  - Current: `still works`
  - Toolkit: Google Earth Pro page: historical imagery via the clock icon and slider in Earth Pro desktop works. On the web version it says only that historical Street View imagery is now available, not historical satellite imagery. It also says that from 25 June 2027 Google will no longer support downloading Google Earth Pro desktop (already-installed copies keep working). Google Maps page: historical satellite imagery is "not accessible via Google Maps but only via Google Earth Pro".
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/google-earth-pro (2026-08-28); https://bellingcat.gitbook.io/toolkit/more/all-tools/google-maps (2026-10-21)
  - Proposed: **keep**. Earth Pro chip confirmed; web "[unverified]" sub-chip stays (toolkit only confirms historical Street View on the web). Consider adding the June 2027 download cut-off.
- 44. Google Earth Timelapse, 2017–2024 [still works]: not in toolkit.
- 45. **Note:** Maps Globe view and 3D fly-through (Ctrl+drag), 2020–2023
  - Current: `unverified`
  - Toolkit: Google Maps page: switch to satellite view and enable the Globe option in the Layers menu to activate 3D mode; users "can tilt, rotate, and zoom". Ctrl+drag is not mentioned.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/google-maps (2026-10-21)
  - Proposed: **change to `still works`**. Globe view and 3D tilting are described as working today; the Ctrl+drag shortcut itself is not confirmed.
- 46. Wikimedia GeoHack page listing many map sources for one coordinate, 2013 [still works]: not in toolkit.
- 47. **Note:** Wikimapia, 2013–2025
  - Current: `unverified`
  - Toolkit: Wikimapia page: "a long-running collaborative mapping project, still edited by its community"; the live counter passed 33 million places in October 2026 (32.5 million in July 2025), and the Countries Watchlist shows daily edits by several users. Secondary features such as the Statistics pages are dead. Includes a measurement tool.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/wikimapia (2026-10-29)
  - Proposed: **change to `still works`**. The site works today. The toolkit contradicts the note's "users add few updates": edits are daily, though growth is slow (about 0.5 million places a year). Consider rewording.
- 48. **Note:** FlightAware and Flightradar24 track history, 2016–2024
  - Current: `still works`
  - Toolkit: FlightAware and Flightradar24 pages: both give live and historical flight data; FlightAware notes historical information is limited for free accounts.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/flightaware (2026-09-10); https://bellingcat.gitbook.io/toolkit/more/all-tools/flightradar24 (2026-10-23)
  - Proposed: **keep**. Confirms current chip and its caveat.
- 49. **Note:** SunCalc, 2021
  - Current: `still works`
  - Toolkit: SunCalc works (see note 5). Shadowmap works but the free version is fixed to today's date; past dates need a paid plan. ShadowCalculator and FindMyShadow are not in the toolkit. ShadeMap (different tool) is listed.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/suncalc (2026-10-29); https://bellingcat.gitbook.io/toolkit/more/all-tools/shadowmap (2026-10-29)
  - Proposed: **keep**. The chip covers three tools, two not in the toolkit.
- 50. **Note:** USGS EarthExplorer historic aerials, 2024
  - Current: `still works`
  - Toolkit: EarthExplorer page: USGS portal for searching and downloading satellite and aerial imagery by area and date range, with full metadata; over 50 datasets.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/earth-explorer (2026-08-29)
  - Proposed: **keep**. Confirms current chip.
- 51. **Copying coordinates in Google Maps** (2012) [still works]: not in toolkit.
- 52. **Exporting your own location history** (2014) [unverified]: not in toolkit.
- 53. **Note:** **Free Sentinel satellite imagery** (2022)
  - Current: `unverified`
  - Toolkit: Copernicus Browser page ("formerly Sentinel Hub Playground, EO Browser"): free web viewer for Sentinel imagery, data every 5-10 days, account optional. EO Browser was shut down in February 2025; its functions were split between Copernicus Browser (free) and the paid Planet Insights Platform.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/sentinal-hub-playground (2026-04-22)
  - Proposed: **change to `still works`**. Free Sentinel imagery through Copernicus Browser is described as working; the note already reflects the EO Browser shutdown (its date, February 2025, could be added).
- 54. **Note:** **Bellingcat OpenStreetMap Search** (2023), **Search Grid Generator** (2024) and **ShadowFinder** (2024)
  - Current: `unverified`
  - Toolkit: Bellingcat OpenStreetMap Search page: describes the tool working (osm-search.bellingcat.com; results downloadable as CSV or KML). Shadow Finder page: open-source tool, run in Google Colab. Search Grid Generator is not in the toolkit.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/openstreetmap-search-tool (2026-10-23); https://bellingcat.gitbook.io/toolkit/more/all-tools/shadow-finder (2026-10-29)
  - Proposed: **keep**. Two of the three tools confirmed; one shared chip, so no change. If the note is split, OSM Search and ShadowFinder could take `still works`.
- 55. **Note:** **PeakVisor for ridgeline panoramas** (2023)
  - Current: `unverified`
  - Toolkit: PeakVisor page: web app developed for open-source research since 2022, 2D map plus 3D terrain model with photo fitting (PhotoFit), sun trails; free login needed for all features. Warns the web app and smartphone app differ.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/peakvisor (2026-10-25)
  - Proposed: **keep**. Ridgeline matching is described (PhotoFit), but the page is descriptive rather than a dated test; borderline. Could move to `still works` if the caller accepts PhotoFit as the ridgeline trick.
- 56. **Bellingcat radar damage map from Sentinel-1** (2026) [unverified]: not in toolkit. The toolkit has a different Bellingcat tool, the Radar Interference Tracker (Sentinel-1 interference from military radars), whose page warns its data loads inconsistently because of Earth Engine quotas; it is not the damage map.
- 57. **Note:** **Traffic-camera layer in Bing Maps** (2015)
  - Current: `unverified`
  - Toolkit: Bing Maps page lists address search, 3D view and satellite imagery; says Bird's Eye and Streetside are no longer available as of January 2026. No mention of a traffic-camera layer.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/bing-maps (2026-09-01)
  - Proposed: **keep**. Traffic cameras not addressed.
- 58. **Finding user-built maps with `site:maps.google.com`** (2013) [unverified]: not in toolkit.
- 59. **Map layers from Natural Earth, and importing them into Google Earth Pro** (2015) [unverified]: not in toolkit.
- 60. **Note:** **Satellite imagery sources named in the handbook** (2023)
  - Current: `unverified`
  - Toolkit: In toolkit: Google Earth Pro, NASA Worldview, ESA Earth Online, Planet Labs, Copernicus Browser (Sentinel Hub successor). Not in toolkit: World Imagery Wayback, Zoom Earth, SI Imaging Services, Spaceknow, Digital Earth Africa. Maxar appears only in passing.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/google-earth-pro (2026-08-28); https://bellingcat.gitbook.io/toolkit/more/all-tools/nasa-worldview (2026-07-09); https://bellingcat.gitbook.io/toolkit/more/all-tools/earth-online (2026-11-01); https://bellingcat.gitbook.io/toolkit/more/all-tools/planet-labs (2026-05-02); https://bellingcat.gitbook.io/toolkit/more/all-tools/sentinal-hub-playground (2026-04-22)
  - Proposed: **keep**. Mixed list; note also names "Sentinel Hub" as paid, whose free viewer is now Copernicus Browser.
- 61. **Note:** **Bing Streetside and Yandex Panorama** (2020)
  - Current: `unverified`
  - Toolkit: Bing Maps page, Limitations: "As of January 2026, Bing Maps Bird's Eye View and Streetside View are no longer available." Yandex Maps page: street panoramas and photos still offered, with direction and field-of-view indicators, often the best data for Russia and nearby regions.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/bing-maps (2026-09-01); https://bellingcat.gitbook.io/toolkit/more/all-tools/yandex-maps (2026-10-25)
  - Proposed: **change to `changed`**. Bing Streetside is gone; Yandex Panorama remains. The text, which calls them "the main street-level alternatives", needs a matching edit.
- 62. **Note:** **Daily 3-metre imagery from Planet, and commercial radar satellites** (2019)
  - Current: `unverified`
  - Toolkit: Planet Labs page: PlanetScope imagery at 3 m, collected near-daily worldwide, eight bands up to near-infrared; Planet Explorer needs a paid plan (one-off purchases via brokers such as SkyFi); Planet has not released imagery of much of the Middle East since mid-March. ICEYE not in toolkit (Umbra, another radar provider, is listed).
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/planet-labs (2026-05-02)
  - Proposed: **keep**. Planet half confirmed, radar half not; one chip. Consider adding the paid-access and Middle East restriction.
- 63. **Buying archive imagery from commercial providers** (2019) [unverified]: not in toolkit.

### Archives & the past

- 64. Google Books custom date range and search-inside-book, for checking usage in a period (2013–2025 posts) [still works]: not in toolkit.
- 65. Google Books "Newspapers" filter under Tools, for scanned historic papers (2019) [unverified]: not in toolkit.
- 66. Number-range operator (1918..1920) in web search (2014, 2018). It was already failing inside newspaper archives in 2014 [unverified]: not in toolkit.
- 67. AROUND(n) operator for finding terms near each other in Google and Google Books (2014, 2021) [unverified]: not in toolkit.
- 68. Google Ngram Viewer for phrase frequency, 1800 onward (2015, 2016, 2023) [still works]: not in toolkit.
- 69. Newspapers.com chart of hits by year, and its location and date filters (2014, 2018, 2024) [still works]: not in toolkit.
- 70. California Digital Newspaper Collection (2014–2021) [still works]: not in toolkit.
- 71. NYT archive sorted oldest-first, 1851–1980 (2014) [unverified]: not in toolkit.
- 72. British Newspaper Archive, free to search, login needed to view (2019) [still works]: not in toolkit.
- 73. HathiTrust full-view copies when Google Books shows only snippets (2014, 2021) [still works]: not in toolkit.
- 74. Internet Archive full-text search inside books. An account is needed for lending (2021, 2025) [still works]: not in toolkit.
- 75. **Note:** Google Earth historical imagery slider (2013, 2014)
  - Current: `still works`
  - Toolkit: Google Earth Pro historical imagery slider confirmed; Google Maps page confirms Street View "time travel" historical imagery (back to 2007 in places) in mobile and browser versions.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/google-earth-pro (2026-08-28); https://bellingcat.gitbook.io/toolkit/more/all-tools/google-maps (2026-10-21)
  - Proposed: **keep**. Confirms both chips. Earth Pro download support ends 25 June 2027.
- 76. National Library of Scotland Ordnance Survey maps with transparency overlay (2014) [still works]: not in toolkit.
- 77. David Rumsey Historical Map Collection (2013, 2018) [still works]: not in toolkit.
- 78. **Note:** NASA Worldview corrected-reflectance imagery plus NOAA smoke/fire KML files, for dating an event (2016)
  - Current: `unverified`
  - Toolkit: NASA Worldview page: VIIRS Corrected Reflectance (True Color) available daily. Google Earth Pro page shows NASA FIRMS fire KML can be loaded. NOAA smoke/fire KML files are not mentioned.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/nasa-worldview (2026-07-09); https://bellingcat.gitbook.io/toolkit/more/all-tools/google-earth-pro (2026-08-28)
  - Proposed: **keep**. Half of the trick confirmed.
- 79. **Google News Archive scanned newspapers** (2013) [still works]: not in toolkit.
- 80. **Chronicling America historic US newspapers** (2019–2022) [still works]: not in toolkit.
- 81. **Note:** **DNS and WHOIS history services** (2021)
  - Current: `unverified`
  - Toolkit: CompleteDNS is listed in the Websites category as "DNS History. Collection of historical DNS information. Free", with no page. SecurityTrails and WhoisRequest not in toolkit. Paid WHOIS/DNS history from DomainTools (DNSDB Scout) and Domain Research Suite.
  - Page(s): https://bellingcat.gitbook.io/toolkit/categories/websites; https://bellingcat.gitbook.io/toolkit/more/all-tools/domaintools-whois-lookup (2026-11-17)
  - Proposed: **keep**. Listing only.

### Collecting & preserving

- 82. **Note:** Wayback Machine browser extension and Save Page Now (2018, 2024, 2026)
  - Current: `still works`
  - Toolkit: Wayback Machine page: free; extensions for Chrome, Firefox, Safari and Edge; step-by-step "Save Page Now".
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/internet-archive (2026-09-02)
  - Proposed: **keep**. Confirms current chip.
- 83. **Note:** **archive.today (archive.is) for saving social media posts** (2018)
  - Current: `unverified`
  - Toolkit: archive.today page describes snapshot creation, search and a browser extension working, but opens with "Please carefully review recent developments regarding archive.today before you decide to use the tool", linking to an Ars Technica report (February 2026) that Wikipedia banned archive.today after the site ran a DDoS attack and altered web captures. Also: pages behind log-ins often render partially or not at all; outages and slow saves occur.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/archive.today (2026-09-16)
  - Proposed: **keep**. Tool works, but the integrity warning is serious for evidence preservation; keep the chip and consider adding the warning to the text (needs an approved source to cite).
- 84. **CyberChef for file hashes** (2022) [unverified]: not in toolkit.
- 85. **Note:** **Bellingcat's Auto Archiver** (2022, 2025)
  - Current: `unverified`
  - Toolkit: Auto Archiver page: current PyPI release 1.2.9 (2026-09-01), Python 3.10-3.12, source check 2026-10-29. Takes URLs from the command line, CSV, Google Sheets, Atlos or an API; archives pages, posts, images and videos with screenshots, metadata, hashes and timestamps; writes status back to the sheet. Lists WACZ, Wayback and antibot modules.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/auto-archiver (2026-10-30)
  - Proposed: **change to `still works`**. Core feature confirmed working today. Perceptual hashing and the team web interface are not named explicitly.
- 86. **Note:** **ArchiveWeb.page browser extension** (2025)
  - Current: `unverified`
  - Toolkit: No ArchiveWeb.page entry; mentioned only on the Auto Archiver page as an alternative for "manual browser-session capture or replayable WACZ archives".
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/auto-archiver (2026-10-30)
  - Proposed: **keep**. Mention only.
- 87. **Telegram's Export chat history** (2022) [unverified]: not in toolkit.
- 88. **File hashing with built-in commands** (2026) [still works]: not in toolkit.
- 89. **Free tools for checking video files you receive** (2020) [unverified]: not in toolkit.
- 90. **NDSA Levels of Digital Preservation** (2020) [unverified]: not in toolkit.
- 91. **yt-dlp options, and Stacher.io** (2026) [still works]: not in toolkit as an entry (yt-dlp is only mentioned on the Auto Archiver page as simpler for video-only work; Stacher.io not mentioned).
- 92. **DART for BagIt packages, and Fixity Pro for scheduled hash checks** (2026) [unverified]: not in toolkit.

### People, organizations & specialized collections

- 93. FCC Antenna Structure Registration lookup by registration number (2017) [still works]: not in toolkit.
- 94. Trimming the URL parameters of a city's map application to reach a base map with owner data for each building (2014): whether this works depends on the city's portal [unverified]: not in toolkit.
- 95. Wikipedia Authority Control box, which links to Library of Congress and WorldCat name records (2022) [still works]: not in toolkit.
- 96. Wikidata sitelinks, which open every language edition of an entity's article, and SPARQL queries (SPARQL is Wikidata's query language) (2022) [still works]: not in toolkit.
- 97. `AROUND(n)` proximity search, which finds two relatives' names within n words of each other (2014): undocumented and inconsistent [unverified]: not in toolkit.
- 98. **Patent search by inventor** (2010) [still works]: not in toolkit.
- 99. **Finding public LinkedIn profiles** (2014) [unverified]: not in toolkit.
- 100. **Note:** **Companies House** (2017) and **OpenCorporates** (2023) company registries
  - Current: `unverified`
  - Toolkit: Companies House page: official UK register, free, no registration; has APIs for bulk queries. OpenCorporates page: 170+ jurisdictions; free registration needed to see full entries; API access requires a paid subscription for commercial use (from GBP 2,250 a year); scraping prohibited.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/companies-house (2026-10-31); https://bellingcat.gitbook.io/toolkit/more/all-tools/opencorporates (2026-07-09)
  - Proposed: **change to `still works`**. Both registries and Companies House's API described as working. OpenCorporates API terms, which the note tells readers to check, are now stated.
- 101. **Note:** **EDGAR full-text search of US securities filings** (2023)
  - Current: `unverified`
  - Toolkit: EDGAR page links https://www.sec.gov/edgar/search/ (the full-text search) and describes searching by keyword, company, ticker, location or person; limitation: results of a text search cannot all be downloaded at once. The edgar-tool page says full-text search covers filings since 2001.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/edgar (2026-07-09); https://bellingcat.gitbook.io/toolkit/more/all-tools/edgar-suite (2026-10-30)
  - Proposed: **change to `still works`**. Full-text search described as available.
- 102. **Meta Ad Library** (2024) [unverified]: not in toolkit (Meta Content Library, a different controlled-access research tool, and TikTok Ad Library are listed; Meta Ad Library is not).
- 103. **Note:** **ADS-B Exchange flight tracking** (2019)
  - Current: `unverified`
  - Toolkit: ADS-B Exchange page: live tracker including many military aircraft; live data for the past month; historical data for purchase on request; search by registration or ICAO hex code. Turnstone is not in the toolkit.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/ads-b-exchange (2026-10-23)
  - Proposed: **change to `still works`**. Flight tracking confirmed; the Turnstone sentence is unaffected.
- 104. **Note:** **Favicon-hash search** (2021, 2025)
  - Current: `unverified`
  - Toolkit: Shodan page: works, free account gives limited results; favicon hash filter not mentioned. kmsec and Censys not in toolkit.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/shodan (2026-09-28)
  - Proposed: **keep**. Specific feature not addressed.
- 105. **crt.sh certificate search** (2021) [unverified]: not in toolkit.
- 106. **Note:** **urlscan.io** (2020, 2021)
  - Current: `unverified`
  - Toolkit: urlscan page: free for manual use, no account needed to search; records domains and IPs contacted, resources loaded, screenshot and DOM; past (archived) scans are searchable from the Search tab and are safer for opsec than new submissions; public scans are visible to all users. Structurally similar pages and hash search are not named.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/urlscan (2026-09-28)
  - Proposed: **change to `still works`**. The note's main claims (IP, host, loaded files, past-scan search, public visibility) are confirmed.
- 107. **DNS Twister look-alike domain search** (2021) [unverified]: not in toolkit.
- 108. **Octosuite for GitHub research** (2023) [unverified]: not in toolkit.
- 109. **WalletExplorer** (2019) [unverified]: not in toolkit.
- 110. **bgp.tools and RIPEstat** (2024) [unverified]: not in toolkit.
- 111. **Note:** **Bellingcat TikTok hashtag analysis tool** (2022)
  - Current: `unverified`
  - Toolkit: Listed in the TikTok and Archiving categories as "Bellingcat TikTok Hashtag Analysis", Free, "Guide not available"; no status information.
  - Page(s): https://bellingcat.gitbook.io/toolkit/categories/social-media/tiktok
  - Proposed: **keep**. Listing only.
- 112. **Note:** **Ship and flight trackers named in the handbook** (2023)
  - Current: `unverified`
  - Toolkit: In toolkit and described as working: MarineTraffic (free account; ~4 days of past track free), VesselFinder (free: 1 day of track history), Global Fishing Watch (free; AIS back to 2012), ADS-B Exchange, FlightAware, Flightradar24. Not in toolkit: FleetMon, Inmarsat Ships Directory, RadarBox, Freedar, OpenSky, Icarus Flights, AeroTransport, CH Aviation, Airframes, RZJets.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/marinetraffic (2026-10-25); https://bellingcat.gitbook.io/toolkit/more/all-tools/vesselfinder (2026-11-01); https://bellingcat.gitbook.io/toolkit/more/all-tools/global-fishing-watch-map (2026-09-17); https://bellingcat.gitbook.io/toolkit/more/all-tools/ads-b-exchange (2026-10-23); https://bellingcat.gitbook.io/toolkit/more/all-tools/flightaware (2026-09-10); https://bellingcat.gitbook.io/toolkit/more/all-tools/flightradar24 (2026-10-23)
  - Proposed: **keep**. Mixed list under one chip.
- 113. **email-format.com and hunter.io for work email patterns** (2020) [unverified]: not in toolkit.

### Query craft & operators

- 114. Google Verbatim, under Tools (2011) [still works]: not in toolkit.
- 115. `AROUND(n)` in capitals (2010, 2014, 2023): an undocumented operator that behaves inconsistently [unverified]: not in toolkit.
- 116. Number ranges such as `1800..1900` alongside topic words (2011–2018) [unverified]: not in toolkit.
- 117. `site:`, `-site:`, `filetype:`/`ext:`, `inurl:`, `intitle:`, `intext:` (2010–2018) [still works]: not in toolkit.
- 118. Google `before:`/`after:` dates (2019); the image-search use (2026) [still works]: not in toolkit.
- 119. Sorting results by date through Tools, or the `tbs=...sbd:1` URL parameter (2017) [unverified]: not in toolkit.
- 120. Google Alerts built on operator queries (2012–2023) [still works]: not in toolkit.
- 121. **Note:** Twitter `geocode:lat,long,radius since:… until:…` (2017): the platform is now X, and its API and search access have changed
  - Current: `unverified`
  - Toolkit: X/Twitter Advanced Search page describes the advanced-search form (keywords, accounts, engagement, dates, language) and operators such as `url:`; it does not mention `geocode:`.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/twitter-advanced-search (2026-10-21)
  - Proposed: **keep**. Specific operator not addressed.
- 122. `filetype:` inside Google Images (2020) [unverified]: not in toolkit.
- 123. OneLook reverse dictionary, which finds a term from its description (2011) [still works]: not in toolkit.
- 124. **Forcing an exact word** (2010) [still works]: not in toolkit.
- 125. **Searching for synonyms** (2011) [still works]: not in toolkit.
- 126. **A search engine limited to a list of sites** (2014) [unverified]: not in toolkit.
- 127. **Searching headlines only** (2016) [still works]: not in toolkit.

### Searching with AI — and checking it

- 128. Named-entity extraction (automatically picking out names of places, people and organizations from text) to build a list of places: split a book into chunks, send each chunk to an extraction service from spreadsheet import functions, and filter the results by entity type (2014-09-17) [unverified]: not in toolkit.
- 129. Spreadsheet LLM add-ons ("GPT for Sheets", a Gemini add-on) that call a model once per row (2024-04-12) [unverified]: not in toolkit.
- 130. One chatbot stopped accepting long pasted text, while another accepted a whole uploaded book. For filtering a list, uploading a file worked better than pasting a URL (2024-02-08, 2024-03-28) [unverified]: not in toolkit.
- 131. Asking a chatbot for Python plotting code and running it in a Colab notebook to make a timeline (2024-06-20) [still works]: not in toolkit.
- 132. NotebookLM answers only from the sources you upload and cites the passages it used (2025-02-13, 2025-08-27) [still works]: not in toolkit.
- 133. Scheduled AI tasks: ChatGPT "Schedules" and Gemini "Scheduled Actions" in Settings. These work alongside Google, Scholar and Semantic Scholar alerts (2025-09-17) [unverified]: not in toolkit.
- 134. **Checking citations from Gemini (formerly Bard)** (2024) [unverified]: not in toolkit.
- 135. **AI or Not image detector** (2023) [unverified]: not in toolkit.
- 136. **Note:** **ExifTool and Apache Tika for checking files before an AI reads them** (2026)
  - Current: `unverified`
  - Toolkit: ExifTool page: current version 13.60 (released 2026-10-28); reads and writes metadata across thousands of file types including documents. Apache Tika not in toolkit.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/exiftool (2026-10-30)
  - Proposed: **keep**. ExifTool half confirmed; one chip covers both tools.

### Sensemaking & the research process

- 137. **Note:** Google Earth historical imagery (the time slider) and the ruler tool, used to date and measure features on the ground (2013)
  - Current: `still works`
  - Toolkit: Google Earth Pro page confirms the historical-imagery slider and ruler/path measuring tools in Earth Pro desktop; the web version is said to have historical Street View only. Earth Pro downloads end 25 June 2027.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/google-earth-pro (2026-08-28)
  - Proposed: **keep**. Confirms current chip and its caveat.
- 138. USGS GNIS lake and reservoir downloads, with primary coordinates in DDMMSS format (2015) [unverified]: not in toolkit.
- 139. **Note:** California Coastline Project aerial archive, and GeoHack and Wikimapia layers, used to identify sites (2013)
  - Current: `unverified`
  - Toolkit: Wikimapia confirmed working (see note 47). GeoHack and the California Coastline Project are not in the toolkit.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/wikimapia (2026-10-29)
  - Proposed: **keep**. Mixed.
- 140. Ctrl-F searches only the content that has loaded, so scroll to the bottom of an endlessly scrolling page first (2014). Searching for short fragments helps with scanned text or text broken across lines (2015) [still works]: not in toolkit.
- 141. View Source plus Ctrl-F to find text that is in the page but not displayed (2018) [still works]: not in toolkit.
- 142. Browser auto-translate for foreign-language sources (2019) [still works]: not in toolkit.
- 143. Manypedia side-by-side comparison of Wikipedia language editions (2014) [unverified]: not in toolkit.
- 144. Alerts across Google Alerts, Google Scholar, Semantic Scholar and library databases (2023) [still works]: not in toolkit.
- 145. NSF WebCASPAR data tool (2014) [unverified]: not in toolkit.
- 146. **Merging two datasets on a shared column** (2014–2015) [still works]: not in toolkit.
- 147. **Note:** **Monitoring a page that has no RSS feed** (2010)
  - Current: `still works`
  - Toolkit: Distill page: web-page change monitor working today, alerts by email, push, SMS, webhook; free plan has 25 monitors (up to 5 in the cloud). Monitors RSS too.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/distill (2026-10-30)
  - Proposed: **keep**. Confirms current chip (page-change monitoring services exist).
- 148. **Google Dataset Search and Data Commons for finding data sets** (2018–2020) [unverified]: not in toolkit.
- 149. **Google Trends search-interest data** (2011, 2020, 2024) [unverified]: not in toolkit.
- 150. **Note:** **Bellingcat's Online Investigations Toolkit** (2024)
  - Current: `unverified`
  - Toolkit: Fetched 2026-12-06: the toolkit is online (robots.txt allows crawling; 239 pages in its sitemap). Tool pages carry Cost, Level of difficulty, Requirements, Limitations and Ethical Considerations sections, and many say "Last source/version check: 2026-10-29". The AI-powered search was not tested.
  - Page(s): https://bellingcat.gitbook.io/toolkit (home page; new-tools page updated 2026-11-05)
  - Proposed: **change to `still works`**. The site and its entry structure, as the note describes them, are confirmed. The AI search claim is not checked.

### Working safely & ethically

- 151. **Link previews in messaging apps** (2019) [unverified]: not in toolkit.
- 152. **Virtual Android device for phone-only apps** (2018) [unverified]: not in toolkit.
- 153. **Note:** **Privacy settings in fitness apps** (2018)
  - Current: `unverified`
  - Toolkit: Strava page: default privacy settings favour visibility; Strava hides the first and last 200 m of activity maps by default (extendable to about one mile) and lets users hide start times. Polar is not in the toolkit.
  - Page(s): https://bellingcat.gitbook.io/toolkit/more/all-tools/strava (2026-10-27)
  - Proposed: **keep**. The note is a 2018 historical account focused on Polar; not addressed.
