# Re-screen: books (2026-12-06)

## 1. Al Jazeera, Open Source Investigation Handbook (2023)

Source: PDF downloaded today to `raw/books/handbook.pdf` (51 pages; text in `handbook.txt` and `handbook_flow.txt`). The whole handbook was read. Page numbers are PDF pages; each cited page was confirmed with `pdftotext -f N -l N`. All drafts are EXTENSIONS in `techniques_books.txt`; no new technique, tool note or case.

### ADD (5 extensions)

- p. 39, security-company logo on a truck in a port worker's live video confirmed earlier reporting on who guarded the phosphate convoys: ADD, extension to "Rebuild a port's traffic from what its staff post." (the technique had only the ship-finding half of pp. 38–39).
- pp. 34–35, Mariupol model: district context showed the theatre's relative isolation (relevant to intent); blast-wave model overlaid; finding that damage was localised and the death toll probably lower than earlier counts: ADD, extension to "Fit photos into a 3D model by locating each camera."
- p. 26, spotter photos (planespotters.net, jetphotos.com) show a plane's history; p. 29, start from the area when the aircraft is unknown (Icarus Flights location search, dated 2023): ADD, extension to "Track aircraft by their lasting IDs, then rule out routine." The guide named Icarus only in a tool note and gave no area-first instruction for aircraft.
- p. 41, test a doubtful satellite image's capture time from its shadows with SunCalc: ADD, extension to "Check a satellite image's date against dated imagery." (the earlier pass took three of the handbook's four checks and left this one out), with a See link to the shadow technique.
- p. 20, know which images affect you most and your personal connection to the work; the 2020 Berkeley study's six practices: ADD, extension to "Reduce the impact of graphic material." (the guide had the practices piecemeal but not self-knowledge of which images affect you, nor learning from experienced investigators).

### COVERED

- p. 11, three opening questions (what, why, who has it): COVERED BY: Define the question before you search.
- p. 11, preserve and archive because information is controlled: COVERED BY: Save a copy before the page disappears.
- p. 12, keep your identity hidden while searching: COVERED BY: Plan opsec from a threat model; keep identities apart.
- p. 14, who posted first, when and from where: COVERED BY: Find the first uploader, not the aggregator.
- p. 14, reverse image search (TinEye, Google): COVERED BY: Check an image fully, including its metadata.
- p. 15, GDPR/CCPA and encrypted storage: COVERED BY: Collect only what the question needs.
- p. 15, standard archiving process (Bellingcat, GLAN, Syrian Archive): COVERED BY: Capture everything you would need to prove what you saw.
- p. 16, verify by contacting people and across multiple sources: COVERED BY: Confirm a fact through independent routes.
- p. 16, three phases (source, content, relevance): COVERED BY: Rate the source and the information separately.
- p. 17, geolocate by matching features to satellite imagery: COVERED BY: List candidate spots, then check each against every clue.
- p. 17, time of filming from shadows with SunCalc: COVERED BY: Work out date and time from shadows; expect two answers.
- p. 17, publish the process as well as the findings: COVERED BY: Expect real footage to be called fake; show your working.
- pp. 17–18, detectors unreliable on unknown methods and compressed media; Myanmar case; glitches fade: COVERED BY: Treat manipulation detectors as weak evidence.
- pp. 18–19, disclosure labels and C2PA provenance metadata, with risks to people who cannot attach their identity: COVERED BY: Read content credentials as a file's history, not as proof.
- p. 20, targeted collection of relevant information only; store securely: COVERED BY: Collect only what the question needs.
- p. 20, use a VPN: COVERED BY: Hide your connection, and know what that does not hide.
- pp. 21–23, Sudanese Archive (broken links, central archive with timestamp and hash, shared tagging, publish data and method): COVERED BY: Tag every verified item from one shared list.
- pp. 24–26, AIS, IMO and MMSI, map search, crew contacts, VMS, Global Fishing Watch, transponders off: COVERED BY: Identify a ship by its IMO number, then follow its track.
- pp. 26–28, call sign, hex code, registration, serial number, ownership registers, Isle of Man, transponder on, ADS-B Exchange unfiltered: COVERED BY: Track aircraft by their lasting IDs, then rule out routine.
- pp. 24–29, tracker and ownership site lists: COVERED BY: tool note "Ship and flight trackers named in the handbook".
- pp. 30–32 and 46, weapon class, markings, model and calibre, serial number, trade and embargo data, Libya example: COVERED BY: Read a weapon's markings, then trace it in trade records.
- p. 32, four arms databases: COVERED BY: tool note "Arms databases named in the handbook".
- pp. 33–35, 3D model method (solve the camera, scale, plans, overlay photos, witnesses): COVERED BY: Fit photos into a 3D model by locating each camera.
- pp. 36–37, OpenCorporates director search, Investigative Dashboard, Offshore Leaks, ResourceContracts: COVERED BY: Read company filings, not just the summary.
- pp. 38–39, Tartous port (Facebook lists, copies found by advanced search, dedicated pier, photos, AIS, bills of lading): COVERED BY: Rebuild a port's traffic from what its staff post.
- pp. 40, 44, imagery providers and Digital Earth Africa: COVERED BY: tool note "Satellite imagery sources named in the handbook".
- p. 41, match recency and resolution to the need: COVERED BY: Choose satellite imagery for what you need to see and when.
- p. 41, Maxar and Planet release images through wire services; match the provider's original; compare sources; ask an expert: COVERED BY: Check a satellite image's date against dated imagery.
- pp. 42–43, before-and-after comparison (Beirut): COVERED BY: Use dated imagery to find when something changed.
- p. 45, Xinjiang facilities sorted into tiers by security features: COVERED BY: Search the map for combinations of features.

