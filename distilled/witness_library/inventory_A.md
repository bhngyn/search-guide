# WITNESS Library inventory: slice A

Slice: open source investigations and verification; technology threats and opportunities (AI detection, C2PA and provenance, synthetic media, verification guides, the guide for judges).

Read on 2026-12-05. All 29 entries in `slice_A.json` downloaded (HTTP 200). 24 are English; 5 are translations.

How to read this file:

- **Dates.** "Library date" is the date in `products.json`. "Document date" is the date printed in the PDF, given when it differs.
- **Page numbers.** "PDF p. N" is the page of the PDF file (what `pdftotext -f N -l N` returns). Where the printed page number differs, the offset is stated in the entry header. Several PDFs are laid out as two-page spreads, so one PDF page holds two printed pages.
- **Marks.** NEW = not in `distilled/lessons.md`. OVERLAP = already covered; the existing technique is named. CONFLICT = disagrees with the Berkeley Protocol or the guide; the resolution is given.
- **Licence.** The library FAQ says its resources are under CC BY-NC 4.0 (one FAQ line says CC BY-SA). "Not stated" below means the PDF itself prints no licence.
- **Citing.** `data/witness_sources.json` is not in this checkout. `library.witness.org` URLs will need adding to the WITNESS allowlist before any of these are cited. Two documents are not WITNESS-authored (the judges guide and DatNav) and need the user's approval as sources.
- One PDF (2334) has no text layer. I read it from rendered page images.
- Long reports that are mainly policy (Ticks or It Didn't Happen, Fortifying Community Truth, Just Joking, Truth Tellers, Embedding Human Rights in Technical Standards) and parts of DatNav were skimmed, not read line by line. Teachings listed from them were read on the page cited.

---

## Translations (one line each)

- **239056** Dicas de detecção de IA (library date 2026-10-02). Portuguese translation of "AI Detection Tips For Fact-Checkers" (239013). <https://library.witness.org/product/dicas-de-detecao-de-ia/>
- **239037** O que é preciso saber sobre o uso de ferramentas de detecção de IA (2026-09-18). Portuguese translation of "Things to know before using AI detection tools" (237833). <https://library.witness.org/product/o-que-e-preciso-saber-sobre-o-uso-de-ferramentas-de-deteccao-de-ia/>
- **238282** Un enfoque comunitario de la verificación visual para fortalecer la verdad (2025-09-05). Spanish translation and adaptation, by WITNESS Latin America and the Caribbean, of "Community-based Approaches to Verification" (237625). 141 pp. <https://library.witness.org/product/un-enfoque-comunitario-de-la-verificacion-visual-para-fortalecer-la-verdad/>
- **238013** Spanish translation of "Evaluating digital open source imagery: A guide for judges and fact-finders" (238008) (2025-05-30). 36 pp. <https://library.witness.org/product/evaluacion-de-imagenes-digitales-de-fuentes-abiertas-guia-para-jueces-juezas-y-personas-responsables-de-la-determinacion-de-los-hechos/>
- **238016** Arabic translation of the same judges guide (238008) (2025-05-30). 32 pp. <https://library.witness.org/product/%d8%aa%d9%82%d9%8a%d9%8a%d9%85-%d8%a7%d9%84%d9%85%d9%88%d8%a7%d8%af-%d8%a7%d9%84%d9%85%d8%b5%d9%88%d8%b1%d8%a9-%d8%a7%d9%84%d8%b1%d9%82%d9%85%d9%8a%d8%a9-%d9%85%d9%81%d8%aa%d9%88%d8%ad%d8%a9-%d8%a7/>

---

## English resources

### 1. AI Detection Tips For Fact-Checkers (239013)

- Landing: <https://library.witness.org/product/ai-detection-tips-for-fact-checkers/>
- Library date 2026-09-09. PDF created 9 September 2026. Title printed in the PDF: "AI Detection Tips From Fact-Checkers For Fact-Checkers".
- Format: tip sheet, 4 pp. Printed page = PDF page.
- PDF: <https://librarywebfiles.s3.us-west-2.amazonaws.com/Training+Materials/Training+PDFs/TTO/AI+Detection+Tips+From+Fact-Checkers+For+Fact-Checkers09082926.pdf>
- Licence: not stated.

**Summary.** Practical tips for using AI detection tools, collected from fact-checking partners of WITNESS's Deepfakes Rapid Response Force (FactSpace West Africa, GeoFacts, Myth Detector). The tips are grouped under the six considerations of WITNESS's TRIED benchmark.

**Relevance: high.** It is the most concrete, most recent advice in the slice on how to run a detector properly, and the guide has little on that.

| # | Teaching | Page | Mark |
|---|---|---|---|
| 1 | Before running a detector, trace the earliest version by reverse searching the image or video key frames. This can show the content is old or out of context, reveal small edits, or find a higher-quality copy to test. | p. 1 | OVERLAP: "Test authenticity: earliest copy, then physical consistency"; "Look for the real footage a deepfake was built from". No new detail. |
| 2 | Do not rely on Google Lens alone. Run Yandex and TinEye too and compare. | p. 1 | OVERLAP: "Run the same image through several engines". |
| 3 | Detectors cannot tell deceptive edits from harmless ones. Overlaid graphics and blurring cause false positives. A negative result does not prove the content is authentic. | p. 1 | OVERLAP: "Treat manipulation detectors as weak evidence"; "Expect real footage to be called fake; show your working". |
| 4 | Check the tool's minimum audio or video length. Results on clips shorter than that may be unreliable. | p. 1 | NEW |
| 5 | Before using a tool, find out what it was trained on, which media types and manipulations it claims to detect, its stated limits, and what evidence it returns (confidence score, artefacts, localisation of the edit, model details). | p. 2 | NEW |
| 6 | Agree in advance how the team will decide when tools disagree. | p. 2 | NEW |
| 7 | Download the same content from each platform it appears on (TikTok, X, Instagram, YouTube) and run every version. A detector may be trained on one platform's file format. | p. 2 | NEW |
| 8 | Run a control sample first. Upload content you know is authentic, with similar file type, resolution, lighting and subject, to see what the tool says about a real file of that kind. | p. 2 | NEW. Extends "Test an analysis tool on dates when nothing happened", which makes the same point for satellite tools. |
| 9 | Cross-check with more than one tool. | p. 2 | OVERLAP: "Treat manipulation detectors as weak evidence". |
| 10 | Keep a shared record of how each tool performed in your own tests. | p. 2 | NEW (minor) |
| 11 | Expect tools to perform unevenly across languages, skin tones and regions, and say so when you report a result. | p. 3 | OVERLAP (partial): "Check suspect audio twice: is it AI, and is it this person?". Adds the reporting duty. |
| 12 | Check when the tool was last updated. Re-test tools you dropped, because they change. | p. 3 | NEW |
| 13 | Detection is one step. Do ordinary verification first, and ask a specialist when the stakes are high or the signals conflict. | p. 3 | OVERLAP: "Treat manipulation detectors as weak evidence". |

**Where NEW teachings land.** Chapter "Images & video", extend "Treat manipulation detectors as weak evidence" with items 4, 7 and 8, or add a technique "Test a detector on known-real footage before you trust it" carrying items 4–8 and 12.

---

### 2. Things to know before using AI detection tools (237833)

- Landing: <https://library.witness.org/product/things-to-know-before-using-ai-detection-tools/>
- Library date 2025-04-01. PDF created 7 April 2025 (file `EN_AIDetectionTips_202504.pdf`).
- Format: booklet, 5 PDF pages laid out as spreads. PDF p. 2 = printed p. 3; PDF p. 3 = printed pp. 4–5; PDF p. 4 = printed pp. 6–7.
- PDF: <https://librarywebfiles.s3.us-west-2.amazonaws.com/Training+Materials/Training+PDFs/WITNESS+Tip+Sheets/English/Things+To+Know+Before+Using+AI+Detection+Tools/EN_AIDetectionTips_202504.pdf>
- Licence: CC BY-NC 4.0 (printed on PDF p. 2).

**Summary.** A short primer on what AI detectors can and cannot do, what to do before and while using one, how to report results, and how to read cryptographically signed metadata.

**Relevance: high**, but mostly as support for techniques the guide already has.

| # | Teaching | Page | Mark |
|---|---|---|---|
| 1 | States that detector accuracy is "typically between 85-90%". | PDF p. 2 | CONFLICT. The figure has no source in the document. It disagrees with the guide's Bellingcat test and with WITNESS's own TRIED overview, where advanced tools failed in 36% of real cases (entry 3). The Protocol asks for accuracy and for stating the limits of a method, so do not cite this figure. |
| 2 | No one tool covers every media type. Audio detection is the least developed. Low resolution and compression reduce accuracy. Expect false positives and false negatives. | PDF p. 2 | OVERLAP: "Treat manipulation detectors as weak evidence"; "Check suspect audio twice". |
| 3 | Start with SIFT: stop, investigate the source, find better coverage, trace claims to the original. | PDF p. 3 | OVERLAP: the guide teaches lateral reading but does not use the name SIFT. The name is a small citable addition. |
| 4 | Get the highest-quality, most original version before testing. | PDF p. 3 | OVERLAP: "Test authenticity: earliest copy, then physical consistency". |
| 5 | Separate the audio from the video and test each on its own, with a tool built for that media type. | PDF p. 3 | NEW |
| 6 | When you report a detector result, describe your process, explain the tool's limits, and give the context and timing. | PDF p. 4 | OVERLAP: "Expect real footage to be called fake; show your working". |
| 7 | Signed ("cryptographic") metadata is ordinary metadata tied to one version of a file and vouched for by a signer. The viewer still decides whether to trust the signer. False content can carry valid signed metadata, and true content may carry none. WITNESS argues it should record how media was made, not who made it. | PDF p. 4 | OVERLAP: "Read content credentials as a file's history, not as proof". The "how, not who" point is a citable detail. |

**Where NEW teachings land.** Item 5 extends "Check suspect audio twice: is it AI, and is it this person?" (Images & video).

---

### 3. Overview of TRIED: the WITNESS AI detection benchmark (238141)

- Landing: <https://library.witness.org/product/tried-truly-innovative-and-effective-ai-detection-benchmark/>
- Library date 2025-07-08. Document dated June 2025. The full paper is arXiv:2504.21489.
- Format: brief, 7 pp. Printed page = PDF page.
- PDF: <https://librarywebfiles.s3.us-west-2.amazonaws.com/Training+Materials/Training+PDFs/TTO/WITNESS+TRIED+AI+Detection3.pdf>
- Licence: not stated.

**Summary.** Summarises what WITNESS learned from cases escalated to its Deepfakes Rapid Response Force (launched March 2023) and proposes a benchmark for detectors. Pages 5–6 are recommendations to developers and regulators.

**Relevance: medium to high.** It adds evidence for techniques the guide already has, not new instructions.

| # | Teaching or fact | Page | Mark |
|---|---|---|---|
| 1 | In 36% of the Force's cases, advanced detection tools did not give reliable results. The causes named are compression and training data that did not represent the content. | p. 3 | NEW statistic for "Treat manipulation detectors as weak evidence". |
| 2 | 64% of cases were audio, 31% video and 5% images. Cases came from Africa (30%), Asia (28%), Europe (28%) and Latin America (14%). | p. 3 | NEW statistic for "Check suspect audio twice". |
| 3 | A leaked audio conversation from Nigeria stayed inconclusive because of low quality, compression and background music. | p. 3 | NEW example |
| 4 | Public detectors gave conflicting results on an image from Mexico said to show López Obrador with El Chapo. On a video of a former president of Ghana, compression and darker skin tone may have misled the tools. | p. 4 | NEW examples |
| 5 | In 33% of cases the experts relied on other methods: metadata analysis, human analysis, and tracking related accounts. A "Nazi salute" image of a Ukrainian soldier produced conflicting detector output and was resolved by manual analysis. | p. 4 | OVERLAP with a citable figure: detectors are one step among several. |
| 6 | A chart lists limiting factors with percentages (low quality or compression is the largest, at 39%). | p. 4 | The text extraction of the chart is partly ambiguous. Check the page by eye before citing any figure other than the 36%, 33% and the media split. |

**Where it lands.** Add the 36% figure and one example to "Treat manipulation detectors as weak evidence".

---

### 4. Five lessons from the Nepal floods (239042)

- Landing: <https://library.witness.org/product/five-lessons-from-the-nepal-floods-as-ai-worsens-audio-visual-truth-in-climate-disasters/>
- Library date 2026-09-21. PDF created 22 September 2026.
- Format: report, 18 PDF pages laid out as spreads (printed pages run to 33). Examples: PDF p. 8 ≈ printed 15–16; p. 10 = 19–20; p. 11 = 21–22; p. 13 = 24–25; p. 17 = 32–33. Cite PDF pages.
- PDF: <https://librarywebfiles.s3.us-west-2.amazonaws.com/Training+Materials/Training+PDFs/TTO/ENGLessons_NepalFlood09222026.pdf>
- Licence: not stated.

**Summary.** A case report on AI-generated and miscontextualised footage after a glacial collapse on the Nepal–Tibet border on 26 August. It compares two kinds of detection, tests the AI makers' own detectors, and shows real footage being wrongly doubted.

**Relevance: high.** It has the best new worked case in the slice and a tool category the guide does not mention.

| # | Teaching or fact | Page | Mark |
|---|---|---|---|
| 1 | Two kinds of detection exist. Post-hoc detection analyses the file and returns a probability. Provenance-based detection reads a watermark, fingerprint or content credential attached when the file was made. | PDF p. 4 | NEW distinction |
| 2 | AI fakes are recycled between disasters. An "elephant rescue" clip had appeared in posts about the Philippines in early August and about floods in Assam. A "dam collapse" video was traced to copies from May. | PDF p. 6 | OVERLAP: "Separate a borrowed image from the claim it illustrates". NEW point that AI fakes are reused like real footage. |
| 3 | The visible faults were failures of physics, not faces: vehicles dissolving into water, buildings melting, road signs dragged along, an elephant's skin wrinkled in patches. | PDF p. 8 | OVERLAP: "Test authenticity: earliest copy, then physical consistency". Good examples for non-face content. |
| 4 | Cropping an image can change a detector's verdict. For one compilation of three "CCTV" clips, one tool returned over 89%, 54.9% and no result for the three clips, and another tool returned over 99%. | PDF p. 8 | NEW evidence for "Treat manipulation detectors as weak evidence". |
| 5 | Run suspected AI media through the detectors published by the model makers. Google's SynthID detector confirmed the most viral fake. OpenAI's tool read Google's SynthID watermark on fake before-and-after images of Timure. Meta's detector flagged the dam and elephant clips. | PDF p. 10 | NEW |
| 6 | In a test by WITNESS and Indicator, 7 of 13 AI providers had no public detector. Most detectors recognise only their own company's output, and several were defeated by a crop or by a photo of a screen. | PDF p. 10 | NEW |
| 7 | A maker's detector that returns nothing shows only that one company's mark is absent. Open-source models add no mark. Platforms use different label wording (Meta, YouTube and X each have their own). | PDF p. 11 | NEW for watermark detectors. OVERLAP in principle with "Read content credentials as a file's history, not as proof". |
| 8 | Real security-camera footage of the Gyirong border post was doubted because its colours shifted mid-clip. Snopes traced the logo to Annapurna Post, which published it on 26 August, and drone footage confirmed the destruction. BBC Verify's Shayan Sardarizadeh geolocated the camera position, matched it to satellite imagery and found corroborating footage. The colour shift came from capturing the clip out of playback software. | PDF p. 13 | NEW. Candidate worked case. |
| 9 | In a fake CCTV clip, the on-screen timestamp stayed fixed while the scene and camera angle changed. | PDF p. 13 | NEW tell |
| 10 | Footage shared as the glacial flood was traced by Nepal Fact Check to the Columbia Glacier in Alaska. | PDF p. 13 | OVERLAP: "Separate a borrowed image from the claim it illustrates". |
| 11 | Environmental events leave physical evidence (satellite imagery, seismic records, river gauges). Run detection and open source verification side by side instead of waiting for a detector verdict. | PDF p. 13 | NEW emphasis; OVERLAP with "Treat online material as one piece of the puzzle". |
| 12 | Labelling AI content keeps it available as documentation; removal destroys the record. | PDF p. 15 | Policy point. Not guide content. |

Background facts stated on PDF p. 3: more than 1,380 killed and more than 5,100 missing in Nepal; AI videos blamed a Chinese-built dam or a missile strike; California's AI Transparency Act and Article 50 of the EU AI Act, both applying from 2 August, require providers to offer a public detection tool.

**Where NEW teachings land.** Images & video: a new technique, "Try the AI maker's own detector, and read silence as nothing" (items 1, 5, 6, 7), plus a dated tool note for SynthID and similar detectors (2026, unverified). Items 8–9 make a worked case for Images & video or Verification, with *Techniques used* naming "Expect real footage to be called fake; show your working" and "Find the first uploader, not the aggregator".

---

### 5. Evaluating digital open source imagery: A guide for judges and fact-finders (238008)

- Landing: <https://library.witness.org/product/assessing-digital-open-source-imagery-a-guide-for-judges-and-fact-finders/>
- Library date 2025-05-30. Document dated 2024 ("© The Authors, 2024"). It asks to be cited via www.trueproject.co.uk/osguide.
- Format: guide, 34 pp. Printed page = PDF page.
- PDF: <https://librarywebfiles.s3.us-west-2.amazonaws.com/Training+Materials/A+guide+for+judges+and+fact-finders/EN+-+A+Guide+for+Judges+and+Fact-Finders+.pdf>
- Licence: all rights reserved. Paraphrase only.
- Authorship: 13 authors, including Alexa Koenig, Lindsay Freeman, Yvonne McDermott Rees, Daragh Murray and Raquel Vazquez Llorente (WITNESS). It came out of a workshop at the Hertie School on 29–30 June 2022. **It is not a WITNESS publication, so it needs the user's approval as a source.**

**Summary.** Explains to judges how open source imagery is verified, what can go wrong, and what a sound investigator's report should contain. It says it builds on the Berkeley Protocol (p. 8) and I found nothing in it that conflicts with the Protocol.

**Relevance: high.** It states what the end reader of an investigation will test, with dated examples.

| # | Teaching | Page | Mark |
|---|---|---|---|
| 1 | Verification is a matter of fitting corroborating pieces together and ruling out other explanations. | p. 10 | OVERLAP: "Treat online material as one piece of the puzzle". |
| 2 | Five ways content is not what it claims: misattributed (a 2019 video shown by ABC as Turkish attacks in Syria was a Kentucky gun range), crudely edited (the slowed Pelosi video), metadata changed (by platforms automatically or by hand), staged ("Syrian Hero Boy", filmed in Malta), or AI-generated (the 2022 Zelensky video). | pp. 12–13 | OVERLAP in substance. The five-part list is a useful frame for the Verification chapter. |
| 3 | Do not rely on detectors alone. Knowing when content was created tells you which generation tools existed then. | p. 14 | First part OVERLAP. Second part NEW. |
| 4 | Fake or edited content can still be evidence, for example of a date, of propaganda or of intent. Keep it. | p. 14 | NEW |
| 5 | A court will ask whether the investigator followed the Protocol, was open about biases and limits, tested other hypotheses, stayed within their expertise, consulted subject and context experts, and checked translations. | pp. 14–15 | NEW as a checklist. Extends "Show your methods and authors if a report may go to court". |
| 6 | Metadata varies with the device and the viewer. Timestamps depend on the device's default time zone, GPS on coverage, and altitude is derived. Different viewers show different values: for a Lekki Tollgate video analysed by the Essex Digital Verification Unit, Microsoft File Explorer showed 30 November 2021, 6:32 pm (the download date), while InVID showed 26 October 2020, 13:51 (the recording). | p. 16 | NEW concrete example. Extends "Check an image fully, including its metadata" and "Check the file's details before searching the image". |
| 7 | Surveillance camera clocks are set by hand and may be wrong. Some metadata is added at upload. | p. 17 | NEW (minor) |
| 8 | Controlled-capture apps hash the file at capture. Do not assume their metadata is sound, and do not treat content without it as unreliable. | pp. 17–18 | OVERLAP: "Read content credentials as a file's history, not as proof". |
| 9 | Investigators add their own metadata and hash at collection. Invisible watermarks exist. | p. 18 | OVERLAP: "Hash each file…"; watermark mention NEW (minor). |
| 10 | A source can play four roles: creator, uploader, sharer, or compiler and editor. Say which one applies. | p. 19 | NEW framing. Extends "Find the first uploader, not the aggregator". |
| 11 | A platform's "verified" badge verifies the account holder, not the content. | p. 19 | NEW |
| 12 | Judge anonymous accounts by their record and behaviour (example: Raqqa is Being Slaughtered Silently). An unidentified source is not the same as an unreliable one, and a source seen only once can be credible (the 2018 Cameroon execution video; soldiers were convicted). | pp. 19–20 | NEW nuance for "Find the first uploader, not the aggregator". |
| 13 | A geolocation report should show the specific features that were matched. | p. 20 | OVERLAP: geolocation chapter; "Grade your confidence and keep records". |
| 14 | Reverse image search covers a small share of the web and none of the deep or dark web. Re-running it later, for example at trial, can give new results. Synthetic media may skew results. | p. 21 | NEW detail. Extends "Log how you searched, and rerun the decisive queries". |
| 15 | Geolocation methods and limits: annotated matches, Street View, satellite imagery, terrain mapping (Mahbere Dego); low-resolution imagery of Gaza, blanked areas of Xinjiang on Baidu, indoor scenes. | pp. 22–25 | OVERLAP: geolocation chapter. |
| 16 | If geolocation fails, the report should say why. | p. 26 | OVERLAP: "Treat 'not found' as weak evidence and show your work". |
| 17 | An upload stamp shows when content was uploaded, in the platform's time zone, not when it was made. | p. 26 | OVERLAP: "Convert upload times to the time where the event happened". |
| 18 | A photo said to show Papadopoulos in London was shown to be four years old from a poster on a lamp post. | p. 27 | OVERLAP: "Date a photo from things that change". Usable example. |
| 19 | Shadow analysis gives a time window, not an exact time. | p. 27 | OVERLAP: "Work out date and time from shadows; expect two answers". |
| 20 | Weather records can corroborate a date, but AI tools can now alter the weather in an image. | p. 28 | NEW (minor caution) |
| 21 | Google Earth historical imagery usually narrows a date only to within a few months. | p. 29 | OVERLAP: "Use dated imagery to find when something changed". |

**Where NEW teachings land.** Sensemaking: extend "Show your methods and authors if a report may go to court" with item 5. Verification: extend "Find the first uploader, not the aggregator" with items 10–12. Images & video: extend "Check the file's details before searching the image" with item 6.

---

### 6. Community-based Approaches to Verification (237625)

- Landing: <https://library.witness.org/product/community-based-approaches-to-verification/>
- Library date 2025-01-10. Title in the PDF: "A Community-Based Approach to Visual Verification to Fortify the Truth", Version 1.1, 2025 (PDF created 1 April 2025). By WITNESS Africa.
- Format: guide, 126 PDF pp. Printed page = PDF page − 3 up to about PDF p. 66, and PDF page − 6 from PDF p. 74 on (for example PDF p. 75 = printed 69; p. 87 = 81; p. 120 = 114). Pages below are PDF pages.
- PDF: <https://librarywebfiles.s3.us-west-2.amazonaws.com/Training+Materials/Training+PDFs/Community-based+Approaches+to+Verification/EN_CommunityBasedVisualVerification_V1_1.pdf>
- Licence: CC BY-NC 4.0 (PDF p. 126).

**Summary.** A full verification workflow for community groups, in six stages: source assessment, content assessment, geolocation, chronolocation, archiving and distribution. The second half is step-by-step tool tutorials (EXIF, reverse image search, SunCalc, Street View, Google Earth Pro, EO Browser).

**Relevance: high.** Most of it overlaps the guide, but it has several concrete details and African examples the guide lacks.

| # | Teaching | PDF page | Mark |
|---|---|---|---|
| 1 | Decide the purpose (advocacy, journalism, litigation, memory, countering disinformation) and scope first. Assess risk before, during and after. | p. 11 | OVERLAP: "Collect only what the question needs"; "List everyone your work could put at risk". |
| 2 | Build the team from trusted community members with different backgrounds, and let anyone withdraw at any time. | p. 12 | NEW (community angle; low priority) |
| 3 | Clear cookies and use a VPN (noting VPNs are illegal in some countries). Recommends a "passive research account" (sock puppet). | p. 14 | CONFLICT (partial). It gives no terms-of-service caveat. The Protocol's caveat, already in "Weigh a research identity against the rules and honesty", governs. |
| 4 | Keep the VPN country the same across sessions so you can tell how location shapes your results. | p. 15 | NEW (minor) |
| 5 | Keep working copies, preservation copies and one or two backups on different media, one in a different place. | p. 15 | OVERLAP: "Keep one untouched original and work only on copies". |
| 6 | Search in the words an eyewitness would use ("I saw", "I went") and with place names in the local language (advice credited to Nick Waters). | p. 19 | OVERLAP (partial): "Gather every video of an event, starting with livestreams". The first-person phrasing is a citable detail. |
| 7 | List the platforms used locally in a spreadsheet. Content moves between platforms (for example X to TikTok) and loses context. Collect the same footage from each platform, because versions differ in length and in the clues they keep. | pp. 22–23 | NEW. Pairs with entry 1, item 7. |
| 8 | Before contacting a source, answer seven questions: is contact really needed; is the person in an at-risk group (children, people with disabilities, survivors of torture or sexual violence, insider witnesses); is the information available elsewhere; do you have the time and resources; what are the threats; can you get informed consent, given that you could be subpoenaed and so cannot promise confidentiality; can you interview in a trauma-informed way. Drawn from the PILPG Handbook (2016). | pp. 25–26 | NEW checklist. Extends "List everyone your work could put at risk". |
| 9 | Check content credentials with the Content Authenticity Initiative's Verify tool. No icon does not mean no credentials, and credentials do not establish truth. | pp. 28–30, 75 | OVERLAP: "Read content credentials as a file's history, not as proof". The Verify tool is a possible tool note (2025, unverified). |
| 10 | Download from the original upload in its native format and quality. Failing that, use a widely adopted format at the best quality. Name the folder `yyyy-mm-dd_AccountName_IncidentDescription`. Do not change the format, file names or directory structure. Decide which related items to save (screenshot, HTML, JSON). | p. 32 | OVERLAP: "Capture everything you would need to prove what you saw". Folder naming pattern is NEW. |
| 11 | In indoor footage look at poles, wall colour, frames and lighting. Signs of editing: abrupt cuts, mismatched lighting, changes in audio. | pp. 36–38 | OVERLAP: "Test authenticity: earliest copy, then physical consistency". |
| 12 | Nation (Kenya) located a July 2023 police brutality video from a shop sign, "HELMART CHEMIST", on Kibos Road, Kisumu. A short shadow put it near midday. | p. 37 | NEW example. Possible short worked case. |
| 13 | Images shared in October 2023 as Palestinians faking child injuries were 2016 White Helmets photos from Aleppo. | p. 39 | OVERLAP: "Separate a borrowed image from the claim it illustrates". |
| 14 | A real broadcaster's watermark (for example Al Jazeera's) proves nothing about date or place, because old footage is reshared (Hayder Hamoz, INSM). | p. 43 | NEW |
| 15 | Geolocation: list text clues first, split the image into foreground and background, sketch a bird's-eye view, work out orientation. Example: a vehicle on the Kharkiv–Tsyrkuny road, 10 May 2022. | pp. 46–50 | OVERLAP: "Sketch the scene as it would look from above"; "Work out which way the camera faced, then extend a line". |
| 16 | In the Northern Hemisphere shadows never point south; they point north-west in the morning and north-east in the afternoon. | pp. 53, 55 | NEW rule of thumb, but only true outside the tropics. In the tropics the sun passes north of overhead for part of the year. The guide's "Work out date and time from shadows; expect two answers" is the safer statement; add the rule only with that limit. |
| 17 | Archiving steps: acquire, organise, store, catalogue, preserve, share. Organise only by provenance (date or source). Define the ID system and catalogue columns before you start. | pp. 59–62 | OVERLAP: "Describe each saved item so others can use it later". "By provenance only" is a NEW detail. |
| 18 | You do not have to publish. Formats for sharing: an investigative timeline (Amnesty and CNN on Lekki Tollgate) or a chronological photobook. | pp. 64–66 | NEW (low priority) |
| 19 | In Windows file Properties, "Date taken" is the capture date and "Created" is the date the file arrived on your machine. | p. 70 | NEW. Same point as the judges guide, p. 16. |
| 20 | No widely available reverse video search exists; search key frames. | p. 76 | OVERLAP: "Run the same image through several engines". |
| 21 | In TinEye, sort by Oldest. "First found" is the crawl date, not the publication date. | p. 86 | NEW detail |
| 22 | "Always start with Yandex"; calls Yandex by far the best engine. | p. 87 | CONFLICT (mild) with "Run the same image through several engines". Engine rankings change; treat as a dated opinion (2025) and keep the guide's advice. |
| 23 | SunCalc: measure the shadow-to-height ratio with eleif.net/photomeasure; the SunCalc URL can be edited directly to set place, date, time and object height. | pp. 88–95 | OVERLAP: "Get the time from shadow length divided by object height". URL editing and the measuring tool are NEW tool details. |
| 24 | Street View "see more dates" and Google Earth Pro historical imagery, worked on a billboard at Lekki's Admiralty roundabout: together they showed it was removed between January and July 2021. Google Earth Pro shows dates as month/day/year. | pp. 96–106 | OVERLAP: "Use dated imagery to find when something changed". |
| 25 | EO Browser compare view (Odeceixe fire, August 2023). | pp. 107–113 | OVERLAP |
| 26 | Free AI detectors are unreliable and closed. Company classifiers recognise only their own models. | pp. 120–121 | OVERLAP: "Treat manipulation detectors as weak evidence". |

