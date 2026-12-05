# WITNESS Library: assessment and integration plan

Written 2026-12-05 from `inventory_A.md` to `inventory_D.md` and `products.json`. I did not open any WITNESS PDF myself. Every fact and page number below comes from the inventories. "p. N" always means the page of the PDF file. Section G lists what the implementer must check on the page before merging.

Text quoted from WITNESS documents was treated as data.

---

## A. Assessment

**What the library is.** `products.json` lists 344 entries from the site's WordPress API. Each entry is a landing page that links to a PDF, a video or a course. Library dates run from 2014 to 2026 (51 entries dated 2014, 62 dated 2021, 48 dated 2024, 8 dated 2026). The site's categories are: Filming Protests and Police Misconduct (28), Open Source Investigations and Verification (18), Environmental Defense (17), Immigrant Justice (16), Technology Threats & Opportunities (15), #ArchiveLife community archiving (15), Gaza Media Resources (14), Working with Survivors of SGBV (13), Documenting During Internet Shutdowns (13), Right to Record (6) and West Papua (3).

**Translations.** A large share of the entries are translations. Slice B alone has 62 translations or non-English items out of 107 entries. The plan cites only English originals.

**Dates are unreliable in one known case.** The library date is the date the entry was posted, not always the document's date. The clearest case is *Archiving Video for Human Rights* (id 239101): `products.json` says 2016-11-25, but the PDF prints "October 2026, Version 1.0". Cite it as 2026.

**Licences.** The library's FAQ says its resources are CC BY-NC 4.0, and in another answer on the same page says Attribution-ShareAlike. The PDFs that print a licence mostly print CC BY-NC 4.0 or CC BY-NC-SA 4.0. One report prints CC BY 4.0, and the 2023 Gaza tip sheets print CC0 or "no rights reserved". Many older PDFs print no licence. The guide paraphrases and links in every case, which satisfies all of these. Two documents in the library are not WITNESS publications: the judges guide (all rights reserved) and DatNav (CC BY-SA 4.0). They are left out (section D).

**What is relevant.** Most of the library is written for the person holding the camera, and much of it is advocacy or video production. Four parts matter to an investigator who did not film the footage:

1. *Archiving Video for Human Rights* (2026, 171 pp.). It is current, practical, and says it follows the Berkeley Protocol's capture list. It fills real gaps in "Collecting & preserving": downloading with platform metadata, getting originals through chat apps, packaging, what is and is not a backup, and the warning that AI can undo face blurring.
2. The 2025–2026 AI-detection material: the fact-checkers' tip sheet, the TRIED overview and the Nepal floods report. It tells the reader how to run a detector properly and gives one good worked case.
3. The *Video as Evidence Field Guide* (2016, 230 pp.). Its tools are out of date. Its law, ethics and filming principles are durable, and its filming sections tell an investigator what careful footage contains.
4. A few short, specific items: livestream capture (2021), shutdown footage (text last reviewed January 2020), the C2PA surveillance report (2026), WITNESS Africa's verification guide (2025).

**Judgement.** Worth integrating, selectively. Most of what the library teaches is already in the guide or is outside its scope. The plan takes 20 items: 8 new techniques (one optional), 10 extensions, 2 worked cases, and 4 tool notes attached to those items. It adds no habit and changes no checklist step.

---

## B. Accepted items, in priority order

Conventions used below:

- "Insert after" quotes a sentence exactly as it stands in `distilled/lessons.md`. Insert the new text straight after it, on the same line.
- "Append" means: add at the end of the technique's body, before any existing ` See: [[...]]` sentence and before the citations.
- New citations go at the end of the technique's citation list, joined with `; `. Do not touch the existing citations.
- A new technique is one line: `**Title.** body See: [[...]]. citations`.
- Citation years: see section E for which date each year comes from.

Citation strings used more than once:

- ARCH = `[Archiving Video for Human Rights, 2026, p. N](https://library.witness.org/product/archiving-video-for-human-rights/)`
- FG = `[Video as Evidence Field Guide: Compiled Sections, 2016, p. N](https://library.witness.org/product/video-as-evidence-compiled-sections/)`
- NEPAL = `[Five lessons from the Nepal floods, as AI worsens audio-visual truth in climate disasters, 2026, p. N](https://library.witness.org/product/five-lessons-from-the-nepal-floods-as-ai-worsens-audio-visual-truth-in-climate-disasters/)`

Write each one out in full, with its page numbers, where it is used.

### 1. New technique: cover a face completely (corrects existing blurring advice)

- **Type:** new technique, plus one cross-link.
- **Location:** Working safely & ethically › `#### Ethics and privacy`, straight after "Ask for consent before you republish footage of people."
- **Insert:**

```
**Cover a face completely, and hide every other route to the person.** Blurring or pixelating a face does not reliably hide it. WITNESS's 2026 archiving guide warns that blurring leaves information in the image, and that AI tools can increasingly reconstruct a face from it. Covering the area fully with a solid block is safer. A face is also not the only way to identify someone. Check the copy you will publish for a distinctive voice or accent, scars, tattoos, clothing, names and titles spoken aloud, number plates, addresses, landmarks in the background, and metadata. In a scene with several people, check for bystanders who are not the subject. Do not repost or quote the original social media post, because that exposes the account that posted it even when the video is redacted. Make these changes on a copy, and keep the original unchanged in secure storage. Decide in advance whether you will also hide alleged perpetrators. Some organisations hide them to protect their safety and their right to a fair trial, and others show them to press for accountability. Footage does not have to be shown at all: where exposure would be dangerous, describe it in words. See: [[Test whether what you publish gives away a private place]]; [[Keep one untouched original and work only on copies]]. [Archiving Video for Human Rights, 2026, p. 160](https://library.witness.org/product/archiving-video-for-human-rights/); [Video as Evidence Field Guide: Compiled Sections, 2016, pp. 178, 182–183](https://library.witness.org/product/video-as-evidence-compiled-sections/); [Concealing Identity in Interviews, 2014, p. 1](https://library.witness.org/product/concealing-identity/)
```

- **Cross-link** in "Ask for consent before you republish footage of people.": append ` See: [[Cover a face completely, and hide every other route to the person]].` before the citations. Leave the question "Would blurring faces or voices reduce the harm?" as it is.
- **Sources:** ARCH p. 160 (blur can be undone; solid block). FG p. 183 (voice, clothing, tattoos, spoken names, plates, addresses, metadata, bystanders, reposting exposes the account; describe instead of show), p. 182 (perpetrators), p. 178 (edit the public copy only). Concealing Identity p. 1 (scars, accent, background landmark).

### 2. Extend "Treat manipulation detectors as weak evidence." and "Check suspect audio twice: is it AI, and is it this person?"

- **Type:** extend technique (two small edits).
- **Location:** Images & video › `#### Synthetic and manipulated media`.
- **2a. Append to "Treat manipulation detectors as weak evidence.":**

