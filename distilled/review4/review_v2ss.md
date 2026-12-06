# Review v2ss — second pass, lines 1542–1845 (Sensemaking & the research process; Working safely & ethically)

=== FIX | lessons.md
OLD: [How much DO we know about history?, 2019](https://searchresearch1.blogspot.com/2019/07/answer-how-much-do-we-know-about.html); [Digital Witness, ch. 15 (Koenig, Freeman), 2020, PDF p. 573]
NEW: [How much DO we know about history?, 2019](https://searchresearch1.blogspot.com/2019/07/answer-how-much-do-we-know-about.html); [Pulling together information about the geography of Hawai'i, 2016](https://searchresearch1.blogspot.com/2016/08/answer-pulling-together-information.html); [When do you need to provide context?, 2020](https://searchresearch1.blogspot.com/2020/03/answer-when-do-you-need-to-provide.html); [Digital Witness, ch. 15 (Koenig, Freeman), 2020, PDF p. 573]
WHY: [CITATION] "Define the question before you search" gives "remote" and "country" as terms to define, but neither example is in the three SearchReSearch posts the item cites. They come from two posts it does not cite — evidence: data/text/5286521006973601505.txt ("most remote" defined by distance from a city of over 100K) and data/text/2343485996257732005.txt line 35 ("what's the definition of 'country'?"). Both URLs are in data/posts.json.

=== FIX | lessons.md
OLD: Russell says that adults often do much the same.
NEW: Russell says there is a fair amount of evidence that adults do much the same.
WHY: [HEDGE] The post does not say "often"; it says there is evidence — evidence: data/text/8079942630170759090.txt line 45, "there is a fair bit of evidence that adults basically do much the same thing".

=== FIX | lessons.md
OLD: Second, Reuters used satellite images of cemeteries growing during a conflict.
NEW: Second, satellite images that show cemeteries growing quickly during a conflict can back up an estimate of the scale of deaths; the post points to a Reuters video as an example.
WHY: [MINOR] The post does not say Reuters made an estimate this way. It says rapid growth of burial grounds seen on satellite imagery can be examined to corroborate the scale of deaths, and refers to a Reuters video — evidence: distilled/rescreen2/raw/osint/osintme/text/2023_10_31_* (Halloween post) line 38.

=== FIX | lessons.md
OLD: The German magazine Der Spiegel has a department of roughly 70 fact-checkers
NEW: In 2015 the German magazine Der Spiegel had a department of roughly 70 fact-checkers
WHY: [DATED] The staff figure is from the 2015 handbook and is given in the present tense — evidence: distilled/newsources/raw/vh12/VH2.txt line 1425, "It employs roughly 70".

=== FIX | lessons.md
OLD: has collected footage of violence against protesters in Sudan since December 2018
NEW: has gathered digital documentation of human rights violations in Sudan since December 2018
WHY: [MINOR] The handbook describes the collection more broadly than footage of violence against protesters — evidence: distilled/rescreen2/raw/books/handbook.pdf p. 21, "has been gathering digital documentation ... evidence of human rights violations".

=== FIX | lessons.md
OLD: The court's side of this is set out in a 2024 guide for judges and fact-finders, written by ten authors, among them Alexa Koenig, and published in WITNESS's library, which lists what to look for in an investigator's report.
NEW: The court's side of this is set out in a 2024 guide for judges and fact-finders. It was written by ten authors, among them Alexa Koenig, and is published in WITNESS's library. The guide lists what to look for in an investigator's report.
WHY: [CLARITY] As written, "which lists" attaches to "WITNESS's library", not to the guide; three sentences remove the ambiguity. No fact changed.

=== FIX | lessons.md
OLD: Russell posted one week of his own track as a puzzle
NEW: Russell posted about six days of his own track as a puzzle
WHY: [CONFLICT] The worked case on the same posts (line 1686) says "about six days from 22 November 2014", and the posts give day values from 0 to about 5.6; neither post says "one week". No other place in the guide says "one week" of this track.

=== FIX | lessons.md
OLD: This mixed subjects from old cases with private contacts.
NEW: This can mix the new contacts with subjects from the last case, or with the investigator's private contacts.
WHY: [MINOR] The post gives two separate kinds of contamination, joined by "or", not one mixture of both — evidence: distilled/rescreen2/raw/osint/osintme/text/2022_01_17_* (opsec fails), "Contamination of data – be it with details of targets from the last case ... or with the investigator's private contacts".

=== FIX | lessons.md
OLD: A blue check on X shows a paid subscription, not a checked identity.
NEW: A blue check on X generally shows a paid subscription, not a checked identity.
WHY: [HEDGE] The source says "generally" — evidence: Dutch OSINT Guy phishing post (distilled/rescreen2/raw/osint/dog/text/) line 25, "generally indicates an active Premium subscription and does not mean ... ID verified".

=== FIX | lessons.md
OLD: check who the developer is, whether they are reputable, and whether they are vulnerable in any way
NEW: find out who developed it, whether that developer has a good reputation, and whether the developer is vulnerable in any way
WHY: [COPY] The clause follows the source almost word for word — evidence: distilled/rescreen2/raw/witness/arch.pdf p. 71, "Check who the app developer is, whether they are reputable, and if they are vulnerable in any way".

=== NOTE
Digital Witness is not available, so every sentence that rests only on a Digital Witness citation in this slice is unverified in this pass too. The items are the same ones listed as unverifiable in distilled/review3/review_sen.md and review_saf.md; nothing new was added to or removed from that list.

=== NOTE
"Estimate deaths from the records they leave." Two things are the guide's own and not in the OSINTme post: the closing caution that a death notice names relatives and addresses and should not be used to map a family (the post only says a redacted obituary shows a wealth of details), and the year "2022" for the invasion (inferred from the title of the article the post links). Both are reasonable; flagged so the user can decide whether to mark the caution as the guide's own advice.

=== NOTE
"Reduce the impact of graphic material." The sentence "He is not a clinician" is not stated in the Dekens post, which says only that the tips come from more than 20 years in law enforcement. It is a fair inference and a useful hedge, but it is the guide's wording, not the source's.

=== NOTE
"Confirm a fact ..." "at least three routes" is the guide's own number (the first pass already noted this). In the horizon example the post credits a named reader (Don Norman) with pointing out the error; the guide's "another reader" is accurate.

=== NOTE
Case "phone track": "about six days" is worked out from the day values in the posts (day 0 = 22 November 2014, last point about day 5.6); the posts do not state a length. The FIX above brings the technique at line 1724 into line with the case.

=== NOTE
Tool notes "Link previews in messaging apps", "Genymotion" and "Isolated research browsers" match their sources (Bellingcat 2019 URL-previews article incl. the 5 January 2019 Skype update; Bellingcat Android emulator guide; OSINTme 2026 browsers post). Present behaviour of these tools was not tested, as the brief requires.

## Coverage

- Items in slice: 99. Sensemaking: 37 techniques, 4 worked cases, 14 tool notes. Working safely & ethically: 37 techniques, 3 worked cases, 4 tool notes.
- Items checked sentence by sentence against a cited source: all items with at least one available source. Not fully re-read in this pass (first-pass verdict relied on, spot-checked only): Kit dorking item, OSINTme Bank of Ireland example, WITNESS safety7 pp. 3–4, the Bellingcat 2018 and 2022 trauma articles.
- Fixes: 10. CITATION 1, HEDGE 2, DATED 1, MINOR 3, CONFLICT 1, COPY 1, CLARITY 1. ERROR 0.
- First-pass findings in review_sen.md and review_saf.md were re-checked where the text is still in the guide; none needed reversing, and no COORD.md decision is re-proposed.
- Not verifiable: all Digital Witness sentences (book not available); current behaviour of tools in dated tool notes (no live testing); tool notes with no citation.
- No pages were fetched; nothing was added under distilled/review4/raw/.