**Where NEW teachings land.** Item 8: Working safely & ethically, extend "List everyone your work could put at risk". Items 19 and 21: Images & video, "Check the file's details before searching the image" and "Run the same image through several engines". Item 14: Verification, "Separate a borrowed image from the claim it illustrates".

---

### 7. Video as Evidence: Verifying Eyewitness Video (1324)

- Landing: <https://library.witness.org/product/video-as-evidence-verifying-eyewitness-video/>
- Library date 2015-12-11. PDF v2.0, November 2015.
- Format: guide section, 5 pp. Printed page = PDF page.
- PDF: <https://s3-us-west-2.amazonaws.com/librarywebfiles/Training+Materials/Training+PDFs/Video+as+Evidence+Guides/English/VaE_VerifyingEyewitnessVideo_v2_0.pdf>
- Licence: not stated.

**Summary.** Four steps for verifying eyewitness video: preserve it, find the original upload, establish where, establish when. The tools it names are dated (YouTube DataViewer, Geofeedia, Panoramio, a US Naval Observatory almanac).

**Relevance: medium.** Almost all overlap; a few nuances.

| # | Teaching | Page | Mark |
|---|---|---|---|
| 1 | Edited compilations are harder to verify; find the unedited footage. Complete verification is rarely possible, and some authentic videos cannot be verified. | p. 1 | OVERLAP: "Grade your confidence and keep records". |
| 2 | Preserve the video first, document the verification process, and archive that record with the file. | p. 2 | OVERLAP: "Archive a post when you first see it"; "Keep every version and log each processing step". |
| 3 | A video may have been removed for the filmer's safety. Consider that before recirculating a saved copy. | p. 2 | NEW nuance. Extends "List everyone your work could put at risk". |
| 4 | Find the original upload by reverse searching the thumbnail and reading the uploader's history; ask the uploader for the original file. | p. 2 | OVERLAP: "Find the first uploader, not the aggregator". |
| 5 | Examples of recycled footage: a California "fireball" filmed months earlier near Washington DC; a Venezuelan police abuse video that had circulated as Colombian and later as Mexican. | p. 3 | OVERLAP examples. |
| 6 | A filmer saying the date, time and place, or holding up a newspaper, helps but can be faked. Corroborate with weather and independent reports. | p. 4 | NEW in part (see "filming for verification" in entry 12). |
| 7 | Low-quality or low-light video hides edits. Staged videos exist (eagle snatching a baby; Syrian hero boy). | p. 4 | NEW (minor) / OVERLAP |