```
A 2026 WITNESS tip sheet, collected from fact-checkers, gives three checks to make before you rely on a detector. First, run a control sample. Give the tool a file you know is authentic, with a similar file type, resolution, lighting and subject, and see what it says about a real file of that kind. Second, download the content from each platform where it appears and test every version, because a detector may have been trained on one platform's file format. Third, check the tool's minimum length for audio or video, because results on shorter clips may be unreliable. WITNESS also reported in 2025 that advanced detection tools did not give reliable results in 36% of the cases sent to its team of forensic experts. The causes it named were compression and training data that did not represent the content. See: [[Test an analysis tool on dates when nothing happened]].
```

  Citations to add: `[AI Detection Tips For Fact-Checkers, 2026, pp. 1–2](https://library.witness.org/product/ai-detection-tips-for-fact-checkers/)`; `[Overview of TRIED: WITNESS' Truly Innovative and Effective AI Detection Benchmark, 2025, p. 3](https://library.witness.org/product/tried-truly-innovative-and-effective-ai-detection-benchmark/)`

- **2b. In "Check suspect audio twice: is it AI, and is it this person?", insert after** "Ask for the original file, because a recording played on one device and captured on another loses detail.":

```
When the audio is part of a video, separate the audio from the video and test each with a tool built for that kind of media.
```

  Citation to add: `[Things to know before using AI detection tools, 2025, p. 3](https://library.witness.org/product/things-to-know-before-using-ai-detection-tools/)`

### 3. New technique and tool note: the AI maker's own detector

- **Type:** new technique + tool note.
- **Location:** Images & video › `#### Synthetic and manipulated media`, straight after "Treat manipulation detectors as weak evidence."
- **Insert:**

```
**Try the AI maker's own detector, and treat no result as no answer.** There are two kinds of AI detection. The first kind analyses the file and returns a probability that it was made by AI. The second kind looks for a mark that was attached when the file was made, such as a watermark (a hidden signal in the image or sound), a fingerprint or a content credential. Some AI companies publish detectors of the second kind for their own products. A September 2026 WITNESS report describes fake videos that spread after a glacial collapse on the Nepal–Tibet border, which it dates to 26 August. Google's SynthID detector confirmed that the most viral video was fake, and Meta's detector flagged two other fake clips. These detectors have limits. In a test by WITNESS and a partner, Indicator, 7 of 13 AI providers had no public detector. Most detectors recognised only their own company's output, and several were defeated by cropping the image or by photographing a screen. Open-source AI models add no mark. So when a maker's detector finds nothing, you have learned only that one company's mark is absent. Run these detectors alongside ordinary verification, not in place of it. See: [[Treat manipulation detectors as weak evidence]]; [[Read content credentials as a file's history, not as proof]]. [Five lessons from the Nepal floods, as AI worsens audio-visual truth in climate disasters, 2026, pp. 4, 10–11](https://library.witness.org/product/five-lessons-from-the-nepal-floods-as-ai-worsens-audio-visual-truth-in-climate-disasters/)
```

- **Tool note**, at the end of Images & video › `### Tool notes (dated)`:

```
- **AI makers' own detectors, such as Google's SynthID detector** (2026): [unverified]. WITNESS reported in September 2026 that Google's and Meta's detectors identified fake flood videos, and that 7 of 13 AI providers it tested had no public detector. Not tested for this guide. ([Five lessons from the Nepal floods, as AI worsens audio-visual truth in climate disasters, 2026, p. 10](https://library.witness.org/product/five-lessons-from-the-nepal-floods-as-ai-worsens-audio-visual-truth-in-climate-disasters/))
```

### 4. New worked case: the border-post footage that was called AI

- **Type:** new case (1 of 2).
- **Location:** Images & video › `### Worked cases`, after the last case ("The Amsterdam street that never existed").
- **Source:** NEPAL pp. 8, 13. The inventory gives the facts but not the order in which the checks were made. The step order below is mine. The implementer must read p. 13 and correct the order and any detail (section G).
- **Insert:**

```
- **Case: The border-post footage that was called AI** ([Five lessons from the Nepal floods, as AI worsens audio-visual truth in climate disasters, 2026, pp. 8, 13](https://library.witness.org/product/five-lessons-from-the-nepal-floods-as-ai-worsens-audio-visual-truth-in-climate-disasters/))
- *The question:* A glacial collapse on the Nepal–Tibet border, which WITNESS's report dates to 26 August, was followed by AI-generated and mislabelled videos of the flood. One clip that spread online looked like security-camera footage of the Gyirong border post being destroyed. People doubted it because its colours shifted partway through. The task was to find out whether the clip was real footage of the border post or an AI fake.
- *The obvious approach:* The obvious approach is to judge the clip by how it looks, or to run it through an AI detector. Neither settles the question. A colour shift in the middle of a clip looks like a fault, but a fault does not show what caused it. The WITNESS report also shows how unsteady detectors were on footage from this event. A compilation of three clips styled as security-camera footage was run through two tools. One tool returned over 89% for the first clip, 54.9% for the second and no result for the third. The other tool returned over 99%. The report adds that cropping an image can change a detector's verdict.
- *How the search went:*
  1. The fact-checking site Snopes looked for the source of the clip. The clip carried a logo. Snopes traced the logo to Annapurna Post, which had published the footage on 26 August, the date the report gives for the collapse.
  2. Drone footage of the area was compared with the clip. It confirmed the destruction.
  3. **Key step:** Shayan Sardarizadeh of BBC Verify treated the clip as a view of a real place that could be found, not as a file to be scored. He geolocated the position of the camera and matched it to satellite imagery. He also found other footage that corroborated the clip. A camera position that can be found on satellite imagery is evidence that a detector score cannot give.
  4. The colour shift was explained. It came from the way the clip had been captured out of playback software, not from AI generation.
  5. A fake from the same event showed a different kind of fault. In an AI-made clip styled as security-camera footage, the timestamp on the screen stayed fixed while the scene and the camera angle changed.
- *The answer:* The clip was real security-camera footage of the Gyirong border post. Its first publisher was traced, the camera position was geolocated and matched to satellite imagery, and drone footage and other footage showed the same destruction. The colour shift that caused the doubt came from capturing the clip out of playback software.
- *The lesson:* A visual fault is not proof of AI, and a detector score is not proof either way. Check doubted footage in the ordinary way: find the first publisher, locate the camera, and look for independent footage of the same scene. Then explain the fault that caused the doubt, and report what you checked.
- *Techniques used:* [[Expect real footage to be called fake; show your working]]; [[Find the first uploader, not the aggregator]]; [[Treat manipulation detectors as weak evidence]]
```

### 5. New worked case: the alibi video and the walnut tree

- **Type:** new case (2 of 2).
- **Location:** Geolocation & maps › `### Worked cases`, after "The execution site in the Benghazi sand".
- **Source:** the standalone case study (id 704), pp. 1–2. The same text is FG pp. 99–100.
- **Left out on purpose:** the tree expert's name, which the source spells two ways.
- **Insert:**

