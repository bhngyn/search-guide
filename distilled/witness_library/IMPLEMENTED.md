# WITNESS Library: what was implemented (2026-12-05)

All 20 items in `PLAN.md` section B were applied to `distilled/lessons.md`, plus the two text edits in section F to `site/src/template.html`. Before applying them, every cited page was checked against the downloaded PDFs (`pdftotext`, one page at a time). The changes below depart from the plan's draft text, because the PDFs said something different or did not support a detail.

## Corrections made while checking the PDFs

- **Item 1 (cover a face).** "Do not repost or quote the original post" became "Reposting the original post can expose the account", which is what the field guide says (p. 183). Added that a solid black square may look harsh, as the archiving guide says (p. 160).
- **Item 2 (detectors).** The TRIED figure is "36% of cases analyzed", with the causes given as compression or unrepresentative training data (TRIED p. 3). The draft said "cases sent to its team of forensic experts"; reworded. The audio point now says "analyse each on its own", which is what the 2025 booklet says, and not "with a tool built for that kind of media".
- **Item 3 (maker's detector).** The year of the collapse (2026) comes from the report's context: it was published in September 2026, and it says the EU and California legal obligations started on 2 August, three weeks before the flood. Meta's detector flagged "an AI dam-collapse video and an elephant rescue clip" (p. 10). The plan's description of Indicator was left out, because the report does not describe it.
- **Item 4 (Gyirong case).** The report describes checks made by several outlets and gives no order, so the case now says so. The colour-shift explanation keeps the report's hedge ("appears to be an artefact"). The Associated Press is named as a publisher (p. 13). The fake with a fixed timestamp moved from the steps to the lesson, because it was not a step in checking this clip.
- **Item 5 (Dokmanović case).** The plan had the walnut tree the wrong way round. The case study says the walnut tree at the end of the investigator's clip did not match the tree at the end of Dokmanović's video. Dzuro was the prosecution's crime-scene investigator, and the source does call the points "Point A" and "Point B". The route was driven for "the afternoon of 21 November 1991". The case study does not report any test of the stamp itself, and the case now says so. The expert's name is left out, because the source spells it two ways (Tabbush, Tabbash). "Died" became "took his own life", as the source says.
- **Item 6 (yt-dlp).** File names: "video ID, upload date or uploader ID" (p. 74), not all three. The plan's "Do not log in with a personal account" was removed, because the guide does not say it. All six option names were checked in the yt-dlp 2026.11.23 source (no download was run), so the tool note says `[still works]` for the option names and `[unverified]` for downloads.
- **Item 7 (ask for the original).** MediaInfo is not named in the guide, so it was removed. The claim that the Signal copy lost its date and location rests on a screenshot that cannot be read as text, so it now says that the guide shows the two sets of metadata side by side and that this information is often lost (p. 80). The Bangladesh Protest Archive team "made efforts to find and reach out to uploaders" (p. 81).
- **Item 8 (originals).** The draft said "some video formats need the original names and folders to play". The guide (p. 55) says professional formats such as XAVC keep a folder structure that the video needs, and to copy the whole tree. Reworded. The trusted-organisation copy is on p. 109.
- **Item 9 (hashing).** The SHA-1 default for `shasum` is on p. 43. The MD5 sentence follows p. 41 (use a collision-resistant function such as SHA-256 or SHA-512 when deliberate substitution is a risk).
- **Item 10 (packages).** "Then hash the manifest" was removed, because p. 92 does not say it. The seal comparison (tamper-evident, not tamper-proof) is from p. 92. DART and Fixity Pro are open source (pp. 94, 111).
- **Item 11 (verifiable footage).** The aerial-attacks guide's "clockwise" example (p. 8) does not name a corner, so it now says "starting in one corner". The citation is pp. 8–9, 13 (not 7–9). The field-guide citation is pp. 63–65, 104, 175.
- **Item 12 (livestreams).** The comments point now matches p. 5: comments can give context, but capturing them raises security concerns for the people commenting. The 2021 tool note drops Facebook, whose sentence on p. 8 was cut off in the text.
- **Item 13 (own files).** "Removing EXIF data does not remove a content credential" was removed: it comes only from an illustrative scenario (p. 28), which the plan said not to use. The citation is pp. 11–12. Transcoding tools are on p. 156, so the archiving citation is pp. 156–157.
- **Item 14 (three lists).** Field-guide pages are 76 and 83. Al Mahdi: "after armed groups took control of the city in 2012" (field note p. 1); field note pp. 1–5.
- **Item 15 (leaders).** Mladić named the inner core: himself, Milovanović, Đukić, Gvero and Tolimir (FG p. 37). The page reference 130 was dropped; pp. 36–37 and 119–121 cover the text.
- **Item 16 (perpetrator footage).** The survivor recognised herself when the footage aired on local television (FG p. 185).
- **Item 19 (TinEye).** "Sort by Oldest" is on p. 85, so the citation is pp. 85–86.
- **Item 20 (shutdowns).** Included. The title is now "Expect weaker evidence for footage filmed during an internet shutdown", because the source covers more than time evidence. Pages 9–12 (the "Last reviewed: 31 January 2020" line is on p. 10).

## Not done here

- `data/witness_sources.json` is not in this checkout. The 16 new entries are in `allowlist_additions.json`.
- `CLAUDE.md` was not edited (the task limited edits to `lessons.md`, `site/src/*` and `scripts/*`). It still says 46 worked cases and does not list library.witness.org among the WITNESS locations.

## Judges guide (added 2026-12-06, approved by the user)

*Evaluating digital open source imagery: A guide for judges and fact-finders* (Koenig and twelve co-authors, 2024; all rights reserved, paraphrased only) is not a WITNESS publication but is hosted in the WITNESS library. It is cited by its library landing page, so the page labels it "WITNESS", and the text names it as a guide "published in WITNESS's library". Pages were checked with `pdftotext`. Applied by `apply_judges.py`; five extensions:

- "Show your methods and authors if a report may go to court": what a court looks for in an investigator's report (pp. 14–15).
- "Find the first uploader, not the aggregator": the four source roles, the verified badge, judging anonymous accounts, the 2018 Cameroon video (pp. 19–20).
- "Check the file's details before searching the image": the Lekki Tollgate example of two metadata viewers giving different dates; surveillance-camera clocks set by hand (pp. 16–17).
- "Log how you searched, and rerun the decisive queries": rerun reverse image searches, which can find matches later (p. 21).
- "Treat manipulation detectors as weak evidence": creation date tells you which tools existed; fake or edited content can still be evidence (p. 14).