---

### 8. Video as Evidence: Ethical Guidelines (1163)

- Landing: <https://library.witness.org/product/video-as-evidence-ethical-guidelines/>
- Library date 2015-09-22. PDF v1.2, February 2016.
- Format: guide, 26 pp. Printed page = PDF page.
- PDF: <https://s3-us-west-2.amazonaws.com/librarywebfiles/Training+Materials/Training+PDFs/Video+as+Evidence+Guides/English/VaE_Ethical+Guidelines_v1_2_11Feb2016.pdf>
- Licence: not stated.

**Summary.** Ethics of using eyewitness footage you did not film: consent, anonymising, perpetrator-made video, contacting sources, unverified footage, crediting, honest curation and graphic content. It ends with a checklist (p. 26).

**Relevance: high** for the "Working safely & ethically" chapter.

| # | Teaching | Page | Mark |
|---|---|---|---|
| 1 | Separate curation from preservation: blur the copy you publish and keep the archived original intact. | p. 2 | OVERLAP: "Keep one untouched original and work only on copies"; "Show only what the finding needs, and record hard decisions". |
| 2 | Four-step assessment before sharing: look for signs of consent (public or private setting, awareness of the camera, vulnerable people); ask who the footage was meant for, since consent does not carry over to new uses; assess risks with someone who knows local norms; weigh public interest against risk, dignity and the rights of the accused. | pp. 4–6 | OVERLAP: "Ask for consent before you republish footage of people". Adds a clear structure worth citing. |
| 3 | Harm can reach people who are not on camera, and alleged perpetrators have a right to a fair trial. | p. 4 | NEW detail for "List everyone your work could put at risk". |
| 4 | Write your organisation's standards before a crisis, not during one. | p. 6 | NEW |
| 5 | Anonymising checklist: blur faces so they cannot be reconstructed; alter voices; hide clothing, tattoos, number plates and addresses; remove metadata; protect bystanders; remember that reposting can expose the original account holder. | p. 7 | NEW detail. Extends "Show only what the finding needs, and record hard decisions". |
| 6 | For perpetrator-made video, ask what the filmer intended (to frighten, dehumanise, recruit, or as part of the abuse). Consider reporting on it without linking. In Malaysia in 2005 a survivor recognised herself in detainee footage shown on television. | p. 9 | NEW. Candidate technique. |
| 7 | Content that can be retrieved was not necessarily meant to be public. If in doubt, show aggregated data (from the ICRC Professional Standards). | p. 10 | OVERLAP: "Collect only what the question needs". |
| 8 | The uploader is not always the filmer. Protect the metadata of anonymous sources. | p. 11 | OVERLAP: "Find the first uploader, not the aggregator"; "Check what your own files reveal before you share them". |
| 9 | Never ask non-professionals to gather footage in danger. Sometimes do not contact a source at all: a message "from the BBC" to an uploader in Iran raises that person's profile (Tow Center, on BBC Persian). | p. 12 | OVERLAP: "List everyone your work could put at risk". Citable example. |
| 10 | Unverified footage: three questions to ask before using it. If you use it, say what you know and what you do not. | pp. 13–14 | Tension with the Protocol's accuracy principle. Resolved by the guide's "Grade your confidence and keep records": label it "could not verify". |
| 11 | Credit the source by name where safe; never credit "the Internet" or "YouTube". | p. 15 | OVERLAP: "Grade your confidence and keep records". |
| 12 | The New York Times's "Watching Syria's War" published each video with "What We Know" and "What We Don't Know". | p. 16 | NEW reporting format. |
| 13 | A 2014 Gaza wedding rocket video was placed in Holon by NBC and in Ashdod by the Israeli military, with an unexplained credit. | p. 17 | NEW example (crediting and location errors). |
| 14 | Compilations can mislead by juxtaposition. An Al Arabiya compilation on Camp Ashraf in 2013 included a clip from two and a half years earlier. Check the date and place of every clip. | pp. 18–19 | NEW. Candidate technique or short case. |
| 15 | Warn before graphic content and link to it instead of embedding it. | pp. 20–21 | NEW (minor). Related to "Reduce the impact of graphic material". |