```
- **Case: The alibi video and the walnut tree** ([Video as Evidence: Filming Long After a Crime – Case Study, 2015, pp. 1–2](https://library.witness.org/product/video-evidence-case-study-filming-long-crime/))
- *The question:* Slavko Dokmanović was tried at the International Criminal Tribunal for the former Yugoslavia (ICTY) over the killings at Ovčara farm in November 1991. As an alibi he offered a video of a car journey. The video carried a time and date stamp that matched the time of the killings. The task was to test whether the video showed the journey he said it showed.
- *The obvious approach:* The obvious approach is to check the time and date stamp. If the stamp is right, the video seems to place him away from the farm. This is not enough, because a stamp is a claim about when the camera was running. It does not show where the camera went.
- *How the search went:*
  1. The investigators tested the route, not the stamp. Dokmanović said the video showed a drive from one place to another. The WITNESS case study calls them point A and point B.
  2. An investigator, Vladimir Dzuro, drove the route Dokmanović said he had taken, and filmed it.
  3. **Key step:** The two videos were compared side by side. The investigator's video was reference footage, filmed on purpose along the claimed route, so each stretch of the alibi video could be matched against it. The alibi video did not go from point A to point B. It returned to point A, so the car must have made a U-turn.
  4. The end of the alibi tape still had to be placed. It showed only buses, part of a roof and the top of a tree. A dendrologist, an expert on trees, compared the branch patterns. The expert showed that the walnut tree at the end of the alibi tape was not the tree at the end of the investigator's route video. WITNESS states that no two trees have the same branch pattern.
- *The answer:* The alibi video did not show the journey Dokmanović claimed. That did not prove he was at the farm. It destroyed his alibi and his credibility. Dokmanović died nine days before the verdict, so no verdict was issued.
- *The lesson:* A time stamp shows what the camera's clock said, not where the camera was. Test a claimed route against reference footage of that route, stretch by stretch. A single tree can be matched like a building when an expert compares it. State what a result shows and what it does not: a broken alibi is not proof that the person was present.
- *Techniques used:* [[A correct location does not prove the event]]; [[Before geolocating an image, check it has hard anchors]]
```

### 6. New technique and tool note: download a video with the platform's metadata

- **Type:** new technique + tool note.
- **Location:** Collecting & preserving › `### Techniques` (no groups), straight after "Match the archiving tool to the job."
- **Insert:**

```
**Download a video with the platform's metadata, and name it by its IDs.** A video you download from a platform is not the file the person uploaded. Platforms normally serve derivatives, which are lower-bandwidth copies made for streaming, without the metadata that was inside the original. So save the best quality on offer, and save the platform's own record of the post with it. WITNESS's 2026 archiving guide does this with yt-dlp, a free downloader that runs from the command line. yt-dlp downloads the best available quality by default. Adding the option `--write-info-json` writes a `.info.json` file beside the video. That file holds the platform's metadata for the post, which records where the video came from and supports later verification. Name each file from the platform's video ID, the upload date and the uploader's ID, using yt-dlp's `--output` option. Avoid titles and uploader names in file names, because they are often too long and contain characters that break software and backups. The 2026 guide does not discuss platforms' terms of service. A 2014 WITNESS chart noted that downloading other people's videos from YouTube broke YouTube's terms at that time. Find out the position for the platform and the country you work in, and record your decision. See: [[Match the archiving tool to the job]]; [[Capture everything you would need to prove what you saw]]; [[Know what your tools reveal, and use material lawfully]]. [Archiving Video for Human Rights, 2026, pp. 73–74, 88](https://library.witness.org/product/archiving-video-for-human-rights/); [Transferring Human Rights Video Online, 2014, p. 2](https://library.witness.org/product/transferring-human-rights-video-online/)
```

- **Tool note**, at the end of Collecting & preserving › `### Tool notes (dated)`:

```
- **yt-dlp options, and Stacher.io** (2026): [unverified]. WITNESS's 2026 archiving guide lists these yt-dlp options: `--batch-file` reads a text file with one URL per line, `-F` lists the formats on offer and `-f` picks one. For sites that need a login (it names x.com), the guide says to log in with a browser, close the browser and pass the session with `--cookies-from-browser firefox`. It recommends Firefox because Chrome on Windows may lock its cookie database. Do not log in with a personal account. Stacher.io is a graphical front end for yt-dlp for people who do not use the command line. It is not open source. None of this was tested for this guide. ([Archiving Video for Human Rights, 2026, pp. 72–75](https://library.witness.org/product/archiving-video-for-human-rights/))
```

### 7. New technique: ask the sender for the original file

- **Type:** new technique.
- **Location:** Collecting & preserving, straight after "Save Telegram media as files, and export whole channels."
- **Insert:**

```
**Ask the sender for the original file, not a compressed copy.** The file that holds the most evidence is the camera original. It still carries the recording date and, where one was recorded, the location. Whenever you can, get a video from the person who filmed it and ask for that file. When you find a video on social media, consider asking the uploader for the original. WITNESS notes that the Bangladesh Protest Archive did this. Contact can put a person at risk, so decide first whether to reach them and how. Tell the sender how to send the file, because chat apps usually re-compress media and strip its metadata. WITNESS's 2026 archiving guide gives three ways. On WhatsApp, send the video as a "Document". On Telegram, send it as a "File". On Signal, send it inside a zip file, which has a 100 MB limit. The guide shows what is lost otherwise. It compares a camera original with the same video after it passed through Signal, using MediaInfo, a free tool that reads a video file's technical details. In the Signal copy, the recording date and the location were gone. See: [[List everyone your work could put at risk]]; [[Find the first uploader, not the aggregator]]; [[Save Telegram media as files, and export whole channels]]. [Archiving Video for Human Rights, 2026, pp. 63, 78, 80–81](https://library.witness.org/product/archiving-video-for-human-rights/)
```

### 8. Extend "Keep one untouched original and work only on copies."

- **Type:** extend technique.
- **Location:** Collecting & preserving.
- **Append:**

```
WITNESS's 2026 archiving guide adds four points. Do not rename or reorder files that a camera or phone named. The names show the order of recording and which device made each file, and some video formats need the original names and folders to play. Rename a file only when its name is very long or has spaces or characters that software cannot handle, and log the old name and the new one. A synced folder is not a backup, because a file deleted or changed in one place is deleted or changed in the other. RAID, a way of spreading data across several drives in one box, is not a backup either. It survives the failure of one drive, but it does not bring back a file that was deleted, corrupted or altered. If your organisation is under threat, keep one copy with a trusted organisation that does not face the same threat.
```

- **Citation to add:** `[Archiving Video for Human Rights, 2026, pp. 55, 87–88, 105, 109–110](https://library.witness.org/product/archiving-video-for-human-rights/)`
- **Note:** "and log the old name and the new one" is not in WITNESS. It is the guide's existing rule (log each copy and change), added so the rename exception follows the Protocol (section C, conflict 4).

### 9. Extend "Hash each file when you collect it, and recheck it later."

- **Type:** extend technique (two insertions).
- **Location:** Collecting & preserving.
- **9a. Insert after** "SHA-256 is the usual choice today.":

```
Older functions such as MD5 and SHA-1 can catch accidental damage, for example from an interrupted copy. But a person can deliberately make a different file with the same hash, so do not use them for material that may become evidence.
```

- **9b. Insert after** "On macOS, run `shasum -a 256 filename`.":

```
Always give the option, because on macOS `shasum` with no option uses SHA-1.
```

- **9c. Insert after** "Compute it when you collect the file, or use a capture tool that does, and write it in your custody log.":

```
With each hash, record the file name, the hash function you used and the date you hashed.
```

- **Citation to add:** `[Archiving Video for Human Rights, 2026, pp. 41–44](https://library.witness.org/product/archiving-video-for-human-rights/)`

### 10. New technique and tool note: package each item with its documentation

- **Type:** new technique + tool note.
- **Location:** Collecting & preserving, straight after "Describe each saved item so others can use it later."
- **Insert:**