### REJECT

- pp. 6–8, introduction (history of investigative journalism, data volumes, forecasts): REJECT: background, no instruction.
- p. 10, definitions of OSINT: REJECT: definitions only.
- p. 12, benefits, risks, myths, "be careful" and "perseverance" tips: REJECT: too general to act on.
- p. 13, South Sudan survey of 35,000 random phone numbers: REJECT: a survey method, not online research; the cross-checking against imagery and records is given without method.
- p. 14, decide whether to contact the target or stay distant: REJECT: one sentence with no guidance on how to decide; the guide's "Don't let your research alert the subject" and "Give the people you accuse a chance to reply" give the actionable parts. Rejected by the 2026-12-04 pass too.
- p. 14, WeVerify named as a fact-checking platform: REJECT: tool name with no method.
- p. 17, publish across several digital platforms for reach: REJECT: distribution advice, out of scope.
- p. 18, advocacy for fair access to detection tools and escalation mechanisms: REJECT: policy argument, not a technique.
- p. 26, Inmarsat Ships Directory contact lookup and Maritime Database: REJECT: tool-specific, 2023 status unknown; Inmarsat is already in the tool note.
- p. 27, ICAO airport codes (EGNS for the Isle of Man): REJECT: a definition; no instruction on how to use it.
- p. 28, FlightAware alerts, Freedar air-traffic audio, RadarBox: REJECT: tool-specific features, status unverified; trackers are already listed in the tool note and alerts in "Turn key queries into alerts".
- p. 28, host your own ADS-B receiver: REJECT: not useful to an investigation (also rejected on 2026-12-04).
- p. 30, read crater shape and air-raid footage to classify munitions: REJECT: stated in one sentence with no method; the guide's ordnance techniques and the Al-Hamidiya case give concrete versions.
- p. 32, Military Expenditure Database: REJECT: already in the arms tool note; no method.
- p. 35, present the model as a scripted video, not an interactive platform; export low-resolution drafts: REJECT: production advice, out of scope.
- p. 37, Double Offshore, Miners of Mozambique (Code for Africa) and Resourceprojects.org: REJECT: tool-specific and narrow, 2023 status unknown.
- p. 37, "nearly 785,000" entities in Offshore Leaks: REJECT: dated figure.
- p. 41, five steps for reading an image (scale, patterns, north, shadows and terrain colour, prior knowledge): REJECT: generic list; the one concrete part (shadows to test capture time) is drafted above, and the rest is given concretely in the guide's imagery techniques.
- p. 44, Smoke Screen (Amazon deforestation): REJECT: named example, no method.
- p. 47, Sudan hospital attacks (Strick); p. 48, Tigray massacre (BBC Africa Eye): REJECT: named examples, no method in the handbook; would need the original investigations, which are not approved sources.
- p. 49, tools and networks list: REJECT: link list; Bellingcat's toolkit is not cited (DECISIONS.md).
- pp. 38–39 as a CASE: REJECT: the technique already tells the story; a case would duplicate it.
- pp. 1–5, 9, 50–51: REJECT: cover, contents, blank, credits.

### Summary (Al Jazeera)

58 candidates examined: 5 ADD (all extensions), 30 COVERED, 23 REJECT. No new technique: the 2026-12-04 pass had already taken everything substantial from this short primer. No Protocol conflict in the drafts. No new URL (the handbook is in `data/aljazeera_sources.json`), so no allowlist file. `check_citations.py` passes on `techniques_books.txt`; every OLD line matches `lessons.md` once (`grep -cF`).

## 2. Digital Witness: candidates to verify against the book

The book is not available in this session, so nothing is drafted. These are items the earlier notes (`guides_review/notes_dw_*.md`, `verify_dw_*.md`) recorded and the current `lessons.md` does not contain (checked by grep and by reading the closest technique). Pages are PDF pages as written in the notes and are unverified. Everything else in the notes was found in the guide: all 80 earlier draft blocks and both cases (Cameroon, Donetsk launcher) are merged.

