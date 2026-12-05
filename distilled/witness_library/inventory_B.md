# WITNESS Library inventory: slice B

Reviewed 2026-12-05. Slice B has 107 library entries: 45 are English resources (or English-titled videos and courses) and 62 are translations or non-English items. Every English PDF in the slice downloaded and was read with `pdftotext`. Videos and the two online courses were not watched or taken; they are inventoried from their landing pages and, where one exists, from the PDF version of the same material.

## Notes that apply to the whole slice

- **Licence.** The library's FAQ page (https://library.witness.org/faq/) says WITNESS resources are licensed CC BY-NC 4.0, and elsewhere on the same page says "Attribution-ShareAlike". Each landing page says "free to download, use and remix". Where a PDF prints its own licence, that is given below. Where it prints none, the entry says "not stated in the PDF".
- **Allowlist.** `lessons.md` currently cites WITNESS only through `blog.witness.org`. None of the `library.witness.org` landing pages or the mediafire PDF links below are in a WITNESS allowlist yet, so `check_citations.py` will need them added before any of this is cited. The mediafire links are redirecting download links; the landing page is the stable URL to cite.
- **Berkeley Protocol page numbers.** The Protocol PDF is not in this environment, so where a conflict is noted the Protocol position is taken from what `lessons.md` already cites (with its page numbers). No new Protocol page numbers are given here.
- **Not in this slice.** "How To Batch Export Videos from Telegram" (236325), "Downloading Livestreams and Other Videos from Social Media" (2878) and "Should I Collect and Archive These Videos?" (2556) are in slice A. The 2026 archiving guide in this slice covers the same ground (yt-dlp, exporting from chat apps, the should-I-collect questions) and is inventoried in detail below.
- **Page numbers.** "PDF p." means the page of the PDF file. For the 2026 archiving guide the PDF page equals the printed page. The aerial-attacks guide is laid out as two-page spreads, so both are given.

---

## 1. Archiving and preservation

### 1.1 Archiving Video for Human Rights: A Practical Guide to Preserving Audiovisual Evidence for Justice and Truth-Telling in an Age of Manipulation, Denial, and Doubt

- **Landing page:** https://library.witness.org/product/archiving-video-for-human-rights/ (id 239101)
- **Date:** products.json says 2016-11-25, which is wrong for this document. The PDF prints "October 2026, Version 1.0" (PDF p. 2) and its file was created 11 November 2026. It says it is an update to the Activists' Guide to Archiving Video, "first published in 2013" (p. 4). Cite it as 2026.
- **Format:** guide, 171 pages. Also a one-page poster and a postcard (the postcard PDF has no extractable text).
- **PDF:** https://www.mediafire.com/file_premium/tmwziw1pbfeqj65/EN_Archive-Guide_Witness_112026.pdf/file (poster: https://www.mediafire.com/file_premium/2mm305ccfohkumh/EN_WITNESS-ARCHIVE-GUIDE_POSTER_112026.pdf/file)
- **Licence:** CC BY-NC 4.0, printed on p. 2.
- **Summary:** A full workflow for keeping video usable as evidence: creating, transferring, collecting, organizing, storing, cataloguing, preserving and sharing. It is written for activists, journalists and open-source researchers with little archiving experience and few resources. It is current on yt-dlp, chat-app exports, hashing commands, Content Credentials, AI-generated media and AI un-blurring. It paraphrases the Berkeley Protocol's capture list (pp. 69–70) and collector metadata (p. 86), so it is aligned with the Protocol.
- **Relevance: high.** This is the single most useful resource in the slice. It is recent, practical, and fills several gaps in the "Collecting & preserving" chapter.

Teachings (page numbers confirmed against the PDF):

