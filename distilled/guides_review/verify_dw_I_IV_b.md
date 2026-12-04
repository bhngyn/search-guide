# Verify: Digital Witness ch. 4, 5, 14, 15 (slice dw_I_IV_b), 2026-12-04

Every page was checked with `pdftotext -f N -l N -layout "guides/Digital Witness.pdf" -`.

## 1. Pages cited in the existing drafts (`techniques_dw_parts_I_IV.txt`)

### NEW TECHNIQUE "Treat online material as one piece of the puzzle."
- ch. 14 PDF p. 545: OK. Open source used alongside fieldwork; imagery of a freshly worked field plus residents' testimony. The sentence ends on p. 546 ("mass grave"; testimony says who attacked, why and when). Optional: add p. 546.
- ch. 14 PDF p. 552: OK. Village narrative, memory altered by later information, footage recorded at the time cuts through both.
- ch. 15 PDF p. 567: OK. Physical, testimonial and documentary evidence; corroborate each element.
- ch. 3 PDF p. 113: OK for "seven videos found on social media" and the start of the list (witness interviews). The rest of the list (video transcripts, the brigade's internal orders and social media posts, NGO/UN reports) is on PDF p. 114. Suggest adding p. 114.
- UNCITED CLAIM: the airstrike example (video misses the fighters who passed just before) is on ch. 14 PDF p. 556, which this technique does not cite. Add `[Digital Witness, ch. 14 (Abrahams, Murray), 2020, PDF p. 556]`.

### NEW TECHNIQUE "Ask what never gets posted online."
- ch. 14 PDF p. 556: OK (over-reliance leads to bias; the list starts here).
- ch. 14 PDF p. 557: OK (sexual and domestic violence rarely posted; those in need have least access; observer effect with cluster munitions and barrel bombs; fast-changing alliances need first-hand contacts).
- ch. 15 PDF p. 571: OK (equality: some crimes less likely to be filmed; familiarity with some platforms).
- UNCITED CLAIM: "map which platforms the affected population actually uses, by place, age and gender" is on ch. 15 PDF p. 573 (continues to 574); p. 572 has the WeChat/Weibo example (and Orkut, which must stay out). Add p. 573.

### EXTENSION "Define the question before you search."
- ch. 15 PDF p. 573: OK (scope, objectives, research question with multiple hypotheses, initial queries in all relevant languages with places, people, hashtags and platforms, elements of crimes and kinds of evidence). The background-versus-formal-investigation distinction starts on p. 572 and its disclosure sentence is on p. 573, so p. 573 alone is acceptable.

### EXTENSION "Look for the competing explanation."
- ch. 15 PDF p. 568: PARTLY WRONG -> p. 569. The "Impartiality" heading is at the foot of p. 568, but every claim in the NEW sentences (multiple hypotheses, collect exonerating as well as incriminating data, neutral search terms and platforms, peer review for bias) is on p. 569. Change to p. 569, or cite both.

## 2. New drafts written (`techniques_dw_I_IV_b_new.txt`)

1 new technique, 11 extensions, 0 tool notes, 0 cases.

- NEW "Separate a borrowed image from the claim it illustrates." (Verification): ch. 4 p. 148 (proxy photograph of a similar event), ch. 5 p. 192 (misattributed material to draw attention to real abuses, help for a loved one, satire), ch. 5 p. 198 (note 6: old material resurfaces as people share similar past abuses). Gap confirmed: no hits for misattribut, borrowed, illustrat, similar event in lessons.md. Lines 204 and 232 cover finding the earliest copy and image reuse, but not that the claim may still be true.
- EXT "Grade your confidence and keep records.": ch. 5 p. 192 (certainty vs precision: security forces vs unit).
- EXT "Gather every video of an event, starting with livestreams.": ch. 4 p. 138 (polka-dot trousers linked a hospital video to a geolocated video of the bombing).
- EXT "Call or write to the person who knows.": ch. 5 p. 193 (pathologist, ballistics expert, metallurgist).
- EXT "Keep your assumptions out of the first query.": ch. 5 pp. 174–175 (the same video captioned as a massacre or as repelling a terrorist attack; search with the sharers' language).
- EXT "Turn key queries into alerts.": ch. 5 p. 176 (material surfaces months or years later; discovery never ends).
- EXT "Treat "not found" as weak evidence…": ch. 5 p. 181 (semi-closed networks, echoes in the open, human contacts, discovery not exhausted without trying).
- EXT "Write the report for its readers.": ch. 15 pp. 579–580 (fact-finders dazzled or dismissive; one designated person who knows every stage).
- EXT "Don't let a map or chart claim more than your data.": ch. 14 p. 548 (falling reports may mean monitors silenced).
- EXT "Test whether what you publish gives away a private place.": ch. 5 p. 191 (bland detail lets a hostile party identify sources).
- EXT "Show only what the finding needs…": ch. 14 pp. 559–560 (consent, four questions, do not share if risky without consent, vulnerable groups). Note: the earlier notes put this at pp. 558–559; it is actually pp. 559–560, outside the deepfake section (p. 558).
- EXT "Don't let your research alert the subject.": ch. 5 p. 186 (public statements, queries or site visits can prompt deletion).

Overlaps with other new drafts (different sentences, merged by apply_additions): "Test whether what you publish…" and "Treat "not found"…" (dw_11-13_new); "Grade your confidence…", "Write the report…" and "Show only what the finding needs…" (dw_I_IV_a_new). The merged lines get long; check they read well. `apply_additions.py --dry-run` parses the file; `check_citations.py` passes.

## 3. Candidates skipped, and why

From the notes file (ch. 14–15):
- ch. 15 pp. 576–577 capture details (time server, IP address, source code, screenshot plus Wayback for at-risk items, Hunchly / Digital Evidence Vault): duplicate of "Capture everything you would need to prove what you saw" (line 572) and "Keep a chain-of-custody log" (576), which already carry the Berkeley Protocol's fuller version. Tools are 2020-dated; no tool note added.
- ch. 15 p. 575 separate investigation from personal browsing; record every step so any team member could testify: covered by "Plan your opsec…" (1210) and "Keep a running research log" (1077).
- ch. 15 p. 570 rules of evidence, exclusion of material obtained by violating rights: covered by "Weigh a research identity…" (1196) and "Know what your tools reveal, and check that public material is lawful to use" (1204). Too legal for more.
- ch. 15 p. 567 three uses of open source (leads, linkage, context): background; the existing draft "Treat online material as one piece of the puzzle" already cites p. 567.
- ch. 14 pp. 558–559 consent questions: drafted (see above; correct pages 559–560).
- ch. 3 p. 113 cite exact platform/URL: outside this slice (ch. 3); slice dw_I_IV_a has drafted it into "Grade your confidence".
- ch. 2 pp. 88–89: outside this slice.

From reading ch. 4, 5, 14 and 15:
- ch. 4 (whole chapter) power, pluralism and interpretive authority: academic, no search lesson.
- ch. 4 p. 152 automated tests can give false confidence when their relevance varies: covered by the AI chapter ("Treat AI output as leads…", "Test a tool on your topic…") and "Treat manipulation detectors as weak evidence".
- ch. 4 p. 157 credibility judged by follower counts; algorithmic visibility and content moderation limit who is seen: covered in spirit by the existing draft "Ask what never gets posted online"; adding it would overload that draft.
- ch. 4 p. 144 DVC workflow (reverse image, satellite comparison, weather, other angles, cross-team comparison): each step is already a technique.
- ch. 5 p. 175 geotags (about 3 per cent of tweets in a 2015 study) and loose place tags: dated figure for a platform that has changed; the discovery chapter slice (ch. 6) covers place-based search. Skipped.
- ch. 5 p. 177 incidental photo (a meal photo showing a commander with a politician) as linkage evidence; too-narrow search as cherry-picking: illustrative; the cherry-picking point is covered by "Look for the competing explanation" and its draft extension.
- ch. 5 p. 178 overt acts are easier to find than exculpatory or linkage material: covered by the two existing drafts (competing explanation; what never gets posted).
- ch. 5 pp. 179–180 connectivity gaps, rural lag, livestreams need preservation before theories form: covered by "Gather every video… starting with livestreams" and "Archive a post when you first see it", plus the draft "Ask what never gets posted online".
- ch. 5 p. 181 sockpuppets to enter closed networks: covered by "Weigh a research identity against platform rules and honesty" (1196), which follows the Protocol.
- ch. 5 pp. 182–185 platform removals (YouTube transparency report 2017), preserve by relevance, scarcity and risk: covered by "Archive a post when you first see it" (584), which other drafts also extend; the statistics are dated.
- ch. 5 p. 188 storage (cloud jurisdiction vs local, redundancy, cataloguing): preservation slice (ch. 7) territory; skipped to avoid overlap.
- ch. 5 p. 192 opponents co-opt open-source methods (Russia's satellite imagery on MH17): covered by "Check a satellite image's claimed date against dated imagery" (431).
- ch. 5 pp. 194–197 the future: speculative, dated.
- ch. 14 pp. 546–548 remote sensing and statistics need specialists: covered by imagery techniques and "Call or write to the person who knows".
- ch. 14 p. 558 deepfake section: out of date by instruction; not used.
- ch. 14 p. 560 vicarious trauma: covered by the Working safely chapter (1192–1194, 1208).
- ch. 15 pp. 578 analysis questions (relevance, authenticity, completeness, original vs copy, poster's history, source credibility, probative value): covered by "Map how your sources relate, and check the person making the claim" (32), "Find the first uploader" (70) and "Capture everything…" (572). Possible small addition for a later pass: capture the whole video or page, because partial items may be excluded at trial (p. 578).
- ch. 15 after p. 580 (expert witness rules, the future, conclusion): legal and speculative.
