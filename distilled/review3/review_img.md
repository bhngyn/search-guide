# Review: Images & video (key `img`, lessons.md lines 267–513)

=== FIX | lessons.md
OLD: Add only hints you know are true, because a wrong location hint made AI answers worse.
NEW: A hint does not always help: in January 2025 Russell told ChatGPT that a building was in Denver, which was true, and its answers got worse.
WHY: [ERROR] No cited post describes a wrong hint. In "What building is this?" (2025) the hint was true (the building is in Denver) and ChatGPT still got worse; "To search, or to AI?" (2025) says location hints improved results — evidence: data/text/2218724999221937068.txt "But that didn't work either. In fact, the answers got worse."

=== FIX | lessons.md
OLD: [Modifying a reverse image search query, 2023](https://searchresearch1.blogspot.com/2023/01/modifying-reverse-image-search-query.html)
NEW: [Modifying a reverse image search query, 2023](https://searchresearch1.blogspot.com/2023/01/modifying-reverse-image-search-query.html); [What building is this?, 2025](https://searchresearch1.blogspot.com/2025/01/answer-what-building-is-this.html)
WHY: [CITATION] The Denver-hint sentence comes from this post, which the technique did not cite — evidence: data/text/2218724999221937068.txt (post is in data/posts.json)

=== FIX | lessons.md
OLD: Ask "did you capture everything?", and tell them
NEW: Ask whether it captured everything in the image, and tell it
WHY: [MINOR] The quotation marks present a paraphrase as a quote; Russell's prompt was [were you able to capture all of the teas in the image?] — evidence: data/text/213457010008465653.txt

=== FIX | lessons.md
OLD: [Be careful about using image search…, 2026](https://searchresearch1.blogspot.com/2026/02/searchresearch-2426-be-careful-about.html)
NEW: [Be careful about using image search…, 2026](https://searchresearch1.blogspot.com/2026/02/searchresearch-2426-be-careful-about.html); [Control-F for reality, 2025](https://searchresearch1.blogspot.com/2025/12/searchresearch-121725-control-f-for.html)
WHY: [CITATION] The advice to ask the AI whether it captured everything comes from the 17 Dec 2025 Control-F post, which this technique did not cite — evidence: data/text/213457010008465653.txt

=== FIX | lessons.md
OLD: [What's this?, 2015](https://searchresearch1.blogspot.com/2015/04/answer-whats-this.html)
NEW: [What's this?, 2015](https://searchresearch1.blogspot.com/2015/04/answer-whats-this.html); [Where on earth?, 2012](https://searchresearch1.blogspot.com/2012/05/answer-where-on-earth.html); [What's that thing on the horizon?, 2014](https://searchresearch1.blogspot.com/2014/03/comment-whats-that-thing-on-horizon.html)
WHY: [CITATION] "aircraft tail numbers" and the viewer "without smoothing" are not in the three cited posts; they come from these two posts — evidence: data/text/6336498557656911500.txt "tail registration number … [ “DQ-TRI” ]"; data/text/3234443486408647189.txt "doesn't smooth the image too much as you zoom"

=== FIX | lessons.md
OLD: such as veteran tombstone emblems or regional flags.
NEW: such as veteran tombstone emblems.
WHY: [MINOR] None of the cited sources has a flag category search; only the tombstone-emblem catalogue (Winged heart, 2011) is supported — evidence: data/text for the 2011, 2015 and 2021 posts cited (no "flag")

=== FIX | lessons.md
OLD: A live-crop tool lets you run dozens in under a minute.
NEW: A live-crop tool lets you try many crops very quickly.
WHY: [HEDGE] The 2018 Bing post says only that you can "very quickly search through many cropped versions" and that one search took about 5 seconds; "dozens in under a minute" is not stated — evidence: data/text of "New search-by-image method on Bing, 2018"

=== FIX | lessons.md
OLD: led to a Washington National Cathedral service booklet that showed
NEW: led to a PDF on the Washington National Cathedral's website, about Pentecost 2022, that showed
WHY: [MINOR] The post calls it a page about Pentecost in 2022 (a PDF on cathedral.org), not a service booklet — evidence: data/text of "Who designed this stained glass?, 2026", "a page about Pentecost in 2022"

=== FIX | lessons.md
OLD: adds that there may be value in collecting the same footage from different platforms, because it may be presented differently on each.
NEW: adds that it can be worth saving the same clip from more than one platform, since each platform may show it differently.
WHY: [COPY] Near-verbatim run from the guide (all rights reserved) — evidence: distilled/rescreen2/raw/witness/community.pdf PDF p. 23

=== FIX | lessons.md
OLD: summarise what happened, and draw an accurate map of the scene, from the video alone?
NEW: say what happened and sketch a correct map of the place using only the video?
WHY: [COPY] Near-verbatim run from the field guide — evidence: distilled/rescreen2/raw/witness/fg.pdf PDF p. 64

=== FIX | lessons.md
OLD: Instead, transcribe locally with an open-source speech model such as OpenAI's Whisper (or whisper.cpp), which runs on your own computer.
NEW: Where the recording is sensitive, prefer a transcription tool that runs on your own computer.
WHY: [ERROR] Whisper and whisper.cpp are not mentioned in any source cited here (nor as a tool anywhere in the SearchReSearch corpus); the named tools are unsourced additions — evidence: grep -i whisper over the three cited sources finds nothing; in data/text the word occurs only in the ordinary sense, never as the tool

=== FIX | lessons.md
OLD: and the results led to wrong conclusions.
NEW: and WITNESS warns that this may lead to inaccurate assessments.
WHY: [HEDGE] The sources state a risk, not an outcome, for the public detectors — evidence: distilled/rescreen2/raw/books/handbook.pdf p. 18 "may lead to inaccurate assessments"

=== FIX | lessons.md
OLD: wakes up with amnesia in a strange office.
NEW: wakes up with amnesia in a strange place.
WHY: [MINOR] The challenge says "a strange place"; that it was an office is part of the answer — evidence: data/text of the 1 Feb 2012 challenge post

=== FIX | lessons.md
OLD: - Lens refusing to identify faces (2026): [still works]. This is deliberate.
NEW: - Lens refusing to identify faces (2026): [still works]. Russell wrote in February 2026 that Lens does badly with faces, mostly to protect privacy, though it will identify famous people.
WHY: [HEDGE] "Refusing" and "deliberate" overstate the post, which says Lens does a poor job with faces "mostly to preserve individual privacy" and still identifies famous people — evidence: data/text of "Be careful about using image search…, 2026"

=== NOTE
Digital Witness is not available, so eight citations in this slice could not be checked: line 277 (mirrored missile-launcher photo), 295 (StopFake staged video), 311 (Harrods), 323 (Amnesty students, child in polka-dot trousers), 341 (ch. 7), 365 (two citations: Cameroon BIR; courts), and tool note 508 (InVID). The other sources cited on those lines were checked and support the rest of each item.

=== NOTE
Line 333 / line 1314 (outside this slice): the Whisper / whisper.cpp recommendation also appears at line 1314, equally unsourced. The FIX above covers only line 333; the reviewer of that chapter or the merger should treat 1314 the same way. If the user wants the tool named, it needs an approved source.

=== NOTE
Line 325 (TikTok timestamps): the details about `createTime`, deriving the upload time from the video ID, the account `createTime`, and the `date -r` / `date -d` commands are not in the cited Bellingcat guides. The 2022 guide recommends its own timestamp tool and shows "createtime" and "playcount" in a caption. These details rest on the guide's own test of 4 Dec 2026 recorded in the tool note at line 502. The text should say so plainly (e.g. "in our own test on 4 December 2026") or be cut back to what Bellingcat states.

=== NOTE
Status chips with no evidence in distilled/newsources/toolnotes_status.md or in a cited source later than the note's date; `[still works]` rests on earlier agents' knowledge and should be `[unverified]` unless someone tests them: line 482 (Lens date filter), 483 (Bing live-crop, 2018), 484 (Yandex, 2019; "access and coverage vary by region" is also unsourced), 490 (Shapecatcher), 491 (WhatTheFont), 494 (copy-text tools). Line 488 (FotoForensics): the Bellingcat toolkit only lists it. Line 485 (TinEye oldest-first sort) is supported by WITNESS's 2025 guide (community.pdf PDF pp. 85–86). All other chips match toolnotes_status.md, including the three changes proposed there (Visual matches, OSMP, InVID).

=== NOTE
Tool-note details not in the cited source: line 498 "Google Podcasts ... has since closed" is not in the 2022 post (own knowledge; keep only if the user accepts it, or cut). Line 508 (InVID) lists Twitter among its features; the toolkit snapshot says its Twitter features may no longer work. Line 492 (FIRMS): the toolkit snapshot carries a caveat about funding lapses that the note omits.

=== NOTE
Citation form: WITNESS library citations in this chapter use PDF page numbers, not printed ones (Community-based Approaches printed p. 64 = PDF p. 70; the Nepal report PDF pp. 10–11 = printed pp. 19 and 21). The pages are right as PDF pages; the labels just say "p." Consider "PDF p." as for Digital Witness.

=== NOTE
Line 293: "In 2026 Google Lens and Gemini disagreed ... the photo's EXIF showed where it was taken" is supported by the Feb 2026 post. Line 289 has many examples in one item; all checked ones (2015 sign, 2011 emblem, Quiztime Berlin flats, OSINTme vest graphic) match their sources.

## Coverage

- Items in slice: 85 (46 techniques, 8 worked cases, 31 tool notes).
- Checked against at least one opened source: 85. SearchReSearch via data/text; Bellingcat, WITNESS, Quiztime, Nixintel, OSINTme, Dutch OSINT Guy, Digital Digging, Verification Handbook, Caulfield, Al Jazeera, Exposing the Invisible and the Berkeley Protocol via local copies or pages fetched to distilled/review3/raw/img/.
- Fully supported with no change: 66. With a FIX: 12 (lines 281, 285, 287, 289, 293, 299, 323, 333, 337, 345, 372, 487). With a NOTE only: 7 (325 and six tool-note chips/details).
- Fixes by tag: ERROR 2, CITATION 3, HEDGE 3, COPY 2, MINOR 4 (14 blocks).
- Not verifiable: the eight Digital Witness citations (book not supplied); currency of tools was not tested live, per the brief, so chips were compared only with toolnotes_status.md and dated sources.
- No conflicts with the Berkeley Protocol found; all `[[...]]` links in the slice name existing titles as far as checked by grep.