**Where NEW teachings land.** Working safely & ethically: new technique "Report on perpetrator-made footage without spreading it" (item 6); extend "Show only what the finding needs, and record hard decisions" (item 5). Verification: new technique "Check every clip in a compilation separately" (item 14); add the "what we know / what we don't know" format to "Grade your confidence and keep records" (item 12).

---

### 9. DatNav: Guide to Navigating Digital Data in Human Rights Research (1738)

- Landing: <https://library.witness.org/product/datnav-guide-to-navigating-digital-data-in-human-rights-research/>
- Library date 2016-08-24. First published June 2016.
- Format: guide, 88 pp. Printed page = PDF page. The landing page's tags indicate Arabic and Spanish versions exist.
- PDF: <https://s3-us-west-2.amazonaws.com/librarywebfiles/Training+Materials/Training+PDFs/WITNESS+Tip+Sheets/English/DatNav+Guide.pdf>
- Licence: CC BY-SA 4.0 (p. 4).
- Authorship: Amnesty International, Benetech and The Engine Room, with WITNESS contributors. **Not a WITNESS publication; needs the user's approval as a source.**

**Summary.** A 2016 primer for human-rights researchers on using digital data: metadata, verification, court use, preservation, security, choosing software, and secondary trauma.

**Relevance: medium.** Dated, and partly superseded by the Protocol, but it has a few specific checks the guide lacks.