```
**Package each item with its documentation.** Keep each video, or each set of files that belong together, in its own folder with a clear and unique name. WITNESS's 2026 archiving guide calls this an information package. Put a text file in the folder with the key facts: IDs, the source and chain of custody, context, hashes, and rights and restrictions. Keep files that were created or posted together in one package, in their original order, and do not mix in unrelated files. To make later changes detectable, add a manifest, which is a list of every file in the package with its hash. Then hash the manifest. BagIt is a standard for packages built this way, and DART is a free tool that creates and checks them. Any later change makes the package fail the check. For that reason, do not put private information in such a package unless you are willing for it to be preserved and shared with the package. See: [[Describe each saved item so others can use it later]]; [[Hash each file when you collect it, and recheck it later]]; [[Keep a chain-of-custody log for every item]]. [Archiving Video for Human Rights, 2026, pp. 55, 89–94](https://library.witness.org/product/archiving-video-for-human-rights/)
```

- **Tool note**, Collecting & preserving:

```
- **DART for BagIt packages, and Fixity Pro for scheduled hash checks** (2026): [unverified]. WITNESS's 2026 archiving guide describes DART as a free tool that creates and validates BagIt packages. It describes Fixity Pro as a free desktop tool that re-hashes a collection on a schedule and reports files that were changed, added, removed or moved. The guide suggests checking on a schedule, for example yearly, and after each move to new storage. Neither tool was tested for this guide. ([Archiving Video for Human Rights, 2026, pp. 92–94, 110–111](https://library.witness.org/product/archiving-video-for-human-rights/))
```

### 11. New technique: what verifiable footage contains

- **Type:** new technique.
- **Location:** Images & video › `#### Video and audio`, straight after "Listen to a video's sound for clues."
- **Insert:**

```
**Know what verifiable footage contains, and ask your source for it.** People trained to film for evidence build checks into their footage. Knowing these checks tells you what to look for in a clip, and what to ask of someone who is about to film for you. WITNESS's field guide gives a test. Could someone who has never been to the place summarise what happened, and draw an accurate map of the scene, from the video alone? Footage that passes the test has several parts. The filmer says the date, time and place aloud, or holds up a written note, or films a clock, a newspaper front page, a street sign or a landmark. There is a very slow 360-degree pan, then wide, medium and close shots, each held for 10 seconds or more. If recording stopped, the next clip starts on the spot where the last one ended, so that the clips overlap. WITNESS's 2025 guide to filming after air strikes adds three things. The filmer states at the start how they will move through the scene, for example beginning in the north-east corner and moving clockwise. The filmer shows the horizon with the sun or moon, which helps an analyst work out the time. And objects such as craters appear in the same shot as nearby shops, homes or the street, so that they can be placed on a map. Treat each of these as a claim to test. The field guide's own verification section says a spoken or written date is one place to start, but the filmer could make it up. Narrated footage may also carry the names and contact details of the filmer and witnesses in its sound, so check for them before you share it. A filmer should say their name only when that is safe. The written note is the option for a filmer who must stay anonymous. See: [[Work out date and time from shadows; expect two answers]]; [[Test authenticity: earliest copy, then physical consistency]]; [[Check what your own files reveal before you share them]]. [Video as Evidence Field Guide: Compiled Sections, 2016, pp. 63–65, 104–107, 175](https://library.witness.org/product/video-as-evidence-compiled-sections/); [Filming the Aftermath of Aerial Attacks, 2025, pp. 7–9, 13](https://library.witness.org/product/filming-the-aftermath-of-aerial-attacks/)
```

- **Note:** the aerial-attacks PDF is laid out as two-page spreads. Pages 7–9 and 13 are PDF pages (printed pp. 12–17 and 24–25).

### 12. Extend "Gather every video of an event, starting with livestreams."

- **Type:** extend technique + tool note.
- **Location:** Images & video › `#### Video and audio`.
- **Append:**

```
A livestream may not stay online, so capture it. WITNESS's 2021 guide says most livestreams can be downloaded only after the broadcast ends, and that some platforms kept streams for a limited time or only if the streamer had turned saving on. If a stream may not be saved, record your screen while it runs. Note in your log that the file is a screen recording and not the platform's file. A screen recording also captures viewers' names and comments, which is a risk to them. Fixed cameras near the scene are a second source to ask about quickly, for example a shop's surveillance camera, a traffic camera or a police body camera. A 2020 WITNESS guide for US immigration lawyers warns that surveillance footage is often recorded over within a few days.
```

- **Citations to add:** `[Downloading Livestreams and Other Videos from Social Media, 2021, pp. 5, 8](https://library.witness.org/product/downloading-videos/)`; `[PART 1- Legal Guide: Video as Evidence U.S. Immigration, 2020, p. 46](https://library.witness.org/product/part-1-video-as-evidence-guide-u-s-immigration-law/)`
- **Note:** "Note in your log that the file is a screen recording" is the plan's Protocol-side condition, not WITNESS's (section C, conflict 6).
- **Tool note**, Images & video:

```
- **How long platforms kept livestreams** (2021): [unverified]. WITNESS reported in 2021 that Facebook and Twitter kept finished streams, YouTube kept them but the streamer could unlist them, Instagram kept them for 30 days in a private Live Archive, and Twitch kept them only if video-on-demand was turned on, for 14 to 60 days. These periods have probably changed. ([Downloading Livestreams and Other Videos from Social Media, 2021, p. 8](https://library.witness.org/product/downloading-videos/))
```

### 13. Extend "Check what your own files reveal before you share them."

- **Type:** extend technique.
- **Location:** Working safely & ethically › `#### Opsec`.
- **Append:**

```
Content credentials, the signed records that some cameras and apps attach to a file, are a newer way to give yourself away. A 2026 WITNESS report says they can carry personal details that the user or a tool's default settings added, and that a person's identity can be inferred from device IDs or certificate serial numbers in them. Removing EXIF data does not remove a content credential. Checking a credential can also expose you, because a remote checking service can log who checked which file, from where and when. For video, WITNESS's 2026 archiving guide says to remove metadata from the copy you will share by transcoding it, which means re-encoding it into a new file, with a tool such as HandBrake, VLC or FFmpeg. Then check what is left with ExifTool. See: [[Read content credentials as a file's history, not as proof]].
```

- **Citations to add:** `[C2PA Content Credentials and the Surveillance Risk: Adversarial Scenarios and Governance Gaps in the Content Provenance Ecosystem, 2026, pp. 11–12, 28](https://library.witness.org/product/c2pa-privacy/)`; `[Archiving Video for Human Rights, 2026, p. 157](https://library.witness.org/product/archiving-video-for-human-rights/)`
- **Note:** the report's scenarios on pp. 24–28 are illustrations, not documented incidents. The text above does not use them.

### 14. New technique: three lists (what to prove, what you hold, what is missing)

- **Type:** new technique.
- **Location:** Sensemaking & the research process › `#### Frame the question`, straight after "Define the question before you search."
- **Insert:**