| # | Teaching | Page | Status | Where it would land |
|---|---|---|---|---|
| 1 | Download social-media video with yt-dlp and save the platform's metadata with it: add `--write-info-json`, which writes a `.info.json` file beside the video. The metadata carries provenance information and supports verification. | 73 | NEW. "Match the archiving tool to the job" names yt-dlp but gives no options. | Collecting & preserving: new technique "Download a video with its platform metadata", or extend "Match the archiving tool to the job". |
| 2 | Platforms normally serve only derivatives (lower-bandwidth copies made for streaming), not the uploaded original with its metadata. Download the best available quality, which is yt-dlp's default. `-F` lists formats and `-f` picks one. | 74 | NEW detail. The guide says uploads strip metadata but does not say a download is a derivative. | Same technique as 1. |
| 3 | Name downloaded files from the platform's video ID, upload date and uploader ID with yt-dlp's `--output` template. Avoid titles and uploader names in file names, because they are often too long and contain characters that break systems and backups. | 74, 88 | NEW. | Same technique as 1, or "Describe each saved item so others can use it later". |
| 4 | Batch download: give yt-dlp a playlist URL, or a text file with one URL per line using `--batch-file`. | 75 | OVERLAP with "Match the archiving tool to the job" (says yt-dlp "can download many videos at once"). WITNESS adds the exact option. | Tool note for yt-dlp. |
| 5 | For sites that need a login (the guide names x.com), log in with a browser, close it, then pass the session with `--cookies-from-browser firefox`. Firefox is recommended because Chrome on Windows may lock its cookie database. | 75 | NEW. Should carry the guide's existing advice to use a dedicated research account, not a personal one ("Keep your own phone and accounts out of the research"). | Tool note for yt-dlp. |
| 6 | Stacher.io is a graphical front end for yt-dlp for people who do not use the command line. It is not open source. | 72–73 | NEW. | Tool note for yt-dlp. |
| 7 | Free video-downloader apps and browser extensions are often unsafe. Extensions are the riskier kind, because with broad permissions they can read passwords, web traffic and saved credentials. Check the developer, the "last updated" date and the permissions asked for. | 71 | NEW. | Working safely & ethically, Opsec: extend "Know what your tools reveal, and use material lawfully", or a new technique "Vet a downloader before you install it". |
| 8 | Archive Today can get past paywalls but saves only text and images, not video. The Wayback Machine saves video and dynamic content inconsistently and cannot save pages behind a login. News publishers increasingly block the Internet Archive's crawler to stop AI companies scraping them through it. | 76–77 | OVERLAP with "Match the archiving tool to the job" ("The Wayback Machine alone often does not keep the video"). The Archive Today limit and the publisher blocking are citation-worthy additions. | Extend "Match the archiving tool to the job"; update the archive.today tool note. |
| 9 | A copy on the Wayback Machine or Archive Today may be enough if you only need to reference an item or show it was online at a given time. If you will use the material more substantially, keep your own local copy. Third-party archives can remove content (the Internet Archive has removed material after publishers' copyright suits) and can leak user data (a 2024 attack on the Internet Archive exposed data of 31 million users). | 77–78 | NEW as a decision rule. Consistent with the Protocol's working-notes versus evidence distinction as the guide states it in "Capture everything you would need to prove what you saw". | Extend "Archive a post when you first see it". |
| 10 | Chat apps usually re-compress media and strip metadata. To get the original file, ask the sender to send it on WhatsApp as a "Document", on Telegram as a "File", or on Signal as a zip (100 MB limit). | 63, 78 | OVERLAP for Telegram ("Save Telegram media as files, and export whole channels"). WhatsApp and Signal are NEW. | Extend "Save Telegram media as files…" or new technique "Ask a source to send the original file, not a compressed copy". |
| 11 | WhatsApp and Telegram can bulk-export whole chats and channels from inside the app. (The guide links to step-by-step instructions; it does not print them.) | 78 | OVERLAP for Telegram. WhatsApp is NEW but thin: no steps in the PDF. | Same as 10. |
| 12 | The effect of a chat app on a file can be shown by comparing metadata: the guide shows MediaInfo output for a camera original and for the same video after it passed through Signal, where the recording date and location are gone. | 80 | NEW as a worked example. | Verification, "Check an image fully, including its metadata", or Collecting & preserving. |
| 13 | When you receive a file, do four things: scan it for malware; check the transfer is complete (file count and total size match, play a sample); check hashes if the sender gave them; record who collected what, when, and where or how. Do not delete from the card or camera until the copy is confirmed. | 82–83, 86 | OVERLAP with the tool note "Free tools for checking video files you receive (2020)" and "Keep a chain-of-custody log for every item". WITNESS 2026 is a newer citation for the same routine. | Could promote the 2020 tool note into a technique "Check every file you receive". |
| 14 | Whenever you can, get the video from the person who filmed it and ask for the camera original file. When a video is found on social media, try to reach the uploader and ask for the original (the Bangladesh Protest Archive did this). | 80–81 | OVERLAP with "Find the first uploader, not the aggregator" (verification side). The preservation reason (original file keeps embedded date and location) is the added detail. | Add a cross-link from "Keep one untouched original…". |
| 15 | A submission form should ask for as few things as possible: filmer's name and contact (if safe), submitter's if different, date and time recorded, location, a short description, and security restrictions or consent. | 81 | NEW. | Collecting & preserving: new technique "Ask sources for six facts with every file". |
| 16 | A public submission form can be attacked: malicious uploads, code injection, or flooding. Use input validation, anti-bot checks, encryption in transit, and tell submitters what not to send. | 82 | NEW, medium value (for teams that take submissions). | Working safely & ethically, Opsec. |
| 17 | Hash choice depends on the threat. If someone might deliberately substitute a file with the same hash (a "hash collision" attack), or you need high assurance, use SHA-256 or SHA-512. MD5 and SHA-1 are acceptable only for catching accidental corruption or an interrupted transfer; they are faster and easier to compare by eye. | 41 | NEW explanation, with a mild CONFLICT: see "Conflicts" below. | Extend "Hash each file when you collect it, and recheck it later". |
| 18 | On a Mac, `shasum` with no option gives SHA-1, not SHA-256; use `shasum --algorithm 256`. On Windows, `Get-FileHash` defaults to SHA-256. | 42–43 | OVERLAP with "Hash each file…" (already gives `shasum -a 256` and the Windows default). The Mac default is a useful warning the guide lacks. | One sentence in "Hash each file…" or the hashing tool note. |
| 19 | When you record a hash, record three things with it: the file name, the hash function used, and the date you hashed. A hash shows the file is intact only from the time of hashing. | 41, 44 | OVERLAP ("A hash shows only that a file has not changed since it was hashed"). The three-field record is a small addition. | "Hash each file…". |
| 20 | When you send files, send their hashes too, so the recipient can run the hashes again and compare. | 56 | OVERLAP ("Compare copies of a file by their hashes"; 2020 tool note). | None needed. |
| 21 | Put each video, or each set that belongs together, in an "information package": a clearly and uniquely named folder holding the files plus a text file of key facts (IDs, source and chain of custody, context, hashes, rights and restrictions). Keep files that were created or posted together in one package ("original order") and do not mix unrelated files. | 55, 89–92 | NEW. The guide says to describe items in a spreadsheet row; it has nothing on packaging. | Collecting & preserving: new technique "Package each item with its documentation". |
| 22 | To make a package tamper-evident, add a manifest listing every file with its hash, then hash the manifest. The BagIt standard does this, and the free tool DART creates and validates BagIt packages ("bags"). Any later change makes the bag fail validation, so do not put private information in a bag that you would not want preserved and shared. | 92–94 | NEW. | Same new technique as 21, plus a tool note for BagIt/DART. |
| 23 | Do not rename files a camera or phone named, and do not reorder them. The names show sequence and which device made the file (for example `IMG_5610.MOV`, `IMG_5611.MOV` versus `20241022_085120.mp4`), and some video formats need the original names and folder tree to play. Rename only when a name has reserved characters, spaces or is very long. | 55, 87–88 | NEW. (The 2020 tool note says to remove characters that break software; this adds the rule not to rename otherwise, and why.) | Extend "Keep one untouched original and work only on copies". |
| 24 | Keep a total file path under 260 characters, because many Windows programs cannot handle longer ones. | 88, 97 | NEW, minor. | Same as 23. |
| 25 | Syncing is not backup. A synced folder mirrors changes, so a file deleted or changed in one place is deleted or changed in the other, and you cannot restore from it. | 110 | NEW. | Extend "Keep one untouched original…" (it already has the 3-2-1 rule). |
| 26 | RAID is not backup either. It lets a storage box survive a failed drive, but it does not bring back a corrupted, deleted or altered file. | 105 | NEW. | Same as 25. |
| 27 | 3-2-1: at least three copies, on at least two kinds of storage, at least one in a different place. Add "institutional separation": if your organization is under threat, keep a copy with another trusted organization that does not face the same threat. Buy backup drives from different manufacturers to avoid a shared batch fault. | 98, 101, 109 | OVERLAP with "Keep one untouched original…" (3-2-1 is there, citing the Protocol). Institutional separation and mixed manufacturers are NEW details. | "Keep one untouched original…". |
| 28 | Keep archival originals on a separate device or volume from everyday working files, give each person the least access they need, and make sure access does not depend on one person. | 107–108 | OVERLAP ("keep originals and working copies on separate storage… Limit who can open the storage"). The single-person warning is new. | "Keep one untouched original…". |
| 29 | Check fixity (that files are unchanged) on a schedule, for example yearly, and after each move to new storage. Fixity Pro is a free desktop tool that re-hashes a collection on a schedule and reports changed, added, removed or moved files. | 110–111 | OVERLAP for the practice ("regularly re-check the hashes"). Fixity Pro is a NEW tool. | Tool note. |
| 30 | For drives shared between Windows, Mac, Linux and phones, format as exFAT. FAT32 cannot hold a file over 4 GB, which matters for video. Reformatting erases the drive, so do it before use. | 60, 101 | NEW, practical. | Tool note, or a sentence in a transfer technique. |
| 31 | In the field, offload to two separate devices before deleting from the camera or card. Prefer a cable or drive to pulling the card. SSDs travel better than hard disks. | 59 | NEW, medium (aimed at filmers). | A "what filmers should do" technique if one is added. |
| 32 | Content Credentials (C2PA) are still being rolled out. Some new devices write them (the guide names Google Pixel 10 phones and certain Canon, Sony and Leica cameras). You can inspect them with the Verify tool on the Content Credentials website, which runs in the browser and does not upload the file. Since version 2.0 (2024) the C2PA specification covers "machine" provenance; human or organizational identity is added through a separate specification from the Creator Assertions Working Group. Attaching identity is a surveillance risk and must stay voluntary. | 44, 46, 85, 95 | OVERLAP with "Read content credentials as a file's history, not as proof". The Verify tool running locally, the named devices, and the machine/human split are citation-worthy additions. | Extend that technique; tool note for Verify. |
| 33 | Embedded metadata is not always accurate: a device clock may be wrong, a location may be derived badly, and metadata can be edited unless it is cryptographically signed. After a file is transcoded (for example by a social platform), the metadata describes the new file. Use MediaInfo for video and audio and ExifTool for photos. | 47, 81 | OVERLAP with "Check an image fully, including its metadata" and "Validate leaked files against themselves and each other" ("Platforms and apps re-encode files, so the metadata may describe a later copy"). MediaInfo for video is a useful named tool. | Tool note for MediaInfo. |
| 34 | Before collecting from social media, check for fakes with SIFT (Stop, Investigate the source, Find better coverage, Trace to the original context); look for disclosure marks (Content Credentials, Google's SynthID, Meta's Content Seal) knowing they are not fully rolled out and can be avoided; treat AI detectors as complementary only. | 79, 84 | OVERLAP with "Treat manipulation detectors as weak evidence", "Read content credentials…" and "Read laterally to learn who is behind a source". SIFT by name and the list of disclosure systems are NEW. | Verification chapter, small addition. |
| 35 | If you knowingly collect AI-generated or manipulated media (for example to study a disinformation campaign), label it as such in the package and the catalogue. Record what is known: model or platform, kind of change, prompt, creation date, referenced media. Say plainly what you could not determine. | 79, 119 | NEW. | Collecting & preserving, extend "Describe each saved item so others can use it later"; or Synthetic media group. |
| 36 | If you use generative AI to alter footage (for example to hide a face or voice), keep the untouched original, log each use (timecode, tool, prompt, reason) and label the altered version. | 52 | NEW. | Working safely & ethically, or "Keep one untouched original…". |
| 37 | AI can undo face blurring. Blurring degrades the image but leaves information that AI tools can increasingly reconstruct. Fully covering the area with a solid block (a "black square") is safer. Better still, plan anonymity through filming, keeping and sharing. | 160 | NEW and important. The guide recommends blurring in several places ("Ask for consent before you republish footage of people", "Test whether what you publish gives away a private place"). | Working safely & ethically, Ethics and privacy: new technique "Cover a face completely; a blur can be undone", and amend the blurring advice elsewhere. |
| 38 | To strip metadata from a copy you will share, transcode it (HandBrake, VLC, FFmpeg). On a phone, sending the video to Signal's "Note to Self" and saving it again does the same. Use ExifTool to check what is left. Do this only on a sharing copy; keep the original. | 157 | OVERLAP with "Check what your own files reveal before you share them" (principle). The methods are NEW. | Extend that technique. |
| 39 | Add a graphic-content field to the catalogue so colleagues are warned before they open an item. The guide's example uses a 0–4 scale, from no graphic imagery to sustained violence or a death. | 70, 122 | NEW. The guide has viewing tips but no catalogue flag. | Wellbeing: extend "Make resilience a team practice", and "Describe each saved item…". |
| 40 | Viewing tips: turn off auto-play, mute after the first listen if sound is not needed, cover the graphic part of the image with a hand or a sticky note, take breaks, do not work alone. | 70, 140 | OVERLAP with "Reduce the impact of graphic material". Second source only. | None needed. |
| 41 | Data minimization: collect only what the purpose needs. Before collecting, ask: is there a clear reason, do you have the resources, are you the right party, is there consent, how will access be controlled, and what is the plan to keep or destroy the collection? | 64–66 | OVERLAP with "Collect only what the question needs". The "are you best placed" and "plan for destruction" questions are additions. | Small extension. |
| 42 | Write a collection policy: scope (place, period, subject), sources, conditions, and how items are removed. The Rohingya Genocide Archive's selection guidelines are printed as a worked example. | 67–68 | NEW, medium. | "Archive whole sources, and decide what matters later". |
| 43 | Cryptographic hashes find only exact duplicates. Perceptual hashing (for example PDQ, used in Bellingcat's Auto Archiver) finds near-duplicates. Collecting from the earliest known source reduces duplicates in the first place. | 83–84 | OVERLAP (Auto Archiver tool note mentions perceptual hashing). | None needed. |
| 44 | Basic chain-of-custody record: what was collected, who collected it, date and time, where and how. An email header or a download log can supply these. The guide repeats the Berkeley Protocol's list: collector's name, IP address of the machine, virtual identity used, time stamp. PREMIS is the international standard for detailed provenance metadata. | 86 | OVERLAP with "Keep a chain-of-custody log for every item" and "Capture everything you would need to prove what you saw". Fully consistent with the Protocol. | None needed; could be a second citation. |
| 45 | Platforms sometimes spare graphic content from takedown when it has documentary or public-interest value. Factual, objective context in the title and description helps, but is no guarantee, so never rely on a platform as storage. | 156 | NEW for the guide (it explains takedowns but not what uploaders can do). | Collecting & preserving intro, or a filmer-side technique. |
| 46 | Pew Research Center found 38% of a sample of web pages that existed in 2013 were gone by 2023, and that nearly 1 in 5 tweets disappeared within about four months in 2023. In 2017 YouTube's automated flagging removed thousands of Syria videos. | 9–10 | NEW supporting facts for "Save a copy before the page disappears". Check the Pew figures at the source before citing; the guide says "1,000,000 random websites" while the tweet figure comes from a different part of the same study. | Chapter intro or "Save a copy before the page disappears". |
| 47 | If you use AI tools to describe or catalogue footage, do not upload sensitive or identifying material, keep a person checking the output, disclose the use, and first ask whether a plain script would do the job. | 141 | OVERLAP with the "Searching with AI" chapter generally. | Minor. |

Also in the guide, lower priority for us: storage hardware comparisons (pp. 99–107), cataloguing tool reviews of Uwazi, Tainacan, FileMaker and spreadsheets (pp. 125–137), partner archives and deposit agreements (pp. 147–149), copyright (pp. 160–163).

### 1.2 Activists' Guide to Archiving Video

- **Landing page:** https://library.witness.org/product/activists-guide-to-archiving-video/ (id 1421), 2015-12-21. PDF is version 1.2, 30 August 2017, 96 pages.
- **PDF:** https://www.mediafire.com/file/kt9h4qdfh8cx2ff/ArchiveGuide_v1_2_30Aug2017.pdf
- **Licence:** CC BY-NC-SA 3.0 Unported (PDF p. 2).
- **Summary:** The predecessor of 1.1, with the same eight-stage workflow. Tool advice dates from 2013–2017.
- **Relevance: low.** Superseded by the 2026 guide, which says it is the update. Cite the 2026 guide instead. Listed as also available in Arabic, Spanish and Portuguese.

### 1.3 Quick Guide to Video Archiving

- **Landing page:** https://library.witness.org/product/quick-guide-to-video-archiving/ (id 236796), 2024-05-01. PDF is "V1.1", file created 10 October 2024; the cover says it was developed as part of the Video as Evidence Environmental Defense Guide (2023).
- **Format:** mini-guide, 9 pages. **PDF:** https://www.mediafire.com/file_premium/b38mlzzgmap2cm3/FY25_Archiving_QuickGuide_V1.1_EN.pdf/file
- **Licence:** not stated in the PDF.
- **Summary:** A nine-page version of the archiving workflow: capture metadata, hash early, organize into packages, catalogue in a spreadsheet, store with 3-2-1, plan for the long term. Ends with a list of free tools.
- **Relevance: medium.** Almost all of it is in 1.1 in fuller form. Useful as a short citation. Teachings:
  - Hash as early as possible, at capture or first download, and recheck periodically (PDF p. 3). OVERLAP with "Hash each file when you collect it, and recheck it later".
  - "SHA-1 / MD5 are common hash algorithms for verifying file integrity" (PDF p. 3). CONFLICT, mild: see "Conflicts" below.
  - Do not rename camera files; no special characters, diacritics or spaces in names; put related files in an information package (PDF pp. 4–5). Same as 1.1 items 21 and 23: NEW to the guide.
  - One table per kind of thing (videos, events, people), each row with a unique ID; choose one date format such as yyyy-mm-dd; keep a list of preferred terms (PDF p. 6). OVERLAP with "Describe each saved item so others can use it later". The date-format rule is a small NEW detail.
  - 3-2-1; replace storage media about every 5 years; pick one day a year to check files (PDF pp. 7–8). OVERLAP with "Keep one untouched original…". The five-year figure is a NEW detail (the 2026 guide says only "every few years", p. 110).
  - Tool list (PDF p. 9): Hash Droid, QuickHash, rsync, Robocopy, TeraCopy, Save, Bagger, DART, ExifTool, MediaInfo, FFmpeg, HandBrake. Candidates for tool notes; none tested here.
  - Note: the metadata list on PDF p. 2 is partly an image. Only "Chain of custody" extracted as text.
- Translations: Spanish (236986, "Guía rápida para la preservación digital de videos", PDF dated 08/2023) and Portuguese (236628, PDF dated 2023-09-28) are earlier-dated versions of this guide.

### 1.4 7 Important Tips before Archiving and Preserving War Footage

- **Landing page:** https://library.witness.org/product/7-important-tips-before-archiving-and-preserving-war-footage/ (id 237293), 2024-10-02. PDF created 27 October 2023.
- **Format:** tip sheet, 9 slides. **PDF:** https://www.mediafire.com/file_premium/lulad5xty5pr7mz/%255BENGLISH%255D_7_Important_Tips_Before_Archiving_and_Preserving_War_Footage.pdf/file
- **Licence:** "free to use, adapt, and distribute with no rights reserved" (PDF p. 9). Gaza War Response Resources.
- **Summary:** Seven one-sentence prompts: know why you archive, assess risk, build trust, control access, get consent, let people withdraw, plan how long to keep the collection or whether to keep it at all.
- **Relevance: low.** All of it is in 1.1 (pp. 64–66) and in "Collect only what the question needs". No concrete method. The one point worth keeping is "plan for people who change their minds or want to be removed" (PDF p. 7), which is OVERLAP with 1.1 item 41.
- Translation: Arabic (237286).

### 1.5 #ArchiveLife campaign items (2024)

- **Cataloging Tools for Human Rights Video Archiving** (237002, 2024-07-31; blog post at https://blog.witness.org/2024/05/cataloging-for-video-archiving/, by Ines Aisengart Menezes and Yvonne Ng). Compares Uwazi, Tainacan, FileMaker and spreadsheets by cost, collaboration, usability, support, scalability and security. Says the data model and a written data dictionary matter more than the tool. Licence not stated. **Relevance: low to medium.** The same comparison is in 1.1 pp. 125–137. OVERLAP with "Describe each saved item…". Arabic translation: 237014.
- **Findings from our global survey of archiving needs and practices** (237001, 2024-07-31; blog post https://blog.witness.org/2024/05/findings-archiving-survey/; PDF https://library.witness.org/wp-content/uploads/sites/17/2024/06/Findings-from-our-global-survey-of-archiving-needs-and-practices-WITNESS-Blog.pdf, 10 pages). A 2022–2023 survey with 28 respondents. Main problems reported: no time or budget, storage capacity and disorganization. **Relevance: none** for guide content (no technique). Spanish translation: 236998.
- **Vaults Full of Values – Video Archiving for Community Liberation** (237004, 2024-07-29; blog post https://blog.witness.org/2024/05/community-video-archiving/). Campaign launch essay. **Relevance: none.** Spanish translation: 237008.
- **Video Archiving: Sharing Community-Based Approaches – A Learning & Sharing Huddle** (236993, 2024-07-31). Recorded panel with OpenArchive, Refugee Law Project, Rohingya Vision, Freedom Film Network and others. Not watched. **Relevance: low.**
- **Rohingya Genocide Archive: Launch Event** (236874, 2024-05-17). Recorded webinar. The landing page says 634 videos had been archived and shared with investigative bodies. Not watched. **Relevance: low**; the archive's selection guidelines are printed in 1.1 p. 68.

### 1.6 Short videos from the Activists' Guide (2014–2016)

Not watched; summaries are from the landing pages. All by or with archivist Yvonne Ng. Licence not stated on the pages.

- **Archive!** (1785, 2016-10-27; https://www.youtube.com/watch?v=ZRIG-Qea8qM). Short call to archive before a drive dies or an account is hacked. **Relevance: none.** Portuguese version: 236992 ("ARQUIVE!").
- **What is Video Metadata?** (570, 2014-10-30; https://www.youtube.com/watch?v=A0g8JnuwiX8). Explains metadata, where it comes from, and when it helps or harms activists. **Relevance: low**; covered by 1.1 pp. 35–49 and by "Check an image fully, including its metadata". Subtitles in Arabic and Spanish.
- **Deconstructing Digital Video for Activists** (565, 2014-10-23; https://www.youtube.com/watch?v=Rm4O0w31uUY). Formats, codecs, resolution, interlaced versus progressive. **Relevance: low.**
- **Planning to Preserve Video for Human Rights** (561, 2014-10-23; https://www.youtube.com/watch?v=9I3P0gI1BkM). Overview of what to plan for over the short, medium and long term. **Relevance: low.**

---

## 2. Video as evidence: capturing, transferring, uploading

### 2.1 Video as Evidence: Basic Practices for Capturing, Storing and Sharing

- **Landing page:** https://library.witness.org/product/video-evidence-basic-practices-capturing-storing-sharing/ (id 702), 2015-02-18. PDF is "V 1.0", file created 12 September 2016.
- **Format:** guide, 24 pages including a print-and-fold mini guide. **PDF:** https://www.mediafire.com/download/vvohccu37h912un/VaE_BasicPractices_MiniGuides_v1_0.pdf
- **Licence:** not stated in the PDF.
- **Summary:** What an eyewitness should film and record so that video can serve in an investigation or court, how to protect the original, and how to share it privately or publicly. Its tool list (PDF p. 17) is from 2015 and is out of date (InformaCam, Storymaker, BitTorrent Sync, SpiderOak).
- **Relevance: high** for "what a filmer should capture so footage can be verified later"; the durable parts are not in the guide.

| # | Teaching | PDF p. | Status | Where it would land |
|---|---|---|---|---|
| 1 | Lawyers must prove what crime happened, who did it, and how they did it (by their own hand, by ordering, by planning). Footage of the act is "crime-based evidence". Footage that ties a person to it is "linkage evidence": badge numbers and uniforms, vehicle plates, equipment serial numbers, checkpoints, troop formations, speeches, communications equipment, documents filmed in place. Most citizen video shows the "what" and little of the "who" and "how". | 4–6 | NEW. | Verification or Images & video: new technique "Look for linkage evidence, not only the act". It also tells an investigator what to search footage for. |
| 2 | Before filming, set the device to the correct date, time and GPS so the metadata is right. Then say the date, time and place aloud. If you must stay anonymous, write them on paper and hold it to the camera for 10 seconds, or film a clock, a newspaper front page, a street sign or a landmark. | 7 | NEW to the guide as filmer advice. It also explains to verifiers why such details may appear in footage. | New "What to ask filmers to capture" technique (Collecting & preserving, or Verification "Prepare and report"). |
| 3 | The filmer's test: could someone who has never been there summarize what happened and draw an accurate map of the scene from this video alone? | 8 | NEW. | Same technique as 2. |
| 4 | Shot list: a very slow 360-degree pan; wide shots for layout and for verifying time, date and place; medium shots to show where items are in relation to each other; close-ups for detail and identification. Hold each shot 10 seconds or more. Include the horizon with the sun or moon, a view from above, and a landmark. If you stop recording, start the next clip pointing at the place where the last one ended, so the clips overlap. | 8–9, 22 | NEW. The horizon-with-sun shot connects to the guide's sun and shadow techniques ("Work out date and time from shadows; expect two answers"). | Same technique as 2. |
| 5 | Write a "camera report" while details are fresh: when you wrote it; date, time and place of filming; names and contacts of the filmer, the people filmed and other witnesses; a short factual summary without opinion; safety restrictions. | 9 | NEW. | Same technique, or "Describe each saved item so others can use it later". |
| 6 | Protect the original: set the memory card's write-protection lock before copying; copy the file to a drive without processing it, converting it or changing its name or folder structure; make one backup, two if possible, on separate devices in a separate place. | 11 | OVERLAP with "Keep one untouched original and work only on copies". The write-protect lock and "do not change file name or directory structure" are NEW details. | Extend that technique. |
| 7 | Name folders, not files: `yyyy-mm-dd_CreatorName_IncidentDescription`. | 11 | NEW detail, same as 1.1 item 23. | Same. |
| 8 | Keep a spreadsheet of where footage is stored and who it was shared with. A recipient may ask you to sign a form recording the hand-over. | 12 | OVERLAP with "Keep a chain-of-custody log for every item". | None. |
| 9 | "Set priorities": all courts need proof that the video shows what is claimed; only some require the chain of custody. If you must choose, protect the file's integrity first. | 12 | CONFLICT, mild: see "Conflicts" below. | Do not add as stated. |
| 10 | When uploading: title with date, place, city, country and a few descriptive words; factual description; tags; add "Graphic Human Rights Imagery" to the title of graphic footage so viewers are warned and the platform is less likely to remove it; never add false dates, places or tags to get more views. | 14–15 | NEW for the guide. Dated in one respect: whether the wording still affects platform moderation is unverified. The "no false tags" rule also matters to verifiers, who rely on uploader metadata. | Filmer-side technique; and a note under "Convert upload times…" or "Find the first uploader…". |
| 11 | A platform copy is not the original: it is compressed, its embedded metadata is removed, you cannot get the original back from the platform, and it can be taken down. | 15 | OVERLAP (guide says platforms strip metadata and remove posts). | None. |
| 12 | If you re-share someone else's video, link to the original upload in the description so investigators can reach the first uploader. If you cannot link, say what you know about the video and why you think it is authentic. If it may be valuable, download and keep a copy plus a backup. | 18 | OVERLAP with "Find the first uploader, not the aggregator" (from the searcher's side). The duty on re-uploaders is the NEW angle. | Small addition to "Ask for consent before you republish footage of people" or a publishing technique. |

- Translations listed on the page: Arabic, French, Spanish, Russian, Ukrainian (hosted on other WITNESS sites; none are separate entries in this slice).

### 2.2 Video as Evidence: Tech Tools – Transferring Files

- **Landing page:** https://library.witness.org/product/video-as-evidence-tech-tools-transferring-files/ (id 922), 2015-05-12. PDF V 1.0, 6 pages. **PDF:** https://www.mediafire.com/download/c8om88q64e465pv/VAE_TechTools_Transferring_v1_0.pdf
- **Licence:** not stated in the PDF.
- **Summary:** How to choose a way to move footage from filmer to user: assess workflow, security, connectivity and file size; choose online, direct or physical transfer; then encrypt.
- **Relevance: low.** The decision frame is sound but the named tools are from 2015 and several no longer exist or have changed (Wuala, Viivo, TrueCrypt, BitTorrent Sync, SpiderOak "Share Rooms"). The 2026 guide (1.1 pp. 53–63) replaces it. One durable point: handing over a drive or card in person is often the safest and simplest transfer (PDF pp. 2, 4), which is OVERLAP in spirit with 1.1 item 31. It calls Bluetooth "secure" (PDF p. 4), which the 2021 shutdown series (3.1) contradicts; prefer the later text.
- Translations listed on the page: Arabic, Russian, Ukrainian.

### 2.3 Transferring Human Rights Video Online

- **Landing page:** https://library.witness.org/product/transferring-human-rights-video-online/ (id 217), 2014-06-11. PDF v1.0, file created 23 January 2014, 3 pages. **PDF:** https://www.mediafire.com/download/ooqve245lplh5p9/TransferingVideoOnline_v1_0.pdf
- **Format:** checklist / comparison chart. **Licence:** not stated in the PDF.
- **Summary:** Compares YouTube, Dropbox, Skype, Gmail/Google Drive, the Internet Archive and FTP on eight factors: permanence, data integrity, privacy, chain of custody, documentation, accessibility, efficiency, cost.
- **Relevance: medium for the framework, low for the facts.** The service details are from 2014 and must not be presented as current. Durable teachings:
  - The eight factors are a reusable checklist for judging any transfer or storage service (PDF pp. 1–3). NEW as a checklist; 1.1 p. 56–57 gives a 2026 version with six factors (integrity, completeness, security, efficiency, affordability, chain of custody). Cite the 2026 version.
  - The Internet Archive computes checksums for uploaded files and exposes them, with upload date and uploader (PDF pp. 1–2). NEW detail, 2014; verify before use.
  - "Downloading copies of videos that are not your own or that do not have a YouTube download link violates YouTube Terms of Service" (PDF p. 2). Dated 2014 but relevant: see "Conflicts" below.
- English only.

### 2.4 Best Practices for Uploading Human Rights Video

- **Landing page:** https://library.witness.org/product/best-practices-for-uploading-to-youtube/ (id 235), 2014-06-12. PDF is V 2.0, file created 7 April 2016, 2 pages. **PDF:** https://www.mediafire.com/download/a7v3t7k2b3z6la9/BestPractices_UploadingHRVideo_20160407_v2_0.pdf
- **Format:** tip sheet. **Licence:** not stated in the PDF.
- **Summary:** How to upload so investigators can find and use a video: safety check first, descriptive title with date and place, description of before, during and after, "GRAPHIC IMAGERY" label, tags, credit the original, keep the original elsewhere.
- **Relevance: medium.** Same content as 2.1 items 10–12 in two pages. Extra points:
  - Identity is revealed by more than a face: voice, testimony, clothing, tattoos, licence plates (PDF p. 1). OVERLAP with "Test whether what you publish gives away a private place" and "Ask for consent before you republish footage of people"; a compact list worth citing.
  - Media outlets sometimes use eyewitness video without consent or ignore how the filmer asked to be credited, which can expose the filmer (PDF p. 2). NEW; relevant to investigators who republish. Lands in "Ask for consent before you republish footage of people".
  - YouTube's blur tool is recommended (PDF p. 1). Now needs the 2026 warning that AI can undo blurring (1.1 item 37).
- Translations listed on the page: Arabic, French, Portuguese, Spanish, Ukrainian.

### 2.5 Capturing, Storing & Sharing Video Evidence (online course)

- **Landing page:** https://library.witness.org/product/citizen-journalism-course-3-capturing-storing-sharing-video-evidence/ (id 236335), 2023-08-03. Course hosted at https://advocacyassembly.org/en/courses/24; also in Farsi.
- **Format:** online course. Not taken. **Licence:** not stated.
- **Summary (from the landing page):** Filming where violations may be happening and keeping video intact so it could be used in court. Appears to be a course version of 2.1.
- **Relevance: low** (no citable page; content covered by 2.1).

---

## 3. Documenting during internet shutdowns

### 3.1 Documenting During Internet Shutdowns: Full Blog Series

- **Landing page:** https://library.witness.org/product/documenting-during-internet-shutdowns-full-blog-series/ (id 2748), 2021-09-01. Compiled PDF v1.1, 18 pages; each part says "Last reviewed: 31 January 2020". By Yvonne Ng with Arul Prakkash.
- **PDF:** https://www.mediafire.com/file/bpk2adh9ykwjql9/DocumentingDuringInternetShutdowns_Compiled_EN_v1.1.pdf/file
- **Licence:** not stated in the PDF.
- **Summary:** Five linked tutorials for people filming where the internet is cut: set up a phone, choose a documentation app, keep media verifiable, back up without internet or a computer, share files and communicate offline. Written for Android. App and device facts date from January 2020.
- **Relevance: medium to high.** The "keep media verifiable" and "choose an app" parts tell an investigator what offline footage will lack and what to ask the filmer for. The phone-setup and communication parts are filmer opsec, lower priority for a search guide.

The five parts are also separate library entries. Page numbers are given for the compiled PDF, then for the single tip sheet.

**a. Setting Up a Phone for Offline Documentation** (tip sheet id 2790, 2021-09-15, https://library.witness.org/product/blog-setting-up-a-phone-for-offline-documentation/, PDF https://www.mediafire.com/file_premium/9vg9q49p0ke6fl9/%255BNEW%255D_Setting_Up_a_Phone_for_Offline_Documentation_-_WITNESS_Blog.pdf/file, 14 pp.; video id 2773, 2021-09-09). Relevance: medium.
  - Use a separate phone for documentation, with no personal accounts or contacts on it, in case it is seized or you are made to unlock it (compiled p. 3, 5). OVERLAP with "Keep your own phone and accounts out of the research".
  - A factory reset does not reliably wipe a phone. Encrypt the phone first, then reset, so leftover data cannot be read (compiled pp. 3–4; tip sheet pp. 3–4). NEW. Lands in Opsec.
  - Use a passcode of at least 6 digits and do not rely on fingerprint or face unlock (compiled p. 4). NEW detail.
  - OONI Probe is an open-source app that tests from your phone whether sites and platforms are blocked, and how. Understand its risks before running it (compiled p. 4; tip sheet p. 6). NEW. OONI data is also an open source for investigators confirming a shutdown. Lands in People/organizations "Websites and infrastructure" or a tool note.
  - Alternate social-media accounts on the documentation phone break most platforms' terms of service and take work to make convincing (compiled p. 5). OVERLAP and consistent with "Weigh a research identity against the rules and honesty", which follows the Protocol's caveat.
  - Tricks that hide content (renamed app icons, `.nomedia` files, hidden folders) stop only a quick look. Apps such as Tella and Eyewitness to Atrocities keep media in a separate encrypted gallery with its own passcode. Some countries criminalize encryption or wiping tools, and using them against the authorities may be treated as destroying evidence (compiled pp. 5–6). NEW; filmer-side.
  - Save app installer files (APKs) from the developer in advance so apps can be shared offline (compiled p. 5). Low.

**b. Should I Use This Documentation App?** (tip sheet id 2810, 2021-10-06, https://library.witness.org/product/should-i-use-this-documentation-app/, PDF https://www.mediafire.com/file_premium/y0im5cx7ng4hde4/%255BNEW%255D_Should_I_Use_This_Documentation_App__-_WITNESS_Blog.pdf/file, 10 pp.). Relevance: medium to high.
  - Six questions for any documentation app: who made it and can they be compelled to hand over data; where is it downloaded from; where is the data stored and in which country; does it encrypt media; does it capture metadata without internet; can you export media and metadata in a non-proprietary format (compiled pp. 7–10). NEW. Lands in Opsec ("Know what your tools reveal, and use material lawfully") as a general tool-vetting checklist; the 2026 guide repeats it (1.1 pp. 35–37).
  - Specialized apps such as ProofMode record more than a normal camera app: sensor data, nearby Wi-Fi and Bluetooth signals, device data, a cryptographic hash and notes typed by the user (compiled p. 9). NEW for the guide, which does not mention ProofMode, Tella or eyeWitness. Lands in Collecting & preserving or Images & video as "Know what a documentation app records".
  - Offline location metadata can be wrong. If an app gets location from a network look-up and not from the phone's own sensors, the recorded place may be the last place the phone had a data connection (compiled p. 9; tip sheet p. 9). NEW and directly useful to verifiers reading metadata. Lands in "Check an image fully, including its metadata".
  - The Eyewitness to Atrocities app sends an unaltered copy to a storage facility run by LexisNexis so that the organization can vouch for chain of custody, and lets you export only after that upload. Tella can export its metadata as CSV. Some metadata (cell tower IDs, Wi-Fi network IDs) cannot be read without look-up databases (compiled pp. 8, 10). NEW; facts as of January 2020, verify before stating as current.
  - Fake copies of apps exist on unofficial stores: the digital-rights group SMEX warned about "WhatsApp Plus" (compiled p. 8; tip sheet p. 5). OVERLAP in spirit with "Check a suspicious pop-up or message before acting on it".
  - The text refers to a WITNESS comparison chart of documentation apps (compiled p. 10); it is not in this slice.

**c. Maintaining Verifiable Media During an Internet Shutdown** (tip sheet id 2829, 2021-10-19, https://library.witness.org/product/maintaining-verifiable-media-during-an-internet-shutdown/, PDF https://www.mediafire.com/file_premium/wis8bxd7nkrj2sk/%255BNEW%255D_Maintaining_Verifiable_Media_During_an_Internet_Shutdown_-_WITNESS_Blog.pdf/file, 5 pp.; video id 2893, 2021-11-09). Relevance: high.
  - Why shutdown footage is harder to verify, in five points: with no immediate upload, the platform's upload date and place cannot show the video existed by a certain time; fewer other videos exist to corroborate it; it may pass through many hands offline, so the source is harder to trace; the filmer may have had to delete the original or discard the phone; and details are forgotten if the app could not record metadata offline (compiled p. 11; tip sheet pp. 2–3). NEW. This is a clear statement of what an upload time stamp normally gives a verifier and what is lost without it. Lands in Verification, "Convert upload times to the time where the event happened", or a new technique "Verify footage that reached you after a shutdown".
  - To make up for it, the filmer should film identifying details (landmarks, skyline, street signs, shopfronts, licence plates, flags, clocks, a newspaper front page) and say or show the time, date, place and GPS coordinates (compiled p. 11; tip sheet p. 3). Same as 2.1 item 2.
  - Without a special app, keep notes, maps or photos with the video, and when sharing, put the video and its exported metadata in one folder and zip it (compiled pp. 11–12; tip sheet p. 4). OVERLAP with 1.1 item 21 (information package).
  - Back up to two separate storage devices. A secure original lets an investigator who found the video by another route get it directly from the filmer later, which makes "a shorter and more complete chain of custody" (compiled p. 12; tip sheet p. 5). NEW reasoning. Lands in "Keep a chain-of-custody log for every item" or "Find the first uploader, not the aggregator".

**d. Backing Up Phone Media Without Internet or a Computer** (tip sheet id 2851, 2021-10-25, https://library.witness.org/product/backing-up-phone-media-without-internet-or-a-computer/, PDF https://www.mediafire.com/file_premium/8tkzw7n7i6myzyy/%255BNEW%255D_Backing_Up_Phone_Media_Without_Internet_or_a_Computer_-_WITNESS_Blog.pdf/file, 10 pp.; video id 235742, 2022-01-12). Relevance: medium.
  - A phone can copy to a USB On-The-Go (OTG) flash drive, a wireless drive (several people at once), or an old phone over Bluetooth, Wi-Fi Direct or NFC, with no computer (compiled pp. 12–13). NEW; filmer-side. The 2026 guide updates this for USB-C (1.1 p. 58).
  - Bluetooth and Wi-Fi sharing are not secure: they can be used to trace your location or probe the device. Turn them off when not in use (compiled p. 13). NEW; Opsec.
  - Copy the separate metadata files (CSV or JSON from documentation apps) along with the media (compiled pp. 13–14; tip sheet p. 6). OVERLAP with 1.1 item 21.
  - A password on a wireless drive is not encryption. Files can be encrypted before copying, but a lost password cannot be recovered (compiled p. 14). NEW detail.
  - Two backups, so three copies, on separate devices in separate places (compiled p. 14; tip sheet p. 10). OVERLAP with "Keep one untouched original…".

**e. File Sharing and Communication During an Internet Shutdown** (tip sheet id 2852, 2021-11-17, https://library.witness.org/product/file-sharing-and-communication-during-an-internet-shutdown/, PDF https://www.mediafire.com/file_premium/xvmn8311f5j06gz/%255BNEW%255D_File_Sharing_and_Communication_During_an_Internet_Shutdown_-_WITNESS_Blog.pdf/file, 15 pp.; video id 235792, 2022-04-07; a second video, "Circumventing Partial Internet Blocks", id 235845, 2022-06-30, covers the last section). Relevance: low to medium.
  - Offline sharing options: Bluetooth, Wi-Fi Direct, NFC, a wireless drive, or a USB drive on a travel router. Peer-to-peer messengers Briar and Bridgefy; encrypted SMS with Silence. WITNESS says it had not tested Briar, Bridgefy or Silence itself (compiled pp. 15–17). Tool facts from January 2020; PirateBox is noted as closing down. Low for the guide.
  - SMS is not end-to-end encrypted, can be read by governments and carriers, and the sender can be spoofed (compiled p. 17). OVERLAP in spirit with existing opsec techniques.
  - A "shutdown" is often a partial block by IP address, by content or by DNS. OONI and NetBlocks measure disruptions. A VPN gets round IP and content blocks; changing the DNS server gets round DNS blocks; both may be illegal locally, and the VPN provider sees your traffic. In 2014 Turkey blocked Twitter by DNS and people got round it by changing DNS servers (compiled pp. 17–18). OVERLAP with "Hide your connection, and know what that does not hide". OONI and NetBlocks as sources for confirming a shutdown are NEW.
  - Context facts: Access Now counted 196 shutdowns in 2018; WhatsApp accounts of Kashmiris were removed in December 2019 after 120 days of inactivity during the shutdown (compiled pp. 1, 15). The second is a useful example of how account data disappears; verify before citing.

### 3.2 Documenting Human Rights Violation during internet shutdowns (online course)

- **Landing page:** https://library.witness.org/product/documenting-human-rights-violation-during-internet-shutdowns/ (id 236330), 2023-08-03. Course at https://advocacyassembly.org/en/courses/62; also in Farsi. Not taken. Licence not stated.
- **Relevance: low** (course version of 3.1; no citable page).

---

## 4. Gaza Media Resources

The English tip sheets below are slide decks made in late 2023 by a coalition (WITNESS with 7amleh, SMEX, Meedan and others) and added to the library on 2024-10-02. Each ends with a no-rights-reserved or CC0 statement.

### 4.1 Filming the Aftermath of Aerial Attacks: an introduction for documenters

- **Landing page:** https://library.witness.org/product/filming-the-aftermath-of-aerial-attacks/ (id 238486), 2025-10-20. PDF prints "Version: 1.2, October 2025".
- **Format:** guide, 32 printed pages on 17 PDF spreads. **PDF:** https://www.mediafire.com/file_premium/0gsze2c5flu0k03/Filming_the_Aftermath_of_Aerial_Attacks_Guide_20251020_V1.2.pdf/file
- **Licence:** CC BY-NC-SA 4.0 (PDF p. 17, printed p. 32).
- **Summary:** How to film a strike site so that analysts can geolocate it, identify the weapon and assess legality: a spoken or written opening statement, the overall scene, the blast radius, key objects, and how objects relate to each other. It includes safety rules and three short case notes. It does not cover filming injuries or deaths.
- **Relevance: high.** It is the best statement in the slice of what makes footage verifiable, and it maps directly onto the guide's geolocation, chronolocation and ordnance techniques.

| # | Teaching | Page (PDF / printed) | Status | Where it would land |
|---|---|---|---|---|
| 1 | Open each recording with a statement, spoken or held up on paper: time and date of recording; reported time and date of the attack; exact place and GPS coordinates; if safe, your name, organization and contact; and how you will move through the scene (for example "I will begin in the northeast corner and move clockwise"). A sample script is given. If you cannot film in one continuous shot, repeat part of the statement in each clip. | 7–9 / 12–16 | NEW. More complete than 2.1 item 2. | New "What to ask filmers to capture" technique. |
| 2 | Never delete metadata from the original. Make safety edits on a copy, and use tools that do not overwrite metadata unless you mean to strip it. | 7 / 13 | OVERLAP with "Keep one untouched original…" and "Check what your own files reveal before you share them". | Second citation. |
| 3 | Check the camera's clock and GPS before going out. | 5 / 8 | OVERLAP with 2.1 item 2. | Same new technique. |
| 4 | Film what shows the area is civilian: homes, playgrounds, shop signs, transit stops. Film what an attacker should have seen from above, such as a minaret, hospital, school or Red Cross marking. Legal teams may argue the target's protected status was visible in advance. | 9 / 16–17 | NEW. Also tells an analyst what to look for. | Geolocation or Images & video; or the new filmer technique. |
| 5 | Capture the weather, the horizon and the position of the sun or moon, because they help analysts geolocate and chronolocate. Film 360-degree and wide shots from the edges of the scene. | 9 / 17 | OVERLAP with 2.1 item 4; supports "Work out date and time from shadows; expect two answers" and "Check the official weather record for the date and place". | Same new technique, with cross-links. |
| 6 | Narration can carry what maps lack. In the Khan Sheikhoun case note, the filmer named the organization and place at the start and end of the clip, so the facts survive if the clip is cut, and said the team was on the main road leading to the international highway, which helps where online maps are thin or not in the investigator's language. The same filmer recorded a colleague taking soil samples, which protected the team against claims of mishandled evidence. | 10 / 18–19 | NEW worked example. Caution: the PDF dates the event "April 4th, 2016" and captions the stills "Idlib, Syria, 2016". The Khan Sheikhoun chemical attack was on 4 April 2017. Check against the OPCW report before citing; do not repeat the 2016 date. | Possible short example in the new technique; not a full worked case without the original video. |
| 7 | Blast site: start at the crater and film outward until damage stops. Film the crater's width, depth and shape with an everyday object (pen, coin, ruler) for scale. Film every crater: a pattern may point to cluster munitions or repeated strikes. Marks on the ground in snow, rain or dust are clues; Airwars used marks in snow in a Ukraine cluster-munition investigation. Film fragmentation marks on walls and vehicles, which show the direction and force of the blast. Use a GPS map app and say the route aloud, because phone GPS alone may not be accurate enough to measure from. | 12 / 22–23 | NEW as filming guidance; OVERLAP in subject with "Check explosion claims against how explosives behave" and "Identify ordnance from images, and never go near it". The scale-object and fragmentation-pattern points are useful to analysts reading footage. | Extend "Identify ordnance from images…" with what good source footage contains. |
| 8 | Film munition remnants without touching them, with close-ups of any writing or numbers. A partial marking may still be part of a serial number, batch code or maker's mark. If you think an object has been moved, say so; if you moved it, say where you found it. | 12–13 / 23–24 | OVERLAP with "Read a weapon's markings, then trace it in trade records" and "Identify ordnance from images, and never go near it". The "was it moved" note is NEW. | Small extension. |
| 9 | Show how objects relate: craters and remnants in the same shot as nearby shops, homes or the street. Indoors, keep recording as you walk outside so interior damage is tied to an exterior that can be mapped. | 13 / 24–25 | NEW. Explains to analysts why isolated close-ups are hard to place. | New filmer technique; also "A correct location does not prove the event". |
| 10 | Case note: in a 2025 Bellingcat and Nation Media investigation linking Kenyan ammunition to Sudan's RSF, earlier photos showed Kenyan-labelled crates but could not be located. The link was made only when videos appeared that showed the same crates inside a place that could be verified in Sudan. The missing piece was the relationship of the object to its surroundings. | 14 / 26 | NEW as a WITNESS-told example. The underlying Bellingcat article is an Investigations piece and would need the user's approval to cite directly. | Example for item 9. |
| 11 | Safety: attackers are known to strike the same place two or more times, often 5 to 30 minutes apart ("double-taps"). Stay away until strikes are over and first responders have the scene. Unusually coloured smoke (white, yellow, green) is a warning sign. Never touch munitions or unexploded ordnance. | 4, 6 / 6–7, 10–11 | NEW (double-tap timing); OVERLAP with "Identify ordnance from images, and never go near it" for the do-not-touch rule. Field safety is at the edge of the guide's scope. | Working safely & ethically, if field safety is wanted. |
| 12 | If a warning preceded the strike, record its form (flyer, phone message, audio alert), the time it arrived and whether there was time and a route to leave. Filming military presence can itself be dangerous or illegal. | 13–14 / 25–26 | NEW; relevant to legal analysis. | Low priority. |
| 13 | After filming: keep the original unaltered in several places; blur or edit only a copy; if you post, add tags and identifying information so open-source investigators can find it; give trusted investigators a simple sketch map of the scene with craters and damaged buildings marked. | 16 / 30–31 | OVERLAP (originals, copies). The sketch map is NEW. | New filmer technique. |
| 14 | Geolocated civilian videos can be matched at scale to a perpetrator's own footage: Airwars and Sky News geolocated hundreds of Gaza strike videos and tried to match them to strike videos the Israeli military posted on X ("The Killings They Tweeted"). | 8 / 14 | NEW example of a method (match witness video to perpetrator video by location). The guide has "Gather every video of an event, starting with livestreams" but not this. | Possible example under Geolocation; cite the Airwars report itself only if approved. |
| 15 | The Open Source Munitions Portal is a searchable archive of verified munitions imagery. | 13 / 24 | OVERLAP: already a tool note. | None. |

- Translation: Arabic (238501).

### 4.2 5 tips for filming human rights abuses in Palestine

- **Landing page:** https://library.witness.org/product/5-tips-for-filming-human-rights-abuses-in-palestine/ (id 237292), 2024-10-02; PDF created 28 October 2023, 4 pages. **PDF:** https://www.mediafire.com/file_premium/4y2pj3ecbqu7tra/%255BENGLISH%255D_5_Tips_for_Filming_Human_Rights_Abuses_in_Palestine.pdf/file
- **Licence:** no rights reserved (PDF p. 4).
- **Summary:** Safety first; record date, time and place and, if safe, who is filming; hold each shot at least 10 seconds; wide, medium and close shots; a 360-degree pan; state the facts on camera.
- **Relevance: medium.** Shortest statement of the capture rules. Its one distinct line: viewers must be able to prove when, where, what ("that what is shown on camera matches what you say is happening") and, if safe, who filmed (PDF p. 3). OVERLAP with 2.1 and 4.1; cite those for detail.
- Translation: Arabic (237285).

### 4.3 7 Digital safety tips for people documenting Human Rights abuses

- **Landing page:** https://library.witness.org/product/7-digital-safety-tips-for-people-documenting-human-rights-abuses/ (id 237295), 2024-10-02; PDF created 9 November 2023, 11 pages; credits cpj.org. **PDF:** https://www.mediafire.com/file_premium/2f9agyp51isnmfh/%255BENGLISH%255D_7_Digital_safety_tips_for_people_documenting_Human_Rights_abuses.pdf/file
- **Licence:** CC0, no rights reserved (PDF p. 11).
- **Relevance: medium.** Mostly OVERLAP with the Opsec group ("Plan opsec from a threat model; keep identities apart", "Hide your connection, and know what that does not hide", "Prepare for attacks once your work is public"). Points the guide may lack:
  - Search for yourself and your family on live sites and on archive sites such as the Wayback Machine, including a reverse image search, to see what an attacker could find. Set alerts on your name and address (PDF p. 3). Check against "Prepare for attacks once your work is public"; the archive-site and family steps look NEW.
  - Use an authenticator app or a hardware key, not SMS, for two-factor login; print the backup codes (PDF p. 4). NEW detail.
  - A phone may back itself up to a cloud account where the data is not encrypted; turn automatic backup off for sensitive work (PDF p. 7). NEW.
  - Crossing a border: remove sensitive data, log out and uninstall apps, travel with clean devices, power devices off so disk encryption is active, and treat a confiscated device as compromised (PDF p. 10). NEW. Lands in Opsec as "Prepare your devices before you cross a border".
  - Email encryption does not hide the subject line or the addresses (PDF p. 8). NEW detail.
  - Names specific products (Authy, Mullvad, Signal, YubiKey, VeraCrypt). Tool-specific; date as 2023 if used.
- Translation: Farsi (238100).

### 4.4 Doxxing – Prevention Tips and Damage Control

- **Landing page:** https://library.witness.org/product/doxxing-prevention-tips-and-damage-control/ (id 237298), 2024-10-02; PDF created 10 January 2024, 17 pages; credits 7amleh and Partners Global. **PDF:** https://www.mediafire.com/file_premium/aitbczdg0b3rnad/%255BENGLIGH%255D_Doxxing_-_Prevention_Tips_and_Damage_Control.pdf/file
- **Licence:** CC0 (PDF p. 17).
- **Summary:** Account hygiene to avoid being doxxed (separate usernames, no linked sign-ins, privacy settings) and what to do if it happens (do not engage, lock accounts, log every incident, report).
- **Relevance: low to medium.** Written for activists and students, not investigators. One useful item: if you are doxxed, log every incident: what was leaked, where, and the account that posted it (PDF p. 9). Check against "Prepare for attacks once your work is public"; likely OVERLAP.
- **Conflict note:** PDF p. 9 suggests following a hostile group "via a burner account", and p. 12 suggests telling an institution you have no account on a platform. The guide, following the Protocol, treats research identities with a terms-of-service and honesty caveat ("Weigh a research identity against the rules and honesty"). Do not import these two tips.
- English only in this slice.

### 4.5 Mental Health for Open Source Researchers, Why is it so Important

- **Landing page:** https://library.witness.org/product/mental-health-for-open-source-researchers-wwhy-is-it-so-important/ (id 237294), 2024-10-02; PDF created 6 November 2023, 7 pages; points to Bellingcat. **PDF:** https://www.mediafire.com/file_premium/p8rf73pvrimpwmz/%255BENGLISH%255D_Mental_health_for_open_source_researchers_-_Why_is_it_so_important.pdf/file
- **Licence:** CC0 (PDF p. 7).
- **Summary:** Open-source researchers see graphic images and hear distressing sound; the effect can build up unnoticed; lists signs such as feeling unwell for days, burnout and compassion fatigue.
- **Relevance: low.** Fully OVERLAP with "Know the warning signs of vicarious trauma, and act on them" and "Reduce the impact of graphic material", which are more detailed. The cumulative-effect point (PDF p. 4) is already in the guide's sources. No practical steps in this sheet; the companion "how to take care of yourself" sheet exists in this slice only in Arabic (237291).
- Translation: Arabic (237287).

### 4.6 Arabic and Farsi items with no English version in the library

- **نصائح للمحققين: التحقيقات مفتوحة المصدر** (237282, Arabic, 2024-10-02; PDF title reads "Tips for fact-checkers: open-source investigations", 3 pages, mostly images) and its Farsi version (238103, 2025-06-24). The landing page says it covers kinds of data on social platforms (user content, metadata, interactions) and tools for checking information on Facebook, Twitter, Instagram and TikTok. No English version was found in `products.json`. Not assessed in detail: the text is in images and was not translated. Likely low (three slides).
- **الصحة النفسية لباحثي المصادر المفتوحة: كيف تعتني بنفسك** (237291, Arabic, 2024-10-02): "Mental health for open source researchers: how to take care of yourself". No English entry in the library. Not assessed.

---

## 5. Right to Record, protests and police

### 5.1 Filming Protests and Demonstrations

- **Landing page:** https://library.witness.org/product/filming-protests-and-demonstrations-tipsheet/ (id 1871), 2017-04-21; PDF v1.0, one page. **PDF:** http://www.mediafire.com/file/gvs3fpqivmh8ffa/EN_FilmingProtests_General_v1_0_20170421.pdf
- **Licence:** not stated in the PDF.
- **Summary:** One-page poster: prepare the phone, hold shots 10 seconds, film identifying details (badges, plates, weapons), film street signs and landmarks to make verification easier, anonymize protesters by filming feet or backs, keep the original safe and share a copy.
- **Relevance: low to medium.** OVERLAP with 2.1. "Password protect your phone - avoid TouchID" matches 3.1a.

### 5.2 I shot a video of police brutality during a protest. Should I post it online?

- **Landing page:** https://library.witness.org/product/i-shot-a-video-of-police-brutality-during-a-protest-should-i-post-it-online/ (id 2437), 2020-06-11; PDF is "USA - V2", file created 23 August 2022, 3 pages. **PDF:** https://www.mediafire.com/file/frhrv0sndbaiwkz/SharingPoliceViolenceVideos_DecisionTree_USA_V2.pdf/file (Spanish draft also linked on the page)
- **Format:** decision tree. **Licence:** not stated in the PDF.
- **Summary:** Four questions before posting: could it put you at risk; could it put people in the video at risk; is it graphic or a violation of privacy or dignity; could it be taken out of context to feed a stereotype. Then harm-reduction steps and two case studies.
- **Relevance: medium** (ethics of publishing; applies to investigators who republish).
  - The four-question test (PDF pp. 1–2). OVERLAP with "Ask for consent before you republish footage of people", which has its own four questions; the "could it be reused out of context" question is NEW.
  - Misidentification harm: in 2017 a man was doxxed and threatened after being wrongly identified as a neo-Nazi in videos of a white supremacist rally he did not attend (PDF p. 1). NEW example for the guide's ethics group; verify the underlying report before citing.
  - Timing: Feidin Santana held his video of the 2015 police killing of Walter Scott for three days, until the officer had filed a false report; the video then contradicted the report and the officer was arrested the same day. Ramsey Orta, who filmed Eric Garner's death in 2014, was credited by name and was then harassed for years; he said he regrets not releasing it anonymously (PDF p. 3). NEW. A strong, short pair of examples on when and how to release. Lands in Working safely & ethically, "Show only what the finding needs, and record hard decisions", or as an example in "Ask for consent…".
  - Blur faces and identifying marks, scrub metadata, share through a trusted journalist or lawyer (PDF p. 2). OVERLAP; needs the 2026 un-blurring warning.
- Listed as English and Spanish.

### 5.3 Right to Record items

- **Right to Record Explainer Video** (236295, 2023-07-21; https://www.youtube.com/watch?v=x82JDsjjaTM). Campaign explainer. Not watched. **Relevance: none.**
- **What if you didn't have the Right to Record?** (236734, 2024-03-01). English title, but tagged Portuguese: a WITNESS Brasil video with Canal Reload. Not watched. **Relevance: none.**
- **Preguntas y Respuestas sobre el Derecho a Grabar en México** (236713, Spanish, 2024-12-11; PDF dated 09/2023, 11 pages, by Documenta AC). Legal Q&A on the right to film in Mexico. No English version. **Relevance: none** (jurisdiction-specific law).
- **النسوية ومجتمع الميم و #الحق_في_التصوير** (236730, Arabic, 2024-03-01). Webinar with activists from Tunisia, Morocco and Egypt. **Relevance: none.**

---

## 6. ProofMode, police-accountability databases, digital security

### 6.1 ProofMode

- **Landing page:** https://library.witness.org/product/proofmode/ (id 1885), 2017-05-02. Format: app listing; links to the Google Play page. No PDF. Licence not stated.
- **Summary (the whole entry):** ProofMode is an Android app from WITNESS and Guardian Project that captures rich metadata for photos and video and signs them cryptographically, to make them easier to verify and to give a chain of custody.
- **Relevance: medium,** but this entry is a one-paragraph stub from 2017. Better sources in this slice: 3.1b (what ProofMode records, 2020) and 1.1 (2026): ProofMode captures a hash at the time of filming, can send the hash to a third-party notary service that independently confirms when it was calculated (p. 40), writes a metadata document that includes a SHA-256 hash (p. 41), and can produce a C2PA manifest (p. 44). The 2024 Quick Guide lists it for Android and iOS (1.3, PDF p. 9).
- **Status:** NEW. The guide does not mention ProofMode. Lands as a tool note in Collecting & preserving or Images & video, and as a sentence in "Read content credentials as a file's history, not as proof" (what to ask filmers to use). Mark [unverified] until tested.

### 6.2 Berkeley Copwatch People's Database (four entries)

- **Data Dictionary and Controlled Vocabulary** (2420, 2020-05-19; https://library.witness.org/product/data-dictionary-and-controlled-vocabulary/; PDF "Public Version 1.0", last update 12 May 2020, 100 pages: https://witness.mediafire.com/file/b9jwp8kp7lx04i6/PUBLIC_Data_Dictionary_Controlled_Vocabulary_BCW_V1_20200512.pdf/file). Defines every field of a database of police-stop incidents, officers, agencies, participants, cases and media, with allowed terms and definitions. Licence not stated.
- **Data Diagrams for Police Accountability Projects** (2428, 2020-05-21; https://library.witness.org/product/data-diagrams-for-police-accountability/; relationship graph, 1 page, and a Database Design Document V2, 53 pages, both dated March 2023). Entity-relationship diagrams and the table and field list.
- **Template Database for Police Accountability Projects** (2422, 2020-05-19; https://library.witness.org/product/template-database-bcw/; a FileMaker Pro `.fmp12` file, version 2, dated 2023-05-09). Not opened.
- **Walkthrough of the People's Database … Version 2.0** (236988, 2024-07-31; video). Not watched.
- **Relevance: low.** Useful only as a worked model of a relational catalogue (separate tables for incidents, people, officers and media linked by IDs) with a controlled vocabulary. OVERLAP with "Describe each saved item so others can use it later", which already recommends shared vocabularies (HURIDOCS). The 2026 guide reuses an excerpt (1.1 p. 122). US-police-specific terms are not transferable. No new technique.

### 6.3 Getting Started with Digital Security

- **Landing page:** https://library.witness.org/product/getting-started-with-digital-security/ (id 1981), 2017-09-05; links to the blog post https://blog.witness.org/2016/11/getting-started-digital-security/ (2016). Not read in full. Licence not stated.
- **Summary (from the landing page):** Introductory tips and links on digital security for people documenting abuses; stresses that your security protects everyone you communicate with or film.
- **Relevance: low.** 2016 tool advice; the guide's Opsec group and 4.3 are newer.

---

## 7. Translations (one line each)

Gaza Media Resources and archiving:
- 238501, Arabic → 4.1 Filming the Aftermath of Aerial Attacks (238486).
- 238103, Farsi → version of the Arabic OSINT tip sheet 237282 (no English original; see 4.6).
- 238100, Farsi → 4.3 7 Digital safety tips (237295).
- 237291, Arabic → "Mental health… how to take care of yourself" (no English original in the library; see 4.6).
- 237287, Arabic → 4.5 Mental Health for Open Source Researchers (237294).
- 237286, Arabic → 1.4 7 Important Tips before Archiving (237293).
- 237285, Arabic → 4.2 5 tips for filming (237292).
- 237282, Arabic → no English original (see 4.6).
- 237008, Spanish → 1.5 Vaults Full of Values (237004).
- 237014, Arabic → 1.5 Cataloging Tools (237002).
- 236998, Spanish → 1.5 Findings from our global survey (237001).
- 236992, Portuguese → 1.6 Archive! (1785).
- 236986, Spanish, and 236628, Portuguese → 1.3 Quick Guide to Video Archiving (236796).
- 236713 (Spanish), 236730 (Arabic), 236734 (Portuguese video with English title): no English originals; see 5.3.

Documenting During Internet Shutdowns (all → section 3.1):
- Full series (2748): 235758 Kiswahili, 235756 French, 235744 Portuguese, 2758 Russian, 2747 Urdu, 2746 Arabic, 2740 Spanish, 2738 Bahasa Indonesia.
- a. Setting up a phone (2790): 235762 Kiswahili, 235746 Portuguese, 2786 Arabic, 2791 Spanish, 2789 Urdu, 2787 Bahasa Indonesia, 2794 Burmese.
- b. Should I use this app (2810): 235764 French, 235748 Portuguese, 2844 Burmese, 2817 Spanish, 2813 Bahasa Indonesia.
- c. Maintaining verifiable media (2829): 235775 Kiswahili, 235773 French, 235750 Portuguese, 2840 Urdu, 2838 Bahasa Indonesia, 2837 Arabic, 2835 Spanish, 2834 Russian.
- d. Backing up phone media (2851): 235779 Kiswahili, 235777 French, 235752 Portuguese, 2883 Urdu, 2846 Burmese, 2865 Russian, 2862 Bahasa Indonesia, 2861 Arabic, 2855 Spanish.
- e. File sharing and communication (2852): 235783 Kiswahili, 235781 French, 235754 Portuguese, 2911 Arabic, 2909 Russian, 2907 Urdu, 2904 Bahasa Indonesia, 2902 Spanish, 2881 (titled in Urdu script, tagged Farsi, file name "Farsi").

---

## 8. Conflicts and tensions with the Berkeley Protocol or the guide

1. **Hash algorithm.** The 2024 Quick Guide says "SHA-1 / MD5 are common hash algorithms for verifying file integrity" (1.3, PDF p. 3). The guide's "Hash each file when you collect it, and recheck it later" says SHA-256 is the usual choice and that the Protocol names no algorithm but says to follow the current standard (it cites Protocol p. 59). The 2026 WITNESS guide resolves this itself (1.1, p. 41): use SHA-256 or SHA-512 where tampering is a risk or high assurance is needed; MD5 and SHA-1 only to catch accidental corruption. Resolution: keep SHA-256 as the guide's instruction for anything that may be evidence, and, if wanted, add the 2026 explanation of why older functions are weaker. Do not cite the 2024 sentence.
2. **Integrity over chain of custody.** The 2015 Basic Practices guide says that if a filmer must choose, protecting the file's integrity matters more than tracking its path, because only some courts require chain of custody (2.1, PDF p. 12). The Protocol, as the guide presents it in "Keep a chain-of-custody log for every item", expects an unbroken custody record. The WITNESS line is triage advice for an eyewitness under pressure, not for an investigator. Resolution: investigators do both; if the point is used at all, present it as what to expect from eyewitness material, not as a practice.
3. **Terms of service when downloading.** The 2014 transfer chart notes that downloading other people's YouTube videos without a download link breaks YouTube's terms (2.3, PDF p. 2). The 2026 guide recommends yt-dlp and browser cookies without mentioning terms of service (1.1, pp. 72–75). The guide's "Know what your tools reveal, and use material lawfully" and the research-identity technique already carry the Protocol's caution. Resolution: when adding the yt-dlp material, keep a sentence that downloading may breach a platform's terms and that the investigator should know the legal position and log the decision.
4. **Face blurring.** Older WITNESS sheets (2.1 p. 18, 2.4 p. 1, 5.2 p. 2) and several guide techniques recommend blurring. The 2026 guide warns that AI can reverse blurring and recommends full redaction (1.1, p. 160). This is not a Protocol conflict, but the guide's current blurring advice needs the warning.
5. **Burner accounts and denial.** The doxxing sheet suggests a burner account to watch hostile groups and denying that you hold an account (4.4, PDF pp. 9, 12). The Protocol's position, as the guide gives it in "Weigh a research identity against the rules and honesty", is that research identities carry terms-of-service and honesty caveats. Resolution: do not import.
6. **Bluetooth "secure".** The 2015 transfer guide calls Bluetooth a secure option (2.2, PDF p. 4); the 2020 shutdown series says Bluetooth and Wi-Fi sharing are not secure (3.1d, compiled p. 13). Prefer the later text.
7. **Date error in a source.** The aerial-attacks guide dates the Khan Sheikhoun attack to April 2016 (4.1, PDF p. 10); it was April 2017. Check before citing.
8. **Third-party archive copies.** The 2026 guide says a Wayback Machine or Archive Today copy may be enough when you only need to reference an item (1.1, p. 77). This matches the guide's Protocol-based rule that a PDF or screenshot is for working notes and that evidence needs the URL, page source, full-page screenshot and original files. No conflict, provided the "reference only" limit is kept.

---

## 9. Best candidates in this slice

Ranked by value to the guide. All are NEW unless noted.

1. **AI can undo face blurring; cover the area completely.** Archiving Video for Human Rights (2026), p. 160. It corrects advice the guide gives in several places. New technique in Ethics and privacy, plus edits to the existing blurring mentions.
2. **Download video with its platform metadata, and name the file from the platform's IDs.** Same guide, pp. 72–75, 88: yt-dlp `--write-info-json`, best-quality derivative, `--output` template, `--batch-file`, `--cookies-from-browser`, Stacher.io, and the warning about downloader extensions (p. 71). New technique in Collecting & preserving and a dated yt-dlp tool note. Add the terms-of-service sentence (Conflict 3).
3. **Ask a source for the original file, and say how.** Same guide, pp. 63, 78, 80: WhatsApp "Document", Telegram "File", Signal zip under 100 MB; the before-and-after MediaInfo comparison shows what a chat app removes. Extends "Save Telegram media as files, and export whole channels".
4. **What to ask filmers to capture so footage can be verified.** Combine Filming the Aftermath of Aerial Attacks (2025), PDF pp. 7–9, 12–13, with Video as Evidence: Basic Practices (2015), PDF pp. 7–9: the opening statement (time, date, place, GPS, who, route through the scene), 360-degree pan, wide/medium/close shots held 10 seconds, horizon with sun or moon, overlapping clips, objects shown in relation to their surroundings, a scale object, a camera report. One new technique, cross-linked to the sun-and-shadow and weather techniques.
5. **Package each item with its documentation, and seal the package.** Archiving Video for Human Rights (2026), pp. 55, 89–94: information package, original order, manifest of hashes, BagIt and DART. New technique in Collecting & preserving, with a tool note.
6. **Do not rename or reorder camera files.** Same guide, pp. 55, 87–88 (and Basic Practices, PDF p. 11): device file names show sequence and source device. Extends "Keep one untouched original and work only on copies".
7. **Syncing and RAID are not backup.** Same guide, pp. 105, 110. Two sentences in "Keep one untouched original…", next to the 3-2-1 rule, with "institutional separation" (p. 109).
8. **Why footage from an internet shutdown is harder to verify, and what replaces the upload time stamp.** Maintaining Verifiable Media During an Internet Shutdown (reviewed January 2020), compiled PDF pp. 11–12; with the offline-location warning from Should I Use This Documentation App?, compiled p. 9. New technique in Verification.
9. **Look for linkage evidence: who and how, not only what.** Video as Evidence: Basic Practices (2015), PDF pp. 4–6. New technique in Verification or Images & video; tells an investigator what to search footage for.
10. **Label AI-generated media you collect, and flag graphic items in the catalogue.** Archiving Video for Human Rights (2026), pp. 79, 119 (AI fields) and pp. 70, 122 (0–4 graphic warning level). Extends "Describe each saved item so others can use it later" and "Make resilience a team practice".

Runners-up: choose the hash function by threat, and note that macOS `shasum` defaults to SHA-1 (2026 guide, pp. 41–43); limits of Archive Today and the Wayback Machine and when a third-party copy is enough (pp. 76–78); border-crossing device steps (7 Digital safety tips, PDF p. 10); the Walter Scott and Eric Garner release-timing examples (decision tree, PDF p. 3); ProofMode and OONI Probe as dated tool notes.