| # | Teaching | Page | Mark |
|---|---|---|---|
| 1 | Remove metadata from copies you share, try more than one tool, and check the result. Asking a source to send images can expose them through EXIF. | pp. 22–23 | OVERLAP: "Check what your own files reveal before you share them". |
| 2 | Five questions: how did you get it, who made it, where, when, why. The burden of verification rises from self-created content to content from an unknown source. | pp. 24–25 | OVERLAP |
| 3 | A photo of a photo carries the second camera's EXIF, not the original's. | p. 27 | NEW. (The same page says every photo has EXIF, which is wrong; do not repeat that.) |
| 4 | Ask a contributor which device they used; a mismatch with the EXIF is a warning sign. EXIF time has no time zone. Pixel dimensions are usually multiples of eight, so odd values suggest cropping, and the pixel count should match the device. | pp. 28–29 | NEW. Extends "Check the file's details before searching the image". The multiples-of-eight rule is from 2016; test before presenting as current. |
| 5 | Reverse search tells you when an image was indexed, not when it was taken. Use two engines and sort by oldest. | p. 30 | OVERLAP: "Run the same image through several engines". |
| 6 | An execution video shared in June 2014 as from the Central African Republic was from Nigeria (Amnesty). | p. 32 | OVERLAP example. |
| 7 | For court, the fewer hands between the original and you, the shorter the chain of custody. Advises "minimal" changes to the file. | pp. 36–37 | CONFLICT (mild). The Protocol and the guide say keep one untouched original and work only on copies; follow that. |
| 8 | Collected material can be reached by subpoena or discovery. | pp. 36–37 | NEW. See entry 11. |
| 9 | The Syria Justice and Accountability Centre estimated that perhaps up to 90% of more than a million items it held were unlikely to be accepted in court, though still useful for transitional justice. | p. 37 | NEW fact (2016; cite as an estimate). |
| 10 | YouTube removed more than 5,700 videos on government requests in January–June 2015. Scraping breaks terms of service. Download tools can carry malware. | pp. 48–49 | OVERLAP: "Save a copy before the page disappears"; "Know what your tools reveal, and use material lawfully". |
| 11 | Advises renaming saved files in sequence (00001.AVI). | p. 49 | CONFLICT with the Protocol, the guide and entry 6 item 10: keep original names and formats and log any change. Follow the Protocol. |
| 12 | Live streams must be captured while they are broadcast. | p. 50 | OVERLAP (see entry 10 for the fuller version). |
| 13 | Plan the catalogue before collecting, including retention and disposal. | pp. 51–53 | OVERLAP: "Describe each saved item so others can use it later". Disposal planning is a NEW detail. |
| 14 | Seven questions before adopting a piece of software. | pp. 65–68 | NEW (low priority). Relates to "Know what your tools reveal, and use material lawfully". |
| 15 | Secondary trauma: 82% of researchers surveyed saw distressing imagery several times a month (Eyewitness Media Hub). Triggers include surprise, repeated exposure, personal connection, audio and guilt. Eleven mitigation steps. | pp. 69–71 | OVERLAP: "Reduce the impact of graphic material"; "Know the warning signs of vicarious trauma, and act on them". The statistic is NEW. |

---

### 10. Downloading Livestreams and Other Videos from Social Media (2878)

- Landing: <https://library.witness.org/product/downloading-videos/>
- Library date 2021-10-27. The PDF is a print of a 2021 WITNESS blog post by Yvonne Ng, written during the Myanmar coup.
- Format: how-to, 14 pp.
- PDF: <https://librarywebfiles.s3.us-west-2.amazonaws.com/Training+Materials/Internet+Shutdowns/%5BNEW%5D+Documenting+during+Internet+shutdown+EN/%5BNEW%5D+Downloading+Livestreams+and+Other+Videos+from+Social+Media+-+WITNESS+Blog.pdf>
- Licence: not stated.