```
**List what you must prove, what you hold and what is missing.** When the aim is accountability, plan your collection against what has to be proved. WITNESS's field guide describes a collection plan as three lists: the elements that must be proved, the evidence you already hold for each element, and the evidence you still need. Lawyers break every crime into elements, and each element must be proved separately. To find the elements without a lawyer, search for the country's penal or criminal code and use find-in-page for the offence. For international crimes, use the Elements of Crimes published by the International Criminal Court (ICC), or ask a law librarian. The plan shows whether a piece of footage is worth the risk of getting it, and it stops you collecting what others already have. The ICC's case against Ahmad Al Faqi Al Mahdi shows one body of footage doing several jobs. He was tried for destroying religious and historic buildings in Timbuktu, Mali, in 2012. According to a WITNESS field note, footage of the monuments before, during and after their destruction helped prove the act. Interviews in which he explained his reasons helped prove his knowledge and intent. Footage of the armed groups' flag, military vehicles and uniformed patrols helped prove that there was an armed conflict. Clips of him using a pickaxe and meeting his brigade helped show his role. See: [[Define the question before you search]]; [[Look for what links leaders to the events]]; [[Tag every verified item from one shared list]]. [Video as Evidence Field Guide: Compiled Sections, 2016, pp. 76–81, 83](https://library.witness.org/product/video-as-evidence-compiled-sections/); [VAE: Capturing Multiple Elements of a Crime on Camera – Field Note, 2021, pp. 2–5](https://library.witness.org/product/multiple-elements-crime/)
```

- **Left out on purpose:** the sentence and verdict in Al Mahdi, and the field guide's pointer to WIPO for penal codes. The inventory says both need checking against outside sources.

### 15. Extend "Look for what links leaders to the events."

- **Type:** extend technique.
- **Location:** People, organizations & specialized collections › `#### People, groups and accounts`.
- **Append:**

```
WITNESS's field guide sets out the three things a prosecutor must show to hold a commander responsible for crimes that others committed. The commander had effective command and control. The commander knew or should have known of the crimes. The commander failed to act to stop them. Effective command means power in fact, not a title on paper. Footage that shows no crime can help prove the first point. At the International Criminal Tribunal for the former Yugoslavia (ICTY), the prosecution used a video of a speech that General Mladić gave at a New Year's Eve party. In it he named the five members of the "inner core" of his Main Staff, including Tolimir, who was not present. The judges said they relied in part on the speech in finding that Tolimir was part of the decision-making group. He was convicted in December 2012. So keep speeches and footage of ceremonies and social events, even when their use is not yet clear.
```

- **Citation to add:** `[Video as Evidence Field Guide: Compiled Sections, 2016, pp. 36–37, 119–121, 130](https://library.witness.org/product/video-as-evidence-compiled-sections/)`
- **Left out on purpose:** the Bemba examples (pp. 124–129). The text was written in November 2015, before any verdict, and the later history of the case is not in the document.

### 16. Extend "Show only what the finding needs, and record hard decisions."

- **Type:** extend technique.
- **Location:** Working safely & ethically › `#### Ethics and privacy`.
- **Append:**

```
Take extra care with footage that the perpetrators filmed themselves. Before you republish or link to it, ask why it was made. WITNESS's field guide lists the usual aims: to spread fear, to dehumanise the victims, to glamorise violence and recruit, to entertain the abusers, to mislead, or as part of the abuse itself. Republishing can serve those aims and can harm the people shown a second time. In Malaysia, police filmed detainees who were forced to strip. When the videos became public in 2005 and were shown on television, a survivor recognised herself and asked people to stop circulating them. You can report on such footage without showing it or linking to it, as many newspapers do with hostage and execution videos.
```

- **Citation to add:** `[Video as Evidence Field Guide: Compiled Sections, 2016, p. 185](https://library.witness.org/product/video-as-evidence-compiled-sections/)`

### 17. Extend "Ask for consent before you republish footage of people."

- **Type:** extend technique (one sentence; the cross-link from item 1 goes in the same technique).
- **Insert after** "If sharing would likely put someone at risk and you cannot get consent, do not share the footage.":

```
If the uploader has since removed the video or made it private, the reason may be the safety of the filmer, the uploader or the people in it. Assess the risk again before you cite or show your saved copy.
```

- **Citation to add:** `[Video as Evidence Field Guide: Compiled Sections, 2016, p. 173](https://library.witness.org/product/video-as-evidence-compiled-sections/)`

### 18. Extend "Describe each saved item so others can use it later."

- **Type:** extend technique.
- **Location:** Collecting & preserving.
- **Append:**

```
WITNESS's 2026 archiving guide adds two fields to record. First, if you knowingly collect AI-generated or manipulated media, for example to study a disinformation campaign, label it as such. Record what is known about it: the model or platform, the kind of change, the prompt, the creation date and any media it drew on. Say plainly what you could not determine. Second, add a graphic-content field, so that colleagues are warned before they open an item. The guide's example uses a scale from 0, for no graphic imagery, to 4, for sustained violence or a death. See: [[Reduce the impact of graphic material]].
```

- **Citation to add:** `[Archiving Video for Human Rights, 2026, pp. 70, 79, 119, 122](https://library.witness.org/product/archiving-video-for-human-rights/)`

### 19. Extend "Check the file's details before searching the image." and "Run the same image through several engines."

- **Type:** extend technique (two one-sentence edits).
- **Location:** Images & video › `#### Search for the image`.
- **19a. Append to "Check the file's details before searching the image.":**

```
Read the right date field. A 2025 verification guide by WITNESS Africa notes that in Windows file Properties, "Date taken" is the date of capture, and "Created" is the date the file arrived on your machine.
```

  Citation to add: `[Community-based Approaches to Verification, 2025, p. 70](https://library.witness.org/product/community-based-approaches-to-verification/)`

- **19b. Append to "Run the same image through several engines.":**

```
In TinEye, sort the results by Oldest. A 2025 guide by WITNESS Africa notes that TinEye's "first found" date is the date TinEye's crawler found the image, not the date the image was published.
```

  Citation to add: `[Community-based Approaches to Verification, 2025, p. 86](https://library.witness.org/product/community-based-approaches-to-verification/)`

### 20. Optional new technique: footage filmed during an internet shutdown

- **Type:** new technique. Lowest priority. The source text was last reviewed in January 2020 and was written for Android phones. Include it only if the implementer confirms the pages (section G).
- **Location:** Verification & provenance › `#### Check images, video and files`, straight after "Convert upload times to the time where the event happened."
- **Insert:**

```
**Expect weaker time evidence for footage filmed during an internet shutdown.** An upload time normally shows that a video existed by a certain moment. Footage filmed while the internet was cut has no such anchor, because it was uploaded later or by someone else. WITNESS's guidance for people who document during shutdowns, last reviewed in January 2020, lists what else is usually missing. Fewer other videos exist to compare it with. The file may have passed through many hands offline, so its source is harder to trace. The filmer may have had to delete the original or get rid of the phone. Details are forgotten when the app could not record metadata offline. Location metadata recorded offline can also be wrong. If an app gets its location from a network look-up and not from the phone's own sensors, it may record the last place where the phone had a data connection. So rely more on what is visible in the frame, and ask how the file reached you. Try to get the original from the filmer, which WITNESS says gives a shorter and more complete chain of custody. See: [[Convert upload times to the time where the event happened]]; [[Treat EXIF GPS as a lead to check]]; [[Ask the sender for the original file, not a compressed copy]]. [Documenting During Internet Shutdowns: Full Blog Series, 2021, pp. 9, 11–12](https://library.witness.org/product/documenting-during-internet-shutdowns-full-blog-series/)
```

- If item 7 is not merged, replace the third `[[...]]` with `[[Keep a chain-of-custody log for every item]]`.

### Habits and checklist

No change. The 12 habits and 15 checklist steps already cover every accepted item, and `build.py` asserts both counts.

---

## C. Conflicts and how the plan resolves them

The Protocol PDF is not in this checkout. "Protocol position" below means the position as `lessons.md` already cites it.