Stronger candidates:

- Ch. 11 (Rahman, Ivens), PDF pp. 440–441, 448–449: running an open crowd investigation needs moderation (Ghost Boat invaded sources' privacy), and leaderboards or game-style tasking can trivialise the abuses studied. The guide warns only against joining crowd hunts ("Know what your tools reveal, and use material lawfully"). Possible extension to "To collect at scale, find a tool and test it on a sample" or a new item in Ethics and privacy.
- Ch. 15 (Koenig, Freeman), PDF p. 570: material obtained by breaking privacy rights or platform terms can be excluded as evidence; the ICC excludes material obtained by violating human rights. The guide says a false account breaks terms of service but not the exclusion consequence. Possible extension to "Weigh a research identity against the rules and honesty".
- Ch. 15, PDF p. 575: record every step so that any team member could testify about the process; a clean, separate search history matters if it is disclosed. The guide's log technique does not give the testimony or disclosure reason. Possible extension to "Keep a running research log and save finds at once".
- Ch. 2 (Koenig), PDF pp. 85–86: for court, deliver presentations offline to protect chain of custody, give a static PDF report beside any interactive version, and design for the courtroom's screens and bandwidth. Possible extension to "Show your methods and authors if a report may go to court".
- Ch. 5 (Edwards), PDF p. 177: an incidental photo (a meal picture showing a commander with a politician) can be linkage evidence. Possible example for "Look for what links leaders to the events".
- Ch. 5 (Edwards), PDF pp. 182–185: when you cannot save everything, choose what to preserve by relevance, scarcity and risk of removal. The guide has relevance and takedown risk, not scarcity. Possible extension to "Archive a post when you first see it".
- Ch. 5 (Edwards), PDF p. 188: storage choice, cloud (whose jurisdiction the provider falls under) against local storage. The guide's 3-2-1 advice names a cloud copy without the jurisdiction point. Possible extension to "Keep one untouched original and work only on copies".
- Ch. 4 (McPherson, Guenette Thornton, Mahmoudi), PDF p. 157: do not judge credibility by follower counts; platform algorithms and moderation limit who is seen. Possible extension to "Map how your sources relate and who makes the claim".
- Ch. 12 (Dubberley et al.), PDF pp. 476–477: grounding and attention-switching exercises after exposure (earlier left out as clinical self-help). Possible sentence in "Reduce the impact of graphic material"; ch. 12 PDF p. 486, the Antares Foundation's organisational principles, was never read.
- Ch. 3 (Freeman), PDF p. 115: an international court cannot compel US platforms to hand over data; requests go through mutual legal assistance. Legal background that explains why to preserve public material yourself. Possible sentence in "Attribute an operation only as far as the evidence goes" or a preservation technique.

Weaker candidates (examples or dated material; check before use):

- Ch. 1 (Koettl, Murray, Dubberley), PDF p. 41: Allied analysts estimated German troop losses from small-town newspaper obituaries. Historical example for "Estimate deaths from the records they leave".
- Ch. 1, PDF p. 60: Forensic Architecture found Facebook posts by US soldiers near the torture sites at Salak. One sentence in the book, no method.
- Ch. 9 (Toler), PDF pp. 387–393: Pangong Lake brawl video timed to about 7:30 am with SunCalc. Example only; the method is covered by the shadow techniques.
- Ch. 8 (Deutch, Para), PDF pp. 304–305: searching inside an archive's videos by object (vframe, cluster munitions with low view counts) and auto-tagging of documents. 2019 tooling; would be a dated, unverified tool note.
- Ch. 7 (Ng), PDF p. 259: platform shutdowns (Bambuser gave two months to download in 2018). A further reason for "Archive a post when you first see it".
- Ch. 5 (Edwards), PDF p. 175: only about 3 per cent of tweets carried geotags in a 2015 study, and place tags are loose. Dated figure; the guide has no statement on how rare geotags are.
- Ch. 13 (Guay, Rudnick), PDF p. 513: perpetrators join activist groups by posing as activists. Earlier judged relevant to group admins, not researchers.
- Ch. 10 (Farfour), PDF p. 407: monitor a sensitive area with repeat imagery for signs such as troop build-ups (Jebel Marra); p. 406, mass-grave detection, which the author says is not yet common practice.
- Ch. 10, figure captions: cite imagery by provider, date and coordinates. The notes say the chapter never states this as advice.
- Ch. 6 (Myers), PDF pp. 202–204: "definite keywords" that are specific and almost certainly on the target page (names of the accused, not broad topic words). Probably covered by "Search for the words the answer would contain"; compare wording.

Counts (Digital Witness): 20 candidates to verify (10 stronger, 10 weaker); 0 drafted.
