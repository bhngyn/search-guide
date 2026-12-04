# Bellingcat resources: re-screen under the widened scope (2026-12-04)

Saved by the main session from the agent's reply (the agent could not write files). Agent scratch (listings, article text): /private/tmp/claude-501/s/060668695881/scratchpad/bc_api/all.json and art/. Read with `distilled/bellingcat_candidates.md` and `distilled/REVIEW_berkeley_protocol_2026-12-04.md`.

## Summary

All 28 archive pages re-listed (276 articles). 38 articles fetched (2–3 s apart, all HTTP 200), 13 tool checks. 15 exclusions re-judged (8 in, 7 out). 33 ranked candidates (11 high, 14 medium, 8 low); 9 more judged from title only. The 2026-12-03 fetch list was not saved, so anything not in the allowlist counts as new.

Gaps Bellingcat does not fill: detecting synthetic video, audio or faces (only a consumer guide to AI product photos, #24); how to hash a file or keep a digital custody log (only mentioned inside the Auto Archiver articles; the 2022 one warns a hash in a spreadsheet isn't forensic proof on its own). These still need the Protocol.

## 1. Re-judged exclusions

| Item | Verdict | Why |
|---|---|---|
| Vicarious trauma (2018) | Include (#7) | In scope now; viewing precautions, warning signs (Protocol p. 48) |
| Mental hygiene (2022) | Include (#8) | Blur, moral injury, extremist text |
| Recognising SGBV (2023) | Include (#9) | Red flags; legal warning on images of minors |
| Alias LinkedIn profiles (2019, allowlisted) | Include in part (#15) | Private viewing mode; describe alias trade-off (Protocol pp. 28, 41), don't recommend |
| TrueCaller/GetContact apps (2019) | Still exclude | Databases built from others' contacts without consent (Protocol pp. 12–13, 27–28) |
| SearchFace (2019) | Still exclude | Face recognition; Protocol p. 64 needs a forensic expert |
| Weapons and munitions ID | Include (#11, 19–23, 25) | Often the central evidentiary question; durable methods |
| Chemical-agent guides | Still exclude | Science explainers (except CBRN evidence, #33) |
| BGP/ASN routing (2024) | Include, low (#30) | Niche but real |
| Crypto tracing (2019) | Include, low (#29) | Public data; follow funds to an exchange |
| OnionScan dark-web scraping (2016) | Still exclude | Dated; point covered by tracking-ID technique |
| ML civilian-harm classifier (2026) | Still exclude as technique | Covered by "Audit batch output" |
| TweetDeck / Twitter geofenced search | Still exclude | Gone |
| Reverse-image engine comparison (2019) | Still exclude | Covered |
| Dubai skyline (2024) | Still exclude as new | Existing case; eye-level perspective trick could be added |

## 2. Ranked candidates

WSE = possible new chapter "Working safely & ethically" (else Sensemaking). PHE = "Preserving & handling evidence" (else Archives & the past). "Responds" = HTTP 200 on 2026-12-04, nothing more. Allowlist entry: url — title — date.

### High

1. **Archive Telegram posts and whole channels** (PHE). Save media "as a file" (keeps metadata), screenshot for user and timestamp, keep JSON, export channels as HTML/JSON by date range, translate via export. Export menu tool-specific (not on macOS in 2022).
   https://www.bellingcat.com/resources/how-tos/2022/03/08/how-to-archive-telegram-content-to-document-russias-invasion-of-ukraine/ — How to Archive Telegram Content to Document Russia's Invasion of Ukraine — 2022-03-08
2. **What a capture must contain, including a hash** (PHE). Archive link, screenshot, title, upload time, archive timestamp, hash; for video thumbnails and duration. Hash in a spreadsheet isn't forensic proof alone. Dedicated accounts, private storage, don't publish everything. Repo responds (pushed 2026-11-30).
   https://www.bellingcat.com/resources/2022/09/22/preserve-vital-online-content-with-bellingcats-auto-archiver-tool/ — Preserve Vital Online Content With Bellingcat's Auto Archiver — 2022-09-22
3. **Match the archiving tool to the job** (PHE, tool note). Wayback/archive.today for a few URLs; ArchiveWeb.page for logged-in pages; Auto Archiver for bulk (2025 adds chain-of-custody, hashing, timestamping). Store in the cloud too. archiveweb.page responds.
   https://www.bellingcat.com/resources/2025/08/13/the-open-source-tool-that-has-preserved-150000-pieces-of-online-evidence/ — The Open Source Tool That Has Preserved 150,000 Pieces of Online Evidence — 2025-08-13
4. **Weigh transparency against harm before publishing** (WSE). Dilemmas: geolocation exposing a civilian filmer; cropping an execution image; obscuring extremist language; research on relatives. Points to Berkeley Protocol ethics, Gray Spectrum, Essex HRBA.
   https://www.bellingcat.com/resources/2023/09/18/notes-from-the-digital-field-ethical-dilemmas-in-open-source-research/ — Notes from the Digital Field: Ethical Dilemmas in Open Source Research — 2023-09-18
5. **Combined public data can expose people: the mosaic effect** (WSE). Polar's map led from a sensitive site to a person's exercise history and home. Harm lesson, not how-to; feature reportedly withdrawn.
   https://www.bellingcat.com/resources/2018/07/08/strava-polar-revealing-homes-soldiers-spies/ — After Strava, Polar is Revealing the Homes of Soldiers and Spies — 2018-07-08
6. **Test whether footage gives away a private address** (WSE; case 1). 178 police vlog clips; 23 incidents geolocated to addresses. Blurring faces isn't enough.
   https://www.bellingcat.com/resources/2018/02/10/dutch-police-social-media-activity-raise-privacy-concerns/ — Dutch Police Social Media Activity Raise Privacy Concerns — 2018-02-10
7. **Limit exposure to graphic footage; know the warning signs** (WSE). Mute first, preview thumbnails, autoplay off, learn warning words; triggers; warning signs; step back, talk, counselling.
   https://www.bellingcat.com/resources/2018/10/18/prevent-identify-address-vicarious-trauma-conducting-open-source-investigations-middle-east/ — How to Prevent, Identify and Address Vicarious Trauma — While Conducting Open Source Investigations in the Middle East — 2018-10-18
8. **Build resilience: blur, mute, set boundaries** (merge with 7). Blur extensions (name none), muted fast-forward pass, boundaries, moral injury, extremist text, volunteers may skip.
   https://www.bellingcat.com/resources/2022/11/23/how-to-maintain-mental-hygiene-as-an-open-source-researcher/ — How to Maintain Mental Hygiene as an Open Source Researcher — 2022-11-23
9. **Recognise SGBV and handle it lawfully** (WSE or Images). Red flags; images of minors are illegal to view/save/share in many jurisdictions even for research; do no harm; consent; Murad Code. URL typo "researche" is real.
   https://www.bellingcat.com/resources/2023/03/03/sexual-and-gender-based-violence-open-source-researche-osint-digital/ — Recognising Sexual and Gender-Based Violence as an Open Source Researcher — 2023-03-03
10. **TikTok exact upload time and view count from page source** (Images or Verification). createTime, playCount; original-sound reuse; Duet/Stitch; Linktree. Tool-specific 2022, re-verify.
    https://www.bellingcat.com/resources/how-tos/2022/11/02/how-to-investigate-tiktok-using-tiktok-ukraine-research/ — How to Investigate TikTok Like a Pro – Part II: Using TikTok for Ukraine Research — 2022-11-02
11. **Identify explosive ordnance from images, safely** (Images). Verify first; markings and colours; scale; context and date ranges; debris; Open Source Munitions Portal (refused check, 403); never approach ordnance.
    https://www.bellingcat.com/resources/how-tos/2024/07/31/a-beginners-guide-to-identifying-explosive-ordnance-in-social-media-imagery/ — A Beginner's Guide to Identifying Explosive Ordnance in Social Media Imagery — 2024-07-31

### Medium

12. **Validate a leaked document set** (Verification). Unedited originals; metadata vs content (camera model vs phone's shadow); filenames and dates; scrutinise newsworthy files hardest. Leave out leaked-data lookups and booking codes.
    https://www.bellingcat.com/resources/2021/11/17/the-data-and-the-dossier-validating-the-wagnergate-operation/ — The Data and the Dossier: Validating the "Wagnergate" Operation — 2021-11-17
13. **What a VPN and Tor do and don't hide** (WSE). Supports Protocol p. 39.
    https://www.bellingcat.com/resources/2022/04/22/how-to-beat-russias-block-on-bellingcat/ — Bellingcat is Banned in Russia. Here's How to Beat the Block — 2022-04-22
14. **Keep research on a separate device and number** (WSE). Virtual Android, dedicated account, GPS spoofing; ToS and virtual-identity caveat.
    https://www.bellingcat.com/resources/how-tos/2018/08/23/creating-android-open-source-research-device-pc/ — Creating an Android Open Source Research Device on Your PC — 2018-08-23
15. **View profiles without alerting the subject** (WSE). LinkedIn private mode; own employer can tip off; alias trade-off. Already allowlisted (2019-03-21 LinkedIn guide).
16. **Read heat-map data with its biases in mind** (Geolocation). Strava shows only app users; cross-check imagery; spoofing; Burning Man.
    https://www.bellingcat.com/resources/how-tos/2018/01/29/strava-interpretation-guide/ — How to Use and Interpret Data from Strava's Activity Map — 2018-01-29
17. **Don't amplify, and don't over-attribute** (Sensemaking, reporting; Protocol pp. 13, 71).
    https://www.bellingcat.com/resources/how-tos/2020/04/15/how-not-to-report-on-russian-disinformation/ — How (Not) To Report On Russian Disinformation — 2020-04-15
18. **Search a clip's watermark and visible phrases to find the original** (Verification; mostly covered).
    https://www.bellingcat.com/resources/2021/11/01/a-beginners-guide-to-social-media-verification/ — A Beginner's Guide to Social Media Verification — 2021-11-01
19. **Identify a drone from its controller screen** (Images). Likely type, not certain model.
    https://www.bellingcat.com/resources/2024/01/19/identifying-small-drones-from-screenshots-and-displays/ — Identifying Small Drones from Screenshots and Displays — 2024-01-19
20. **Read affiliation from uniforms, insignia, weapons and flags** (Images). Never one feature alone.
    https://www.bellingcat.com/resources/how-tos/2018/07/09/digitally-verify-middle-east-conflicts/ — How to Digitally Verify Combatant Affiliation in Middle East Conflicts — 2018-07-09
21. **Test footage against the rules that govern it** (People & orgs). Identify the less-lethal weapon; find the use-of-force policy or court order; test each use.
    https://www.bellingcat.com/resources/2026/01/27/less-lethal-weapons-guide/ — Identifying 'Less-Lethal' Weapons Used By DHS Agents in US Immigration Raids and Protests — 2026-01-27
22. **Check dramatic explosion claims against physics and place** (Verification).
    https://www.bellingcat.com/resources/2026/03/30/explosive-misinformation-a-guide-to-mushroom-clouds-sonic-weapons-and-disintegration/ — Explosive Misinformation: A Guide to Mushroom Clouds, 'Sonic Weapons' and Disintegration — 2026-03-30
23. **Use tourists' photos of museum pieces to identify a weapon** (Images); shoe-size scale.
    https://www.bellingcat.com/resources/2014/07/27/arms-identification-with-wikipedia-holiday-photographs-and-shoe-size-conversion-charts/ — Arms Identification With Wikipedia, Holiday Photographs, and Shoe Size Conversion Charts — 2014-07-27
24. **Spot AI-generated listings by checking images against each other** (AI or Images). Doesn't close the deepfake gap.
    https://www.bellingcat.com/resources/2025/03/25/detecting-ai-products/ — Don't Get Scammed! Tips For Spotting AI-Generated Fake Products Online — 2025-03-25
25. **Monitor a conflict where access is poor** (Images; second citation for 11 and 20).
    https://www.bellingcat.com/resources/how-tos/2025/09/01/a-guide-to-monitoring-conflict-amidst-a-sea-of-misinformation/ — A Guide To Monitoring Conflict Amidst a Sea of Misinformation — 2025-09-01

### Low

26. **Spot campaigns through co-occurring hashtags** (tool likely broken, last push 2024-06-23).
    https://www.bellingcat.com/resources/how-tos/2022/05/11/this-new-tool-lets-you-analyse-tiktok-hashtags/ — This New Tool Lets You Analyse TikTok Hashtags — 2022-05-11
27. **TikTok research-account privacy** (mostly superseded by 10).
    https://www.bellingcat.com/resources/2020/05/25/investigate-tiktok-like-a-pro/ — Investigate TikTok Like A Pro! — 2020-05-25
28. **GitHub investigation with Octosuite** (repo pushed 2026-10-26).
    https://www.bellingcat.com/resources/2023/01/20/octosuite-a-new-tool-to-conduct-open-source-investigations-on-github/ — Octosuite: A New Tool to Conduct Open Source Investigations on GitHub — 2023-01-20
29. **Follow cryptocurrency to an exchange** (walletexplorer.com responds).
    https://www.bellingcat.com/resources/how-tos/2019/03/26/how-to-track-illegal-funding-campaigns-via-cryptocurrency/ — How To Track Illegal Funding Campaigns Via Cryptocurrency — 2019-03-26
30. **See who connects an organisation to the internet** (bgp.tools, RIPEstat respond).
    https://www.bellingcat.com/resources/2024/03/01/using-open-source-internet-routing-tools-to-monitor-a-sanctioned-russian-bank/ — Using Open Source Internet Routing Tools to Monitor a Sanctioned Russian Bank — 2024-03-01
31. **Find tools through a maintained directory** (toolkit responds).
    https://www.bellingcat.com/resources/2024/09/24/bellingcat-online-investigations-toolkit/ — Find the Right Open Source Research Tools With Bellingcat's New Online Investigations Toolkit — 2024-09-24
32. **Structure a report for its audience** (overlaps checklist 13, 15).
    https://www.bellingcat.com/resources/2019/07/12/how-to-tell-stories-a-beginners-guide-for-open-source-researchers/ — How To Tell Stories: A Beginner's Guide For Open Source Researchers — 2019-07-12
33. **Chain of custody as defending each step to a hostile lawyer** (PHE, supporting only; physical sampling).
    https://www.bellingcat.com/resources/2014/08/12/cbrn-warfare-and-the-collection-of-useful-evidence/ — CBRN Warfare and the Collection of Useful Evidence — 2014-08-12

### Fetched and set aside

First Steps to Getting Started (2021, community advice); MetaUseful & MetaCreepy (2015, covered); Iron March leak guide (2019, leaked data not open source; privacy).

### Judged from title only (fetch later)

Gaza damage tool (2023-11-15, likely duplicates the Iran tool); https://www.bellingcat.com/resources/2021/01/14/understanding-police-use-of-less-lethal-munitions/ ; https://www.bellingcat.com/resources/how-tos/2018/11/19/using-time-lapse-satellite-imagery-detect-infrastructure-changes-case-studies-via-myanmar-nigeria-south-china-sea/ ; https://www.bellingcat.com/resources/2016/12/06/vacuuming-image-metadata-wayback-machine/ ; https://www.bellingcat.com/resources/how-tos/2018/09/05/scrape-interactive-geospatial-data/ ; https://www.bellingcat.com/resources/2020/12/14/navalny-fsb-methodology/ (purchased data: counter-example only); third hackathon results (2023-06-16); Geolocating a US Far-Right Fight Night (2024-03-15); Searching the Earth (2015-07-25).

## 3. Placement

- "Working safely & ethically" works as a new chapter: #4–9, 13–15, with cases (police vlogs, Polar map, the URL-preview article already allowlisted).
- "Preserving & handling evidence": strong techniques (1–3, 33) but too few narrative cases — fold into Archives & the past (or pair with Protocol material).
- Weapons (#11, 19–23, 25): two or three techniques in Images & video, not a chapter.

## 4. Possible worked cases

1. The police vlogger's garden call (#6) — strong.
2. The jogger at the airbase (#5) — strong; tell without names.
3. The fake Zelenskyy TikTok (#10) — re-verify fields.
4. The Wagnergate files (#12) — omit lookup-service and booking-code steps.
5. The "Ever Given container" (#18) — medium.
6. The mortar round in Donetsk (#11) — medium; reads like a guide.