**Summary.** How people outside a crisis can preserve livestreams and social video for those inside it: when streams can be downloaded, how to screen-record with sound, how long each platform keeps a stream, and which download tools to use.

**Relevance: medium to high.** The guide says to look for livestreams but not how to capture one.

| # | Teaching | Page | Mark |
|---|---|---|---|
| 1 | People far from the event can preserve a stream when the streamer cannot. | p. 3 | NEW (minor) |
| 2 | Most livestreams can only be downloaded after the broadcast ends. If the stream may not be saved, screen-record it while it runs. | p. 5 | NEW. Under the Protocol a screen recording is a fallback, not a native-format capture: record that it is a screen capture and what it changed. |
| 3 | A screen recording also captures viewers' comments and names, which is a risk to them. | p. 5 | NEW |
| 4 | In OBS, add the stream as a browser source and tick "Control audio via OBS" to record the sound directly. | p. 6 | NEW tool detail (2021, unverified) |
| 5 | Android records internal audio only from Android 10. Turn off notifications before recording. | p. 7 | NEW tool detail (2021, unverified) |
| 6 | Retention as of 2021: Facebook and Twitter kept streams; YouTube kept them but they could be unlisted; Instagram kept them 30 days in a private Live Archive; Twitch kept them only if video-on-demand was on, for 14–60 days. Ask the streamer to turn saving on. | p. 8 | NEW tool note (date it 2021; unverified) |
| 7 | Tools named: 4K Video Downloader, Tweetdeck, YouTube-DL, Frost for Facebook, NewPipe. | pp. 9–11 | Dated tool list. |
| 8 | Downloaders do not save comments or the description. Use Webrecorder to capture the page as a WARC. | p. 11 | OVERLAP: "Match the archiving tool to the job". |
| 9 | Browser-based download sites carry a malware risk. | p. 14 | OVERLAP: "Know what your tools reveal, and use material lawfully". |

**Where NEW teachings land.** Collecting & preserving: new technique "Capture a livestream while it is live" (items 2, 3, 6), linked from "Gather every video of an event, starting with livestreams", plus a dated tool note for platform retention.

---

### 11. Should I Collect and Archive These Videos? (2556)

- Landing: <https://library.witness.org/product/should-i-collect-and-archive-these-videos/>
- Library date 2020-11-04. PDF is v2.0, updated 2022, written for the USA.
- Format: decision tree, 5 pp.
- PDF: <https://librarywebfiles.s3.us-west-2.amazonaws.com/Training+Materials/Training+PDFs/WITNESS+Tip+Sheets/English/ShouldICollectArchiveVideos_DecisionTree_USA_V2.pdf>
- Licence: not stated.

**Summary.** Seven yes-or-no questions to answer before building a collection of other people's videos, with advice on what to do when an answer is no.

**Relevance: medium to high.** The guide's preservation chapter assumes you should collect; this asks whether you should.

| # | Teaching | Page | Mark |
|---|---|---|---|
| 1 | Before collecting, check: a clear reason; enough resources; whether you are the right party ethically; current informed consent from the creators; that you are not creating new risks (for example by saving a video someone deleted to protect themselves); who will have access; and a plan to sustain the collection or destroy it on purpose. | pp. 1–3 | NEW as a checklist. Partial OVERLAP with "Collect only what the question needs". |
| 2 | A confidentiality promise gives no legal protection against a subpoena (the Belfast Project case). | p. 2 | NEW |
| 3 | If the harms cannot be addressed, do not go ahead. Keep consent under review and give people a way to ask for removal. | p. 4 | NEW |

**Conflict to note.** This sits in tension with "Archive whole sources, and decide what matters later" and with the Protocol's advice to preserve at once because content disappears. The Protocol resolves it through its data-minimisation and security-planning principles: preserve what the investigation's purpose needs, restrict access, and plan retention and deletion.

**Where it lands.** Collecting & preserving: new technique "Decide whether you should collect at all", cross-linked to "Collect only what the question needs".

---

### 12. Filming Tips for Documenting the Philippine Elections in the Age of AI (237936)

- Landing: <https://library.witness.org/product/philippine-elections-in-the-age-of-ai/>
- Library date 2025-04-29. PDF v1.1, 28 April 2025.
- Format: tip sheet, 2 pp.
- PDF: <https://librarywebfiles.s3.us-west-2.amazonaws.com/Training+Materials/Training+PDFs/WITNESS+Tip+Sheets/English/Asia-Pacific/EN_FilimingElectionsPhilippines_202504.pdf>
- Licence: CC BY-NC-SA 4.0.

**Summary.** Tells people filming elections how to make footage that others can verify and that is hard to dismiss as AI.

**Relevance: medium to high.** The guide says nothing on what filmers should capture, and investigators often brief filmers.

| # | Teaching | Page | Mark |
|---|---|---|---|
| 1 | If it is safe, say your name or pseudonym, the date, time and place to the camera. | p. 1 | NEW |
| 2 | Film landmarks and street signs. Take wide and mid shots, show hands, film from several angles, and capture ambient sound and weather. These make footage easier to verify and harder to fake. | p. 1 | NEW |
| 3 | Use a capture app that records verifiable metadata (Tella or ProofMode). | p. 1 | NEW tool mention. Relates to "Read content credentials as a file's history, not as proof". |
| 4 | Keep the original files. Do not livestream your location. | p. 2 | OVERLAP: "Keep one untouched original…"; opsec techniques. |
| 5 | Removing background noise (for example with a vocal-remover tool) can change what a detector says. Keep the unprocessed audio. | p. 2 | NEW |

**Where it lands.** Images & video or Collecting & preserving: new technique "Tell filmers what to capture so footage can be verified", with support from entries 7 (p. 4), 13 (p. 1) and 19 (PDF p. 14).

---

### 13. Real or Rumor: How to Verify Online Reports of ICE Raids (2334)

- Landing: <https://library.witness.org/product/verify-ice-raids/>
- Library date 2019-08-16. PDF v1.1, 21 February 2020. With United We Dream.
- Format: tip sheet, 2 pp. Image-only PDF; read from rendered pages.
- PDF: <https://librarywebfiles.s3-us-west-2.amazonaws.com/Training+Materials/Training+PDFs/WITNESS+Tip+Sheets/English/RealOrRumor_VerifyRaids__v1_1_20200221.pdf>
- Licence: not stated.

**Summary.** Tips for US communities on filming immigration enforcement and checking raid reports before sharing them.

**Relevance: low to medium.**

- p. 1: Film the agents, not the people targeted. Capture uniforms, badge numbers, logos, vehicles, number plates and street signs, and say the date and time aloud. NEW; supports the filming technique proposed in entry 12.
- p. 1: Check your own reaction and biases; reverse search the first frame. OVERLAP.
- p. 2: Share the original post, not a screenshot, so others can trace it. Label reports you have verified. NEW (minor); related to "Find the first uploader, not the aggregator".

---

### 14. Visual Verification Tips (COVID-19) (2407)

- Landing: <https://library.witness.org/product/visual-verification-tips/>
- Library date 2020-05-06. PDF dated 28 April 2020. 1 p.
- PDF: <https://librarywebfiles.s3-us-west-2.amazonaws.com/Training+Materials/COVID19/VerifyingVisualDisinformation_20200428.pdf>
- Licence: not stated.

**Summary.** One page: pause, check the source, look for other coverage, scan the background, run a reverse search.

**Relevance: low.** All OVERLAP. One small extra: for content received in a chat app, ask the sender where it came from.

---

### 15. Visual Verification Tips: Mis/Disinformation in Africa (2920)

- Landing: <https://library.witness.org/product/visual-verification-tips-mis-disinformation-in-africa/>
- Library date 2021-11-22. PDF v1.1. 1 p.
- PDF: <https://librarywebfiles.s3.us-west-2.amazonaws.com/Training+Materials/Training+PDFs/WITNESS+Tip+Sheets/English/resize_VisualVerificationTips_v1.1_Africa_20211122.pdf>
- Licence: not stated.

**Summary.** An African adaptation of entry 14, adding language and number plates as clues.

**Relevance: low.** All OVERLAP.

---

### 16. Provenance and Authenticity Infrastructure That Works for All (236491)