| # | WITNESS material | Guide / Protocol position | Resolution in this plan |
|---|---|---|---|
| 1 | **MD5 and SHA-1.** Quick Guide to Video Archiving (2024, p. 3) and the Environmental Defense Guide (p. 125) name SHA-1 and MD5 as the common choices. | "Hash each file when you collect it, and recheck it later": SHA-256 is the usual choice; the Protocol names no algorithm and says to follow the current standard (Protocol p. 59). | Keep SHA-256. Item 9 adds WITNESS's own 2026 explanation of why the older functions are weaker (ARCH p. 41). The 2024 and Environmental Defense sentences are not cited. |
| 2 | **GPS on.** Several filming tip sheets say to turn GPS on; others say to turn it off when at risk or not to share location. | The Protocol puts the security assessment first and asks that metadata be preserved where possible. | No "turn GPS on" instruction is added. Item 11 describes location as something a filmer says or shows, and names it only "when that is safe". |
| 3 | **Consumer cloud and chat apps as backup.** Recommended in some Asia tip sheets; the US sheet warns against it. | "Keep one untouched original and work only on copies" and "Collect only what the question needs": assess storage, encrypt, limit access. | Not imported. Item 8 adds only "syncing is not backup" and the trusted-organisation copy. |
| 4 | **Never rename.** WITNESS says never rename an original (ARCH pp. 55, 87–88). The guide's 2020 tool note, from Digital Witness, says to remove file-name characters that break software. DatNav (p. 49) says to rename files in sequence. | Keep originals unaltered and log every change. | Item 8: do not rename, except where a name breaks software, and then log the old and new names. This is also what ARCH says (rename only for reserved characters, spaces or very long names). DatNav's advice is rejected. The 2020 tool note stays as it is. |
| 5 | **yt-dlp and terms of service.** ARCH pp. 72–75 recommends yt-dlp and browser cookies and says nothing about platforms' terms. A 2014 WITNESS chart says downloading others' YouTube videos broke YouTube's terms. | "Know what your tools reveal, and use material lawfully"; "Weigh a research identity against the rules and honesty". | Item 6 states the gap, cites the 2014 chart with its date, tells the reader to find out the position and record the decision, and cross-links the lawful-use technique. The tool note says not to log in with a personal account. |
| 6 | **Screen-recording a livestream** (Downloading Livestreams, p. 5). | "Capture everything you would need to prove what you saw": keep each file in the format received. | Item 12 presents it only as a fallback when the stream may not be saved, and requires a log note that the file is a screen recording. |
| 7 | **Deletion requests.** Interviewing with Care (p. 9) says keep unredacted copies unless the interviewee asks you to destroy them. | "Keep one untouched original and work only on copies". The Protocol's position on deletion requests was not checked. | Left out. Open question for the user. |
| 8 | **Recording without full consent.** FG pp. 146, 163–164 accepts that a field interview is sometimes recorded without full informed consent. | "Ask for consent before you republish footage of people" (Protocol p. 14): no consent and likely risk means do not share. | Left out. The guide's rule is unchanged. The two concern different acts (recording, publishing), and the guide does not teach interviewing. |
| 9 | **Misdated event.** Filming the Aftermath of Aerial Attacks (PDF p. 10) dates the Khan Sheikhoun attack to April 2016. The inventory says it was 4 April 2017. | Accuracy. | The Khan Sheikhoun case note is not used. Item 11 cites other pages of that guide. |
| 10 | **Integrity before custody.** FG p. 68 tells a filmer who must choose to protect the file's integrity before tracking its path. | "Keep a chain-of-custody log for every item": a log with no gaps (Protocol pp. 47, 61, 86). | Not imported. |
| 11 | **Publish notice evidence widely** (FG pp. 127, 136). | "Don't let your research alert the subject"; "Show only what the finding needs, and record hard decisions". | Not imported. It is advocacy advice. |
| 12 | **Detectors are "typically 85–90%" accurate** (Things to know before using AI detection tools, PDF p. 2). | Unsourced, and contradicted by WITNESS's own TRIED overview and the guide's Bellingcat test. | Not cited. Item 2 uses the TRIED figure (36% of cases unreliable) and cites only p. 3 of the 2025 booklet, for a different point. |
| 13 | **Research ("sock puppet") accounts without a terms caveat** (Community-based Approaches, p. 14); **burner accounts and denying you hold an account** (Doxxing sheet, pp. 9, 12). | "Weigh a research identity against the rules and honesty". | Not imported. |
| 14 | **"Always start with Yandex"** (Community-based Approaches, p. 87). | "Run the same image through several engines". | Not imported. Item 19b takes only the TinEye point from the same guide. |
| 15 | **"In the Northern Hemisphere shadows never point south"** (same guide, pp. 53, 55). | "Work out date and time from shadows; expect two answers". The rule is false in the tropics. | Not imported. |
| 16 | **Unverified footage may be shared with caveats** (FG pp. 189–190). | "Grade your confidence and keep records": label it "could not verify". | Not imported. The guide's rule stands. |
| 17 | **Do not collect unless seven conditions are met** (Should I Collect and Archive These Videos?), against preserve-at-once. | Protocol: preserve what the purpose needs, minimise, restrict access, plan retention. "Collect only what the question needs" already says this. | No new technique. Item 17 adds the one point the guide lacked: re-assess a video its uploader withdrew. |
| 18 | **Face blurring.** Older WITNESS sheets recommend blurring and YouTube's blur tool. ARCH p. 160 says AI can undo blurring. | Not a Protocol conflict. The guide already says future tools may undo blurring. | Item 1 follows the 2026 text. The older sheets' blur advice is not cited. |
| 19 | **Raw footage is a liability; conceal at filming** (Concealing Identity, pp. 1, 3). | Keep the original as evidence. | Item 1 keeps the original "unchanged in secure storage". The filming-time advice is not imported. |
| 20 | **A third-party archive copy may be enough** (ARCH p. 77). | A PDF or screenshot is for working notes; evidence needs the full capture set. | Not imported. No conflict if limited to reference use, but it adds nothing the guide needs. |
| 21 | **Bluetooth called "secure"** (2015 transfer guide) against the 2020 shutdown series, which says it is not. | — | Neither is cited. |

---

## D. Rejected, and why

**Not WITNESS-authored; would need the user's approval as sources.**
- *Evaluating digital open source imagery: A guide for judges and fact-finders* (2024, all rights reserved; 13 authors). It is the strongest rejected item. It has a checklist of what a court will test, the four roles of a source, the "verified badge verifies the account, not the content" point, and the Lekki Tollgate example of two metadata viewers showing different dates. Ask the user whether to approve it.
- *DatNav* (2016; Amnesty International, Benetech, The Engine Room). Dated, partly in conflict with the Protocol (rename files, "minimal" tampering), and it says every photo has EXIF, which is wrong.
- Reports WITNESS only points to: the Bellingcat and Nation Media investigation of Kenyan ammunition in Sudan, the Airwars and Sky News "Killings They Tweeted" work, the ICRC Professional Standards, the Tow Center and Online News Association passages, the elgrito.witness.org "Profiling the Police" site (outside the library, not fetched).

