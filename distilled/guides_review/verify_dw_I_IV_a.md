# Page check and skip list: Digital Witness intro and ch. 1–3 (slug dw_I_IV_a), 2026-12-04

Every page below was checked with `pdftotext -f N -l N -layout "guides/Digital Witness.pdf" -`.

## 1. Pages cited in the existing drafts (`techniques_dw_parts_I_IV.txt`)

### NEW TECHNIQUE "Treat online material as one piece of the puzzle."
| Cited page | Verdict | Note |
|---|---|---|
| ch. 14, PDF p. 545 | OK | Use open-source material alongside material gathered on the ground; imagery shows a freshly worked field, and residents can say whether it was ploughed. The sentence runs onto p. 546 ("...or contains a mass grave"). |
| ch. 14, PDF p. 552 | OK | Footage recorded at the time can break through "village narratives" and memory errors; verified images corroborate testimony. |
| ch. 15, PDF p. 567 | OK | Physical, testimonial and documentary evidence; aim for corroboration from each type for each element. |
| ch. 3, PDF p. 113 | OK, but incomplete -> add PDF p. 114 | p. 113 has the seven social-media videos and item (i), witness interviews. Items (ii)–(iv) (video transcripts, the brigade media centre's internal orders and posts, and reports by international organisations and NGOs) are on **p. 114**. |
| (not cited) | MISSING -> add ch. 14, PDF p. 556 | The airstrike example (aftermath video that misses the fighters who passed just before) is on **p. 556**, which this draft does not cite. |
| (not cited) | MISSING -> add ch. 14, PDF p. 546 | "testimony explains who acted and why" and the end of the grave example are on **p. 546**. |

### NEW TECHNIQUE "Ask what never gets posted online."
| Cited page | Verdict | Note |
|---|---|---|
| ch. 14, PDF p. 556 | UNSURE (weak) | Only the heading and opening of "Maintaining perspective" (over-reliance leads to bias). The specific claims start on p. 557. Keep only as the section start, or drop. |
| ch. 14, PDF p. 557 | OK | Sexual and domestic abuse rarely posted; people most in need have least access; observer effect (cluster munitions and barrel bombs in Syria); alliances and control change fast, so first-hand contact is needed. |
| ch. 15, PDF p. 571 | OK | "Equality": reliance on online material may favour some charges (chemical attacks) over others (sexual violence). |
| (not cited) | MISSING -> add ch. 15, PDF pp. 572 and 573 | "Do not default to the platforms you know best" is on **p. 572** (familiarity with Facebook or YouTube; WeChat, Sina Weibo). "Map which platforms the affected population uses, by place, age and gender" is on **p. 573**. Note: p. 572 also names Orkut, which closed in 2014, so do not repeat that example. |

### EXTENSION "Define the question before you search."
| Cited page | Verdict | Note |
|---|---|---|
| ch. 15, PDF p. 573 | OK | Scope, objectives, research question with multiple working hypotheses, initial queries in all relevant languages with places, people, hashtags and platforms, crimes' elements and the evidence types for each. |
| (not cited) | Suggest adding ch. 15, PDF p. 572 | The background-versus-formal-investigation distinction starts on p. 572 and finishes on p. 573 (disclosure duties). Citing p. 573 alone is acceptable. |

### EXTENSION "Look for the competing explanation."
| Cited page | Verdict | Note |
|---|---|---|
| ch. 15, PDF p. 568 | WRONG -> PDF p. 569 | p. 568 has only the heading "Impartiality" and its first line (multiple working hypotheses). The three added claims (collect exonerating as well as incriminating material; search terms and platforms that favour neither side; teammates or peer review to check for bias) are all on **p. 569**. Cite p. 569, or both pages. |

## 2. New drafts (`techniques_dw_I_IV_a_new.txt`)

2 new techniques, 11 extensions, 0 tool notes, 0 cases. All OLD lines were copied by script from the current `distilled/lessons.md`. A dry run of `apply_additions.py` on this file alone applied cleanly. `check_citations.py` passes. Every page cited was confirmed in the PDF: ch. 1 pp. 52, 53, 55, 56, 57, 59, 60, 62, 63, 64, 65, 66; ch. 2 pp. 78, 86, 87; ch. 3 pp. 110, 112, 113, 114, 117, 118, 121, 122, 125, 126, 127, 134 (p. 134 is the Katanga site-visit endnote).

Overlap note: none of the 11 lines extended here is extended by another draft in `guides_review/` as of 14:20.

## 3. Candidates skipped, and why

- **Intro, PDF pp. 34–36 (definitions: open source information, investigation, OSINT, acquisition, evidence, authentication, verification).** Definitions only. The Berkeley Protocol already supplies the guide's terms.
- **Intro pp. 29–33 and ch. 1 pp. 40–55 (history: tsunami footage, Storyful, Verification Handbook, Abu Ghraib, YouTube, Saffron and Green revolutions, Citizen Evidence Lab, Digital Verification Corps).** History, not technique.
- **Ch. 1 p. 41: Allied analysts estimated German troop losses from small-town newspaper obituaries.** A one-line anecdote. It could illustrate "Estimate deaths from the records they leave when official figures are doubtful." if the main session wants a historical example; not drafted.
- **Ch. 1 p. 42: dating by shadow angle (Botz).** Already covered by the shadow techniques in Geolocation & maps.
- **Ch. 1 p. 44: satellite images shown to former North Korean prisoners in interviews.** Interviewing is fieldwork; the idea is covered by the existing draft "Treat online material as one piece of the puzzle."
- **Ch. 1 p. 46: false-colour imagery shows dead vegetation from oil spills.** Covered by "Look at more than true colour, then confirm."
- **Ch. 1 p. 47: virtual globes, micro-satellite daily imaging, satellite video.** Background, and dated (2019).
- **Ch. 1 p. 53: misattributed images (BBC used a 2003 Iraq photo for Houla; an Aleppo claim for Gaza drone footage).** Covered by "Test authenticity: earliest copy, then physical consistency." and "A correct location does not prove the event."
- **Ch. 1 pp. 57–58: reverse-searching every image for earlier copies; Rohingya "monks burning victims" photos were 2010 China earthquake pictures.** Covered by existing verification techniques.
- **Ch. 1 pp. 58–60: Cameroon 2017 torture video, as a worked case.** The book does give a search sequence (reverse-search thumbnails for the earliest copy, check the uploader's profile for location, read "BIR" on T-shirts, identify Fulani speech and Kanuri dress, find BIR bases on satellite imagery, match a house in Kolofata, compare with a former detainee's drawings). It could become a case, but the "obvious approach" field would have to be inferred and some steps are summarised only. I used its identification details in the extension of "Judge a fighter's affiliation from several features, never one." Flag for the user: a full case would be better built from the Amnesty/Koettl write-up cited in ch. 1 note 53 (p. 73), which is not an approved source.
- **Ch. 1 p. 60: Forensic Architecture found Facebook posts of US soldiers near torture sites at Salak.** Interesting linkage example, but described in one sentence with no method.
- **Ch. 1 p. 63: DigitalGlobe supplied the high-resolution imagery.** Out-of-date company name (now Maxar/Vantor); left out of the FIRMS extension.
- **Ch. 2 p. 79: social media companies told the ICC it needed researchers who could use platform advanced search.** Too general.
- **Ch. 2 p. 81: Al-Mahdi geolocation report combined open-source video with investigators' own site photographs.** Fieldwork; covered in spirit by the existing "one piece of the puzzle" draft.
- **Ch. 2 p. 81: WITNESS Video as Evidence guide (360-degree shots, linkage evidence for filmers).** Advice for people filming, not for searchers. WITNESS is already an approved source if wanted.
- **Ch. 2 pp. 85–86: deliver court presentations offline for chain of custody; give a static PDF report alongside any interactive version; design for the courtroom's screens and bandwidth.** Courtroom-presentation detail. Could later extend "Write the report for its readers."; not drafted to keep that extension short.
- **Ch. 2 p. 89: alleged mass-rape videos in Libya were removed from YouTube and then questioned.** Preservation lesson already covered by "Save a copy before the page disappears." and "Archive a post when you first see it."
- **Ch. 2 pp. 90–93: civil cases using Facebook posts; posts as evidence of attitudes and intent.** Folded into the new linkage technique (via ch. 3 p. 121); civil-law examples not used.
- **Ch. 2 pp. 94–95: deepfakes explained via GANs; PhotoDNA, DARPA MediFor, Gfycat Project Maru as detectors.** Out of date (2019), and PhotoDNA is a hash-matching tool, not a manipulation detector. Leave to the AI chapter.
- **Ch. 2 p. 95: tools named (InVID, Hunchly, Situ, Meedan, eyeWitness to Atrocities).** Names only, no method; would need dated, verified tool notes.
- **Ch. 3 pp. 105–106: decline of paid journalism makes news less reliable.** General background.
- **Ch. 3 p. 111: NGOs and journalists have their own agendas and funding pressures (Kroker).** Covered by "Find out who backs a site or group." and the existing "competing explanation" draft.
- **Ch. 3 p. 115: the ICC cannot compel US platforms; MLAT process.** Legal procedure.
- **Ch. 3 p. 118: GPS and timestamp metadata help build a timeline; news coverage as a rough indicator of gravity.** Metadata covered by "Treat EXIF GPS as a lead to check." and "Check an image fully, including its metadata."; gravity is legal.
- **Ch. 3 pp. 119–120: "systematic" shown by a repeated pattern of attack; imagery shows population movement and troop positions.** Too legal, and imagery use is covered in Geolocation & maps.
- **Ch. 3 p. 124: criminal investigators can be made to testify and must disclose sources.** Covered by the existing "Define the question" extension (formal investigation carries disclosure duties).
- **Ch. 3 p. 126: a hash proves nothing about changes before collection.** Already stated in "Hash each file when you collect it, and check the hash again later."
- **Ch. 3 p. 127: leaked documents need a credible source or witness.** Covered by "Validate leaked files against themselves and each other." and the dw_11-13 draft on leaked data.
- **Al-Werfalli worked case.** Not drafted, as instructed. For the parked decision: ch. 1 note 62 (PDF p. 74) cites Bellingcat, "How a Werfalli Execution Site Was Geolocated", dated 10 March 2017 in the note but with a URL path of /2017/10/03/ (bellingcat.com/news/mena/2017/10/03/how-an-execution-site-was-geolocated/). Check the real date before adding it to `data/bellingcat_sources.json`. Ch. 1 p. 62 adds one detail worth keeping for that case: satellite imagery of 17 July 2017 appeared to show bloodstains, which confirmed the date.