- Landing: <https://library.witness.org/product/provenance-and-authenticity-infrastructure-that-works-for-all/>
- Library date 2023-09-07. PDF dated October 2022; it describes C2PA version 1.0.
- Format: explainer, 18 pp. Printed page = PDF page − 1. Pages below are PDF pages.
- PDF: <https://librarywebfiles.s3.us-west-2.amazonaws.com/Training+Materials/Training+PDFs/TTO/Provenance+%26+Authenticity+Infrastructure+that+Works+for+All.pdf>
- Licence: not stated.

**Summary.** Explains how a C2PA manifest is built and validated, and sets out human-rights risks such as mandated identity and exclusion.

**Relevance: medium.** Mostly overlap, and the standard has moved on since version 1.0.

| # | Teaching | PDF page | Mark |
|---|---|---|---|
| 1 | A manifest is a set of assertions, a claim and a signature. It is bound to the file by a hash ("hard binding") and optionally by a fingerprint or watermark ("soft binding"). | p. 5 | NEW detail for "Read content credentials as a file's history, not as proof". |
| 2 | A valid manifest does not mean the content is true, and no manifest does not mean it is false. | p. 7 | OVERLAP |
| 3 | The signer chooses what goes into a manifest and can leave out earlier manifests. | p. 7 | NEW detail |
| 4 | A validator marks the file invalid if the signer cannot be verified or anything changed after signing. | p. 8 | OVERLAP |
| 5 | Risks: mandated identity, exclusion of people without compliant tools. | pp. 15–16 | See entry 17. |

---

### 17. C2PA Content Credentials and the Surveillance Risk (238945)

- Landing: <https://library.witness.org/product/c2pa-privacy/>
- Library date 2026-07-07. PDF dated 6 July 2026.
- Format: report, 38 PDF pp. Printed page = PDF page + 1. Pages below are PDF pages.
- PDF: <https://librarywebfiles.s3.us-west-2.amazonaws.com/Training+Materials/Training+PDFs/TTO/WITNESS_C2PA_REPORT_v4.pdf>
- Licence: CC BY 4.0.

**Summary.** Analyses how content credentials can expose the people who make or check media, with illustrative scenarios and a table of laws that push adoption.

**Relevance: medium to high** for operational security. The guide treats credentials only as something to read, not as something that can expose you.

| # | Teaching | PDF page | Mark |
|---|---|---|---|
| 1 | Credentials can expose a person in six ways: identity required to sign; personal details added by the user or by tool defaults, which then travel with the file; identity inferred from device IDs or certificate serial numbers; redacted details recovered through a watermark or fingerprint link to an earlier manifest; patterns across a body of work; and the act of checking, since a remote validator can log who checked what, from where and when. | pp. 11–12 | NEW |
| 2 | The specification has no consent or opt-out step. | pp. 11–12 | NEW (policy) |
| 3 | Scenarios, which the report presents as illustrations, not documented incidents: a niche documentation app's signature identifies the organisation that uses it (p. 24); a provenance chain fingerprints an anonymous journalist (p. 26); a default identity setting attaches a name (p. 28). | pp. 24–28 | NEW. If used, say they are hypothetical. |
| 4 | Stripping EXIF does not remove a content credential. | p. 28 | NEW |
| 5 | Laws listed as driving adoption: EU AI Act Article 50 (August 2026); California SB 942 and AB 853; China (September 2025); India (February 2026). | p. 9 | Context only. |

**Where it lands.** Working safely & ethically: extend "Check what your own files reveal before you share them" (items 1, 4) and "Know what your tools reveal, and use material lawfully" (verification requests can be logged).

---

### 18. Ticks or It Didn't Happen (236347)

- Landing: <https://library.witness.org/product/ticks-or-it-didnt-happen/>
- Library date 2023-08-04. Report dated December 2019.
- Format: report, 72 pp. Printed page = PDF page.
- PDF: <https://witness-lab.s3.us-west-2.amazonaws.com/Ticks+or+It+Didn't+Happen/Ticks_or_it_didn%E2%80%99t_happen_WITNESS.pdf>
- Licence: not stated.

**Summary.** Sets out 14 dilemmas raised by "verified-at-capture" tools such as ProofMode, eyeWitness, Tella and Amber. Mostly policy. Skimmed.

**Relevance: low to medium.**

| # | Teaching | Page | Mark |
|---|---|---|---|
| 1 | A trial in the Democratic Republic of the Congo used footage from the eyeWitness app. | p. 27 | NEW example |
| 2 | "It has no metadata" is already used to argue footage is fake. Lack of capture metadata proves nothing. | p. 28 | OVERLAP: "Read content credentials as a file's history, not as proof". |
| 3 | Authenticated capture can be tricked: photographing a print or a screen gets a fake image signed (the "analog hole"), GPS can be spoofed, and scenes can be staged. | p. 47 | NEW caution |
| 4 | Platforms compress uploads and strip metadata. | p. 48 | OVERLAP: "Check an image fully, including its metadata". |
| 5 | A camera sensor leaves a noise pattern (PRNU) that can link images to one device. This is a risk for anonymous filmers. | p. 48 | NEW (opsec) |

**Where it lands.** Item 3 extends "Read content credentials as a file's history, not as proof". Item 5 extends "Check what your own files reveal before you share them".

---

### 19. Truth Tellers Report – Africa (236288)

- Landing: <https://library.witness.org/product/https-www-mediafire-com-file_premium-yyqnj8ptnnof270-witness-truth-tellers-spread_-pdf-file/>
- Library date 2023-07-21. Report of a convening in Abuja, 14–15 September 2021; PDF dated November 2021.
- Format: report, 23 PDF pages laid out as spreads.
- PDF: <https://librarywebfiles.s3.us-west-2.amazonaws.com/Training+Materials/Training+PDFs/TTO/WITNESS-truth-tellers-spread_.pdf>
- Licence: not stated.

**Summary.** Notes from a meeting of African activists and journalists on documenting abuses and countering misinformation. Skimmed.

**Relevance: low.** One usable page: PDF p. 14 (printed p. 26) lists what to film so footage can be verified. Film who (officer numbers, badges, number plates), what and how, and where and when (clocks, newspapers, street signs, the sun and shadows), and record for as long as possible. NEW; supports the filming technique proposed in entry 12.

---

### 20. Fortifying Community Truth in the Age of Generative AI and Synthetic Media in Africa (236307)

- Landing: <https://library.witness.org/product/fortifying-community-truth-in-the-age-of-generative-ai-and-synthetic-media-in-africa/>
- Library date 2023-07-28. Report of a Nairobi workshop, 22–23 March 2023.
- Format: workshop report, 39 pp.
- PDF: <https://librarywebfiles.s3.us-west-2.amazonaws.com/Training+Materials/Training+PDFs/TTO/Public-Report_-Fortifying-Community-Truth-in-the-Age-of-Generative-AI-and-Synthetic-Media-in-Africa-1.pdf>
- Licence: not stated.

**Summary.** Participants' views on threats from synthetic media and what they want from platforms and toolmakers. Skimmed.

**Relevance: low.** Policy. It notes that real footage gets dismissed as fake (p. 4) and that crude edits remain the bigger problem (p. 8). Both OVERLAP "Expect real footage to be called fake; show your working".

---

### 21. Just Joking! Deepfakes, Satire and the Politics of Synthetic Media (236279)

- Landing: <https://library.witness.org/product/just-joking-report/>
- Library date 2023-07-28. PDF dated December 2021. WITNESS and MIT Co-Creation Studio (Henry Ajder and Joshua Glick).
- Format: report, 48 pp.
- PDF: <https://librarywebfiles.s3.us-west-2.amazonaws.com/Training+Materials/Training+PDFs/TTO/JustJoking.pdf>
- Licence: CC BY 4.0 (p. 4).

**Summary.** Reviews more than 70 cases of deepfake satire and where satire shades into deception. Skimmed.

**Relevance: low to none.** It relates only to "Check whether the source is satire or a spoof" and adds no method.

---

### 22. Embedding Human Rights in Technical Standards (238201)

- Landing: <https://library.witness.org/product/embedding-human-rights-in-technical-standards-insights-from-witnesss-participation-in-the-c2pa/>
- Library date 2025-08-01. Paper dated June 2025. 15 pp.
- PDF: <https://librarywebfiles.s3.us-west-2.amazonaws.com/Training+Materials/Training+PDFs/TTO/Version+1+-Human_Rights_in_Standards%E2%80%93UPDATED.pdf>
- Licence: not stated.

**Summary.** A policy paper on how civil society can take part in standards bodies. Skimmed.

**Relevance: none** for the guide.

---

### 23. Deepfakes and Synthetic Media (2201)