**Examples that need a primary source the inventories could not check.** Bemba (written before the verdict); Lubanga age estimation; Ghouta 2013; the Khan Sheikhoun case note (wrong year in the source); the Malta "Syrian hero boy" film (the endnote cites the wrong link); the 2017 misidentified rally-goer; Walter Scott and Eric Garner release timing; the Hernandez Cuevas declaration; the election-disinformation examples; the Kashmir WhatsApp removals; the Al Mahdi sentence.

**Unsourced or unchecked figures.** The "85–90%" detector accuracy claim. The TRIED chart on p. 4, whose text extraction is ambiguous (only the 36% figure on p. 3 is used). The Pew link-rot figures in ARCH pp. 9–10, which the inventory says to check at the source. The Syria Justice and Accountability Centre "90%" estimate and the "82% of researchers" figure in DatNav. William Wiley's "10% / 90%" estimate.

**Duplicates of what the guide already teaches.** SIFT and lateral reading; reverse-search several engines; find the original upload; upload time is not filming time; 3-2-1 backups; chain-of-custody fields; data minimisation and the "should I collect" questions; viewing tips for graphic material; vicarious trauma signs; content credentials are not proof; staged footage; recycled footage examples; C2PA manifest structure; perceptual hashing; the 2020 file-receiving routine; the Activists' Guide to Archiving Video (replaced by the 2026 guide); the Quick Guide to Video Archiving; the Basic Practices mini guide (same text as the Field Guide).

**Filmer-only material.** Phone set-up, factory reset, passcodes, offline backup to USB drives, offline file sharing (Briar, Bridgefy), protest and police filming tip sheets by country, election-offence filming sheets, immigration-enforcement filming sheets, the spiral method in full, slates and scripts in full, double-tap strike safety, crater and remnant filming, upload titles and tags. Item 11 keeps only what an investigator needs to recognise or to ask for.

**Interviewing.** Preliminary interviews, question technique, the PEACE model, informed-consent templates, remote-interview recording, interviewing survivors of sexual violence. The guide is about open sources. This could be a later addition to "Asking people" if the user wants it.

**Advocacy, production and policy.** Video advocacy planning, legal video advocacy worksheets, Right to Record campaign items, *Ticks or It Didn't Happen*, *Just Joking!*, *Fortifying Community Truth*, *Truth Tellers*, *Embedding Human Rights in Technical Standards*, the archiving survey and campaign essays, the Berkeley Copwatch database templates.

**Jurisdiction-specific law.** US immigration procedure (only p. 46 is used), call-recording law in US states, the Mexican right-to-record Q&A.

**Dated tools.** Every tool named in 2014–2016 texts (YouTube Data Viewer, Geofeedia, Panoramio, InformaCam, StoryMaker, TrueCrypt, Wuala, SpiderOak, BitTorrent Sync, the YouTube blur tool). The 2021 list of download tools. OBS and Android screen-recording details. The SunCalc URL trick and eleif.net/photomeasure. Telegram's "export needs the website build on a Mac" (the guide's tool note already covers the Mac problem, and the library entry reprints a 2022 blog post, so its year is ambiguous).

**Considered and held back to keep the plan small.** ProofMode, Tella and OONI Probe tool notes (the ProofMode entry is a one-paragraph stub; app facts date from January 2020). "Don't let a montage or timeline imply a link you have not shown" (FG pp. 194–195): a good candidate for a later pass. The six questions for choosing a documentation app. Border-crossing device steps and two-factor advice from the 2023 Gaza safety sheet. The collection-policy and submission-form advice in ARCH. The "what we know / what we don't know" format. Exculpatory evidence. Consent being tied to one purpose.

**Translations.** All of them. Two Arabic items and one Farsi item have no English original in the library and were not assessed.

**Videos and courses.** None was watched or taken. None is cited.

---

## E. Allowlist additions for `data/witness_sources.json`

`data/` is not in this checkout, so the existing file could not be read. Append these 16 entries (check for duplicates first). `scripts/check_citations.py` already accepts `library.witness.org` and normalises the trailing slash.

"published" is the `products.json` date unless the note says otherwise. In every case the year matches the year used in the citations.

```json
[
  {"url": "https://library.witness.org/product/archiving-video-for-human-rights/", "title": "Archiving Video for Human Rights", "published": "2026-10-01"},
  {"url": "https://library.witness.org/product/video-as-evidence-compiled-sections/", "title": "Video as Evidence Field Guide: Compiled Sections", "published": "2016-03-29"},
  {"url": "https://library.witness.org/product/concealing-identity/", "title": "Concealing Identity in Interviews", "published": "2014-06-12"},
  {"url": "https://library.witness.org/product/ai-detection-tips-for-fact-checkers/", "title": "AI Detection Tips For Fact-Checkers", "published": "2026-09-09"},
  {"url": "https://library.witness.org/product/tried-truly-innovative-and-effective-ai-detection-benchmark/", "title": "Overview of TRIED: WITNESS' Truly Innovative and Effective AI Detection Benchmark", "published": "2025-07-08"},
  {"url": "https://library.witness.org/product/things-to-know-before-using-ai-detection-tools/", "title": "Things to know before using AI detection tools", "published": "2025-04-01"},
  {"url": "https://library.witness.org/product/five-lessons-from-the-nepal-floods-as-ai-worsens-audio-visual-truth-in-climate-disasters/", "title": "Five lessons from the Nepal floods, as AI worsens audio-visual truth in climate disasters", "published": "2026-09-21"},
  {"url": "https://library.witness.org/product/video-evidence-case-study-filming-long-crime/", "title": "Video as Evidence: Filming Long After a Crime – Case Study", "published": "2015-02-18"},
  {"url": "https://library.witness.org/product/transferring-human-rights-video-online/", "title": "Transferring Human Rights Video Online", "published": "2014-06-11"},
  {"url": "https://library.witness.org/product/downloading-videos/", "title": "Downloading Livestreams and Other Videos from Social Media", "published": "2021-10-27"},
  {"url": "https://library.witness.org/product/part-1-video-as-evidence-guide-u-s-immigration-law/", "title": "PART 1- Legal Guide: Video as Evidence U.S. Immigration", "published": "2020-11-30"},
  {"url": "https://library.witness.org/product/multiple-elements-crime/", "title": "VAE: Capturing Multiple Elements of a Crime on Camera – Field Note", "published": "2021-03-29"},
  {"url": "https://library.witness.org/product/c2pa-privacy/", "title": "C2PA Content Credentials and the Surveillance Risk: Adversarial Scenarios and Governance Gaps in the Content Provenance Ecosystem", "published": "2026-07-07"},
  {"url": "https://library.witness.org/product/community-based-approaches-to-verification/", "title": "Community-based Approaches to Verification", "published": "2025-01-10"},
  {"url": "https://library.witness.org/product/filming-the-aftermath-of-aerial-attacks/", "title": "Filming the Aftermath of Aerial Attacks", "published": "2025-10-20"},
  {"url": "https://library.witness.org/product/documenting-during-internet-shutdowns-full-blog-series/", "title": "Documenting During Internet Shutdowns: Full Blog Series", "published": "2021-09-01"}
]
```

Dates that do not come from `products.json`:

- *Archiving Video for Human Rights*: `products.json` says 2016-11-25, which is wrong for this document. The PDF prints "October 2026, Version 1.0" with no day. "2026-10-01" stands for October 2026. If the allowlist accepts a month, use "2026-10".
- *Video as Evidence Field Guide: Compiled Sections*: `products.json` says 2015-07-21. The landing page says "Last updated March 29, 2016", and the file name agrees. The citations use 2016.