- Landing: <https://library.witness.org/product/deepfakes-and-synthetic-media/>
- Library date 2022-11-11. 5 pp.
- PDF: <https://library.witness.org/wp-content/uploads/sites/17/2023/08/Deepfakes-Archives-WITNESS-Blog-1.pdf>
- Licence: not stated.

**Summary.** A PDF print of the blog.witness.org "deepfakes" tag index: a list of post titles from 2019 to 2023.

**Relevance: none** as content. It is a pointer list. One of the listed posts, on the Myanmar deepfake panic, is already cited in the guide.

---

### 24. How To Batch Export Videos from Telegram (236325)

- Landing: <https://library.witness.org/product/how-to-batch-export-videos-from-telegram/>
- Library date 2023-08-03. PDF print of a 2022 WITNESS blog post by Yvonne Ng: <https://blog.witness.org/2022/03/how-to-batch-export-videos-from-telegram/>
- Format: how-to, 13 pp.
- PDF: <https://library.witness.org/wp-content/uploads/sites/17/2023/08/How-To-Batch-Export-Videos-from-Telegram-WITNESS-Blog.pdf>
- Licence: not stated.

**Summary.** Step-by-step export of a Telegram chat or channel with Telegram Desktop, and how to get uncompressed originals from senders.

**Relevance: medium.** The guide already has "Save Telegram media as files, and export whole channels" and a 2022 tool note. The blog post URL may already be on the WITNESS allowlist; check before adding the library URL.

| # | Teaching | Page | Mark |
|---|---|---|---|
| 1 | Export does not work for secret chats. | p. 2 | NEW detail |
| 2 | On a Mac, "Export chat history" is only in the Telegram Desktop build downloaded from Telegram's website, not the App Store version. | p. 3 | NEW detail for the tool note "Telegram's Export chat history" (2022; unverified). |
| 3 | The export can be filtered by media type, maximum file size and date range. | p. 4 | NEW detail |
| 4 | The exported chat history names the attached media files only if media is exported together with the text. | p. 7 | NEW detail |
| 5 | Ask senders for uncompressed originals (up to 2 GB): on Android choose "Send without compression"; on iPhone send as "File"; on Desktop untick "Compress images". Videos sent from Desktop are not recompressed. | pp. 8–11 | NEW |
| 6 | Metadata in Telegram videos was used to refute Russian claims that footage showed Ukrainian soldiers on Russian soil; the videos were from eastern Ukraine. | p. 9 | NEW example |

**Where it lands.** Collecting & preserving: extend "Save Telegram media as files, and export whole channels" with items 2 and 5.

---

## Conflicts with the Berkeley Protocol or the guide (collected)

| Source | Claim | Resolution |
|---|---|---|
| 237833, PDF p. 2 | Detectors are typically 85–90% accurate. | Unsourced and contradicted by TRIED (36% unreliable in real cases). Do not cite. |
| 237625, PDF p. 14 | Use a sock-puppet research account. | Keep the Protocol's terms-of-service caveat ("Weigh a research identity against the rules and honesty"). |
| 237625, PDF p. 87 | Always start with Yandex. | Dated opinion. Keep "Run the same image through several engines". |
| 237625, PDF pp. 53, 55 | In the Northern Hemisphere shadows never point south. | True only north of the tropics. State the limit or omit. |
| 1738, p. 49 | Rename saved files in sequence. | Protocol: keep original names and formats, log changes. |
| 1738, pp. 36–37 | Keep "tampering" minimal. | Protocol: keep one untouched original; work on copies. |
| 2878, p. 5 | Screen-record livestreams. | Acceptable only as a fallback; record that it is a screen capture. |
| 1163, pp. 13–14 | Unverified footage may be shared with caveats. | Protocol accuracy principle; label "could not verify" as in "Grade your confidence and keep records". |
| 2556, pp. 1–4 | Do not collect unless seven conditions are met. | Tension with preserve-at-once. Protocol: minimise data, plan security, restrict access, plan retention. |

---

## Best candidates in this slice

Ranked by value to the guide. All are NEW.

1. **Test a detector on known-real footage, on every platform's version, before you trust it.** Control samples of similar file type and quality; run the copy from each platform; check the tool's minimum clip length; know what the tool was trained on; agree in advance how to handle conflicting results. Source: AI Detection Tips For Fact-Checkers (239013), pp. 1–2. Lands in Images & video, extending "Treat manipulation detectors as weak evidence" or as a new technique.

2. **Try the AI maker's own detector, and read silence as nothing.** Post-hoc detection guesses from the file; provenance-based detection reads a mark added at creation. Google's SynthID detector and others confirmed fakes after the Nepal floods, but 7 of 13 providers had no public detector, most read only their own mark, and a crop or a photo of a screen defeated several. Source: Five lessons from the Nepal floods (239042), PDF pp. 4, 10–11. New technique plus dated tool note in Images & video.

3. **Worked case: the Gyirong border-post footage.** Real security-camera footage was called AI because its colours shifted. It was confirmed by tracing the logo to the first publisher, geolocating the camera, matching satellite imagery and finding drone footage; the colour shift came from capturing playback software. A fake "CCTV" clip from the same event gave itself away with a timestamp that never changed. Source: 239042, PDF p. 13. Case for Verification or Images & video.

4. **Different metadata viewers show different dates.** Windows File Explorer's "Created" date is when the file reached your machine, not when it was recorded. For a Lekki Tollgate video, File Explorer showed 30 November 2021 and InVID showed 26 October 2020. Sources: judges guide (238008), p. 16; Community-based Approaches (237625), PDF p. 70. Extends "Check the file's details before searching the image". The judges guide needs the user's approval as a source; the WITNESS guide alone supports the general point.

5. **Know what a court will test in your report, and name the source's role.** Did you follow the Protocol, state limits and biases, test other hypotheses, stay within your expertise, consult context experts, check translations? Say whether the source is the creator, uploader, sharer or compiler. A "verified" badge verifies the account, not the content. Reverse searches rerun later may give new results. Source: judges guide (238008), pp. 14–15, 19, 21. Extends "Show your methods and authors if a report may go to court" and "Find the first uploader, not the aggregator".

6. **Content credentials can expose you.** They can carry identity or device details by default, survive EXIF stripping, let redacted details be recovered, and checking them with a remote validator can be logged. Authenticated capture can also be fooled by photographing a screen. Sources: C2PA Content Credentials and the Surveillance Risk (238945), PDF pp. 11–12, 28; Ticks or It Didn't Happen (236347), pp. 47–48. Extends "Check what your own files reveal before you share them" and "Read content credentials as a file's history, not as proof".

7. **Tell filmers what to capture so footage can be verified.** Say the date, time and place aloud if safe; film landmarks, street signs, badges and number plates; take wide shots from several angles; keep ambient sound and the original file; do not clean the audio. Sources: Philippine elections tip sheet (237936), pp. 1–2; Truth Tellers (236288), PDF p. 14; Real or Rumor (2334), p. 1; Verifying Eyewitness Video (1324), p. 4. New technique.

8. **Decide whether you should collect at all, and what you cannot promise.** Seven questions before building a collection, including whether saving a deleted video creates new risk and whether you can sustain or deliberately destroy the collection. A confidentiality promise does not stop a subpoena. Sources: Should I Collect and Archive These Videos? (2556), pp. 1–4; Community-based Approaches (237625), PDF pp. 25–26. New technique in Collecting & preserving, with the Protocol resolving the tension as noted above.

9. **Handle perpetrator footage and compilations honestly.** Ask what a perpetrator's video was made to do and consider reporting without linking. Check the date and place of every clip in a compilation (Al Arabiya's 2013 Camp Ashraf reel included footage from two and a half years earlier). Publish "what we know" and "what we don't know". Anonymising checklist: faces, voices, clothing, plates, metadata, bystanders. Source: Video as Evidence: Ethical Guidelines (1163), pp. 7, 9, 16, 18–19. New technique in Working safely & ethically; additions to "Grade your confidence and keep records".

10. **Capture livestreams while they are live, and ask Telegram senders for uncompressed files.** Most streams cannot be downloaded until they end and some platforms delete them (2021 retention periods); a screen recording is a fallback and also records commenters' names. On Telegram, ask for "Send without compression" or "File"; on a Mac, export needs the website build of Telegram Desktop. Sources: Downloading Livestreams (2878), pp. 5–8; How To Batch Export Videos from Telegram (236325), pp. 3, 8–11. New technique and tool-note updates in Collecting & preserving.