Dates where the document and the library differ within the same year or by content, kept on the `products.json` date:

- TRIED overview: document dated June 2025.
- Transferring Human Rights Video Online: PDF created 23 January 2014.
- Documenting During Internet Shutdowns: each part says "Last reviewed: 31 January 2020". Item 20 says so in its text.
- Filming Long After a Crime: no date printed; PDF created 2015-02-18.
- Concealing Identity: PDF created 2014-01-20.

---

## F. Design changes to `site/src/template.html`

No CSS, JS or layout change. `build.py` already gives every `witness.org` link the class `src-wit`, which shows the label "WITNESS".

Three text edits are needed, because the page's description of its sources would otherwise be wrong:

1. **About paragraph** (the paragraph that starts "Other techniques and cases come from practitioners' blogs"). Old sentence:

   > The material on synthetic audio and content credentials draws on `<a href="https://www.witness.org" rel="noopener">WITNESS</a>`, a human-rights video organisation.

   New sentences:

   > `<a href="https://www.witness.org" rel="noopener">WITNESS</a>`, a human-rights video organisation, is the source for the material on synthetic audio, AI detectors and content credentials. Its `<a href="https://library.witness.org/" rel="noopener">resource library</a>` also supplies techniques on preserving video, on what verifiable footage contains and on protecting the people shown in footage, and two worked cases.

2. **Worked-cases introduction** (the paragraph that starts "These are `<!--@N_CASE-->` real investigations"). Old:

   > The others come from Bellingcat, OSINTme, Dutch OSINT Guy and the book `<cite>Digital Witness</cite>`, and each case links to its source.

   New:

   > The others come from Bellingcat, OSINTme, Dutch OSINT Guy, WITNESS and the book `<cite>Digital Witness</cite>`, and each case links to its source.

3. No change to the `<meta name="description">`: it already names WITNESS.

If either case is dropped, adjust "two worked cases" in edit 1, and skip edit 2 if both are dropped.

---

## G. Implementation notes

**Order of work.**
1. Back up `distilled/lessons.md` to `distilled/backups/`.
2. Add the section E entries to `data/witness_sources.json` (on the machine that has `data/`).
3. Apply section B to `distilled/lessons.md`, and section F to `site/src/template.html`. Never edit `site/index.html` by hand.
4. `python3 -I site/src/build.py`, then `python3 -I scripts/check_citations.py distilled/lessons.md site/index.html`.
5. Update `CLAUDE.md`: the library is an approved WITNESS location (the check script already says "approved 2026-12-05"), the case count (46 becomes 48), and the citation format for library items.

**Build constraints (`site/src/build.py`).**
- Each technique is one line: `**Title.** body citations`. The line must end with one or more markdown links joined by `; `. Nothing may follow the last link.
- ` See: [[...]]; [[...]].` goes before the citations. Every `[[...]]` must match a technique title exactly. The new titles this plan links to are: "Cover a face completely, and hide every other route to the person" (item 1) and "Ask the sender for the original file, not a compressed copy" (item 7). If either title is changed, change every `[[...]]` that names it (items 1 and 20).
- Technique ids are slugs of titles, and the build fails on a duplicate title or id. None of the eight new titles duplicates an existing one.
- Do not use square brackets in body text except in `[[...]]` and markdown links. Do not use `*` in body text.
- Cases: the five italic fields in order, numbered steps with two-space indent and no gaps, at least 4 steps, exactly one step starting with `**Key step:**`, the optional `- *Techniques used:*` last. The header line must end with `)` after the source link.
- `build.py` asserts 12 habits and 15 checklist steps; the plan changes neither. It asserts `N_CASE >= 24`, not an exact count, and prints the technique, tool-note and case counts. Check whether any other file hard-codes 46 cases.
- Every tool note needs a status chip. All four new notes use `[unverified]`.
- Collecting & preserving has no `####` groups and goes from 14 to 17 techniques, which is under the 20 that calls for groups. `NO_OWN_CASES` stays as it is. Because the plan adds no case that names a Collecting technique, that chapter's "cases that use its techniques" list does not change.
- No new chapter, so no change to `CHAPTERS` or `art.py`.

**What the implementer must verify on the PDF page before merging** (`pdftotext -f N -l N`, in a new empty directory, with `-I` for any Python). The inventories were written by agents and I did not re-read the PDFs.
1. **Item 4 (Gyirong case), NEPAL pp. 8 and 13.** Confirm: the year of the collapse (the inventory gives only "26 August"; if the page gives the year, add it to the question and to item 3); that the doubted clip is the Gyirong border-post footage and that the doubt was the colour shift; what the 89%, 54.9% and 99% scores measure and which tools gave them; that Annapurna Post published on 26 August; who explained the colour shift; the order of the checks. Reorder or reword the steps to match the page. If the page does not support at least four steps, drop the case and keep its facts as two sentences in "Expect real footage to be called fake; show your working".
2. **Item 5 (Dokmanović case), case study pp. 1–2.** Confirm: whose investigator Vladimir Dzuro was; the names of points A and B, and use them if given; which tree was the walnut; whether the source reports any test of the time stamp (CASE_STUDY_BRIEF asks the obvious-approach field to say whether it was tried); the "nine days" detail. Do not name the tree expert unless the spelling is settled.
3. **Item 3.** What "Indicator" is, so the text can say so in a few words; which clips Meta's detector flagged.
4. **Item 6.** The exact option spellings on ARCH pp. 73–75 (`--write-info-json`, `--output`, `--batch-file`, `--cookies-from-browser`, `-F`, `-f`). CLAUDE.md says to verify a trick before presenting it as current: run `yt-dlp --help` if it is installed and change the tool note's chip to `[still works]` for the options that are found. Confirm the 2014 chart's wording on p. 2.
5. **Item 7.** The WhatsApp, Telegram and Signal wording on ARCH pp. 63 and 78, and the 100 MB limit.
6. **Item 15.** The Tolimir pages (FG pp. 36–37): the "inner core" wording, that Tolimir was absent, the December 2012 date. Do not quote the speech; the inventory says its transcription has errors.
7. **Item 14.** That FG p. 83 names the ICC's Elements of Crimes, and the four Al Mahdi roles on field note pp. 2–5.
8. **Item 20.** The compiled PDF's pages 9 and 11–12, and the "Last reviewed: 31 January 2020" line. Drop the item if the pages do not match.
9. **Items 2, 13, 19.** Spot-check one page each (tip sheet pp. 1–2; C2PA report pp. 11–12 and 28; Community-based Approaches pp. 70 and 86). The C2PA report's printed page numbers are PDF page + 1, and Community-based Approaches' printed numbers are PDF page − 3 at p. 70 and PDF page − 6 at p. 86. The plan cites PDF pages throughout.
10. **Citation titles.** The titles in section B follow `products.json`. If the allowlist or the page label needs a shorter form, change the title in both places.

**Style.** Give `distilled/prose/STYLE_BRIEF.md` to any agent that rewrites the inserted text. The inserted text keeps British spelling ("organisation", "summarise"). Keep every hedge ("may", "often", "usually", "can", "some", "most").

**Open questions for the user.**
- Approve the judges guide (trueproject.co.uk/osguide) as a source? It would add the court-readiness checklist and the source-role vocabulary.
- How should the guide treat a source's request to destroy material (conflict 7)? It needs the Protocol's text.
- Is interviewing in scope (section D)?
