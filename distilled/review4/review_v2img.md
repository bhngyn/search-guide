# Second-pass review: Images & video (key `v2img`, lessons.md lines 267–513)

=== FIX | lessons.md
OLD: General web search covers podcasts poorly.
NEW: General web search finds many podcasts but does not cover them all.
WHY: [HEDGE] Overstated. The 2022 post says an ordinary search for [ocean tides podcast] turns up dozens, that Google Podcasts found fewer than "regular old Google search", and concludes only that Google "doesn't have perfect coverage" — evidence: data/text/5796557025425718421.txt, lesson 1 "Google is good, but it doesn't have perfect coverage of all the possible audio"

=== FIX | lessons.md
OLD: Automated comparison tools only help when the lighting and season match.
NEW: Automated comparison tools help only when the two images are already fairly similar. On aerial images taken at different times, they often mark almost everything as changed.
WHY: [ERROR] "Lighting and season" is not what the cited post says about comparison tools; it says that for aerial images "the differences are often everywhere" and the tools suit images that are "fairly similar" (season is mentioned only for Google Earth Timelapse) — evidence: data/text/5786330792861221096.txt line 101

=== FIX | lessons.md
OLD: In one experiment in mid-2026, he had ChatGPT make a picture of a fictional Amsterdam street.
NEW: In an experiment he published in June 2026, he had ChatGPT make a picture of a fictional Amsterdam street.
WHY: [ERROR] The post is dated 8 June 2026 and does not say when the experiment was run; "mid-2026" is the publication date presented as the test date — evidence: distilled/rescreen2/raw/osint/dog/text/the-amsterdam-street-that-never-existed.txt, DATE line

=== FIX | lessons.md
OLD: The test used one model, in mid-2026.
NEW: The test used one model, and the post was published in June 2026.
WHY: [ERROR] Same point as the technique at line 301: the source gives a publication date (8 June 2026), not a test date — evidence: the-amsterdam-street-that-never-existed.txt, DATE line

=== FIX | lessons.md
OLD: the AI tool redrew the scene while adding its notes, and added a street sign that had not been there.
NEW: the AI tool redrew the scene while adding its notes, and the redrawn version appeared to add or strengthen a street sign that the original did not clearly show.
WHY: [HEDGE] Dekens hedges: the original "did not clearly show the same street sign, but the annotated version appeared to introduce or strengthen one". The worked case (step 3) already keeps this hedge; the technique dropped it — evidence: the-amsterdam-street-that-never-existed.txt, section "The annotated version"

=== FIX | lessons.md
OLD: He recommended four steps: preserve the original, list the clues in an anchor table, reverse-search the image and crops of it, and compare with street-level imagery.
NEW: The steps he recommended include these: preserve the original, list the clues in an anchor table, reverse-search the image and crops of it, and compare with street-level imagery.
WHY: [ERROR] The post's workflow has about ten steps (also: check provenance first, separate soft cues from hard anchors, test urban logic, use AI carefully, use confidence language, document what failed), not four — evidence: the-amsterdam-street-that-never-existed.txt, section "The new OSINT workflow"

=== FIX | lessons.md
OLD: He compared this problem with the new chat's answer. The new chat had built
NEW: The new chat's answer had a similar fault. The new chat had built
WHY: [CLARITY] "This problem" has no clear referent, and the post does not describe Dekens making such a comparison; it only reports that the new chat relied on a sign the image does not contain — evidence: the-amsterdam-street-that-never-existed.txt, section "The danger of expert-sounding wrong answers"

=== FIX | lessons.md
OLD: In 2014 a shoe lay beside rocket debris in Syria. By shoe-size charts the shoe was 23 to 28 cm long, which gave the rocket's rough width. A tourist's high-resolution photos from a Russian military museum confirmed the match.
NEW: In 2014 Eliot Higgins, Bellingcat's founder, studied a video of rocket debris in Syria in which a shoe lay beside the debris. Shoe-size charts suggested the shoe was roughly 23 to 28 cm long, and the rocket was a little wider than the shoe. That narrowed the candidates to a rocket 300 mm wide. A tourist's high-resolution photos from a Russian military museum then showed the small details that confirmed the match.
WHY: [HEDGE] [CLARITY] The source says "roughly 23-28cm" and that the munition was "a little wider than that"; the guide dropped "roughly" and equated the shoe with the width. The example also did not say who did it or what was matched — evidence: distilled/review3/raw/img/arms-identification-with-wikipedia-holiday-photographs-and-shoe-size-conversion-charts.txt lines 21–23, 43, 46–50 ("the diameter of the rockets, 300mm")

=== FIX | lessons.md
OLD: tells you the software is old, not the footage, because the pilots may simply have avoided updates.
NEW: tells you the software is old. The footage may be old too, but it need not be, because pilots may have avoided updates on purpose.
WHY: [HEDGE] The guide rules out old footage; the source keeps both explanations open ("While it's possible this account is simply posting old footage, another explanation is that fighters can intentionally avoid updating") — evidence: distilled/review3/raw/img/identifying-small-drones-from-screenshots-and-displays.txt line 77

=== FIX | lessons.md
OLD: TikTok later removed the account. Bellingcat had already archived the account.
NEW: The account was later removed from TikTok. Bellingcat had already archived it.
WHY: [MINOR] The guide says only that the account "has since been removed from TikTok"; it does not say who removed it — evidence: distilled/review3/raw/img/how-to-investigate-tiktok-using-tiktok-ukraine-research.txt lines 69, 76

=== FIX | lessons.md
OLD: to listen for rhythm, grammar and word choice.
NEW: to listen for rhythm and grammar.
WHY: [MINOR] "Word choice" is an added list item; the source says the linguist "identified speech rhythms and grammatical features" — evidence: distilled/review3/raw/img/five-things-2025-taught-us-about-ai-deception-and-detection.txt line 47

=== FIX | lessons.md
OLD: such as when an aircraft was bought or when an operator went bankrupt.
NEW: such as when an aircraft was bought or when an operator went out of business.
WHY: [MINOR] The post says Air Fiji "went out of business in 2009", not that it went bankrupt — evidence: data/text/6336498557656911500.txt lines 51–52

=== FIX | lessons.md
OLD: Check the file name, alt text (the text description attached to an image on a web page), tooltip and EXIF metadata first.
NEW: Check the file name, tooltip and EXIF metadata first.
WHY: [MINOR] Alt text is an added list item: the cited posts name the image file name, the hover tooltip (TITLE tag) and EXIF, and none mentions alt text — evidence: data/text/5210733285940647437.txt ("roll-over information or in the image file name"); grep -i "alt" finds nothing relevant in the three cited posts or the two WITNESS guides' cited pages

=== FIX | lessons.md
OLD: the Macaulay Library at the Cornell Lab of Ornithology holds recordings
NEW: the Macaulay Library holds recordings
WHY: [MINOR] The cited post lists the Macaulay Library only as "Wildlife sounds"; the Cornell Lab is not mentioned (added from outside the source) — evidence: distilled/rescreen2/raw/osint/dog/text/audio-osint.txt, section "Animals"

=== FIX | lessons.md
OLD: sent a wall of ice, rock and water down the Bhote Koshi and Trishuli valleys. Within hours, social media filled with footage of the disaster. A WITNESS report says some of it was real and a great deal of it was not.
NEW: sent ice, rock and water down the Bhote Koshi and Trishuli valleys. Footage said to show the disaster spread on social media within hours. A WITNESS report says that some of this footage was real and much of it was not.
WHY: [COPY] Three sentences taken almost word for word from the report's opening ("sent a wall of ice, rock and water down the Bhote Koshi and Trishuli valleys … Within hours, social media filled with footage of the disaster. Some of it was real. A great deal of it was not.") — evidence: distilled/review3/raw/img/wit/nepal.pdf PDF p. 3

=== FIX | lessons.md
OLD: because the colours of trees, buildings and trucks shift partway through the clip.
NEW: because trees, buildings and trucks change colour partway through it.
WHY: [COPY] Twelve-word run copied from the report ("because the colours of trees, buildings and trucks shift partway through the clip") — evidence: nepal.pdf PDF p. 13

=== FIX | lessons.md
OLD: On a compilation of three clips shared as security-camera footage, one tool rated the first clip over 89% likely to be AI and the second 54.9%, and could not reach a view on the third. Another outlet ran what appears to be the same compilation through a different tool and got more than 99%.
NEW: One detection tool was run on a compilation of three clips that had been shared as security-camera footage. It rated the first clip over 89% likely to be AI and the second 54.9%, and gave no verdict on the third. A different tool, used by another outlet on what appears to be the same compilation, gave more than 99%.
WHY: [COPY] Two sentences follow the report almost word for word ("could not reach a view on the third. Another outlet ran what appears to be the same compilation through a different tool and got more than 99%"); the rewrite keeps every figure and the hedge "appears" — evidence: nepal.pdf PDF p. 8

=== FIX | lessons.md
OLD: Shayan Sardarizadeh, a journalist at BBC Verify who was repeatedly asked whether the clip was AI, treated it as a view of a real place that could be found.
NEW: Shayan Sardarizadeh, a journalist at BBC Verify, was asked many times whether the clip was AI. He treated it as a view of a real place that could be found.
WHY: [COPY] [CLARITY] "who was repeatedly asked whether the clip was AI" is copied from the report; splitting the sentence also makes it easier to read — evidence: nepal.pdf PDF p. 13

=== FIX | lessons.md
OLD: His analysis concluded that the colour shift appears to be an artefact of how the clip was captured from playback software.
NEW: He concluded that the colour shift was probably a side effect of recording the clip from playback software.
WHY: [COPY] Copied sentence ("His analysis concluded the colour shift appears to be an artefact of how the clip was captured from playback software"); the rewrite keeps the hedge — evidence: nepal.pdf PDF p. 13

=== FIX | lessons.md
OLD: WITNESS calls it among the most important authentic evidence of the disaster.
NEW: WITNESS calls it "among the most important authentic evidence of the disaster".
WHY: [COPY] These nine words are the report's own; mark them as a short attributed quote — evidence: nepal.pdf PDF p. 13

=== FIX | lessons.md
OLD: one with an on-screen timestamp that stayed fixed while the scene and the camera angle changed.
NEW: in one of them the on-screen timestamp did not move although the scene and the camera angle did.
WHY: [COPY] Near-verbatim run ("a timestamp that stayed fixed while the scene and camera angle changed around it") — evidence: nepal.pdf PDF p. 13

=== FIX | lessons.md
OLD: AFP ran the most viral fake through Google's SynthID detector, which confirmed that it came from Google's tools.
NEW: AFP checked the most widely shared fake with Google's SynthID detector, and the detector confirmed that Google's tools had made it.
WHY: [COPY] Near-verbatim ("AFP ran the most viral fake … through Google's SynthID detector, which confirmed it came from Google's tools") — evidence: nepal.pdf PDF p. 10

=== FIX | lessons.md
OLD: and several were fooled by ordinary handling, such as a crop or a photograph of a screen.
NEW: and several failed after everyday changes to a file, such as cropping it or photographing it on a screen.
WHY: [COPY] Near-verbatim ("Several were fooled by ordinary handling, a crop or a photograph of a screen") — evidence: nepal.pdf PDF p. 10

=== FIX | lessons.md
OLD: a device for switching back and forth between a pair of images to spot changes.
NEW: a device that shows two images in quick alternation so that any change stands out.
WHY: [COPY] Nine-word run from the post ("switch back and forth between a pair of images") — evidence: data/text/5725469268355429771.txt

=== FIX | lessons.md
OLD: which at that time searched the captions of major news programmes aired after 2009.
NEW: whose search at that time covered the captions of the main news programmes broadcast after 2009.
WHY: [COPY] Close to Caulfield's sentence ("search the captions of major news programs that aired after 2009"). Low priority, since the book is CC BY 4.0 — evidence: distilled/newsources/raw/caulfield/webliteracy.pdf PDF p. 187 (printed p. 177)

=== FIX | lessons.md
OLD: The same WITNESS guide notes that TinEye's
NEW: WITNESS's 2025 verification guide notes that TinEye's
WHY: [CLARITY] "The same" refers to nothing inside this item (the guide is introduced only in the item before it); each item must stand alone — evidence: distilled/prose/STYLE_BRIEF.md, "every item must make sense on its own"; community.pdf PDF pp. 85–86 supports the claim

=== FIX | lessons.md
OLD: Ask whether it captured everything in the image, and tell it to write
NEW: Ask the AI tool whether it captured everything in the image, and tell it to write
WHY: [CLARITY] "It" has no referent: the sentences before use the plural "they" for AI assistants and overviews — evidence: STYLE_BRIEF.md item 4 (loose references)

=== FIX | lessons.md
OLD: In an example from a 2024 guide for judges and fact-finders, written by ten authors, among them Alexa Koenig, and published in WITNESS's library, the University of Essex's Digital Verification Unit checked a video of an event at the Lekki Tollgate in Nigeria.
NEW: A 2024 guide for judges and fact-finders gives an example. The guide was written by ten authors, among them Alexa Koenig, and is published in WITNESS's library. In the example, the University of Essex's Digital Verification Unit checked a video of an event at the Lekki Tollgate in Nigeria.
WHY: [CLARITY] One 43-word sentence with three nested clauses before its subject; split into three, no fact changed — evidence: STYLE_BRIEF.md item 6; judges.pdf PDF p. 16 supports the content

=== FIX | lessons.md
OLD: Try several crops quickly. A live-crop tool lets you try many crops very quickly.
NEW: Try several crops. A live-crop tool, like the one Russell described on Bing in 2018, lets you try many crops very quickly.
WHY: [CLARITY] The two sentences repeat each other, and "live-crop tool" is not explained; the cited 2018 post is about Bing's crop tool — evidence: data/text/4432120164941021263.txt ("When you select the crop tool, the UI changes to let you do live cropping")

=== FIX | lessons.md
OLD: Marek Tuszynski's 2020 chapter in the Kit calls that association wrongful.
NEW: Marek Tuszynski's 2020 chapter in Exposing the Invisible: The Kit, a guide from Tactical Tech, calls that association wrongful.
WHY: [CLARITY] "The Kit" is not explained anywhere in this item — evidence: CLAUDE.md citation form for Tactical Tech; distilled/newsources/raw/eti/signs-symbols.txt line 78 ("By Marek Tuszynski"), line 895 ("Published March 2020")

=== NOTE
Line 487, tool note "Lens refusing to identify faces (2026): [still works]". After the first-pass fix the label and chip no longer fit the body: the body says Lens "does badly with faces" and still identifies famous people, so it does not refuse, and "[still works]" attached to "doing badly" reads oddly. Suggested label: "Lens on faces (2026): [unverified]." followed by the existing sentence. I did not write this as a FIX because it changes a chip.

=== NOTE
"Nico Dekens, a former Dutch law-enforcement intelligence analyst" (line 301, and seven more places outside this slice: 1153, 1322, 1436, 1438, 1444, 1460, 1746) is not in the Amsterdam post. Line 454 calls him "a Dutch open-source intelligence trainer", which the post supports ("OSINT training"). I did not find the law-enforcement description in the post cited at line 301; a quick grep finds "law enforcement" in other Dutch OSINT Guy posts, but I did not confirm a biography there. The coordinator dropped a similar unsourced gloss for InformNapalm in the first pass; decide once for all eight places.

=== NOTE
Line 454–459, Amsterdam case, step 2 (Key step): "He listed the hard anchors the image offered. He found very few, and none of them tied the scene to one place." The post supports "very few hard anchors" and "lacked strong verifiable anchors"; it does not show Dekens listing the image's anchors one by one, and "none of them tied the scene to one place" is the guide's inference. It is a fair reading, so I left it; soften to "He found very few hard anchors" if the coordinator wants a strict match. Step 1 attributes the soft-cue/hard-anchor split to ChatGPT; in the post that section is written in Dekens's own voice after summarising ChatGPT's answer, so "Dekens split the clues" would be at least as accurate.

=== NOTE
Line 289: the sentence "Small changes in wording can change which images you see." sits between the Quiztime Berlin example and the Europol example, but it is the OSINTme volunteer's point (vintage/retro), which the item states again later ("So try synonyms…"). Deleting it would remove a repetition and nothing else. Left as a NOTE because it is a deletion.

=== NOTE
Line 323: "note in your log that the file is a screen recording and not the platform's file" is the guide's own advice; WITNESS's 2021 guide (PDF pp. 5, 8) recommends screen recording but says nothing about logging it. It is sound method advice and consistent with the Collecting chapter, so no FIX.

=== NOTE
Copying: the Nepal report is quoted closely in several more places than the first pass found (eight FIX blocks above for lines 349 and 468–477). Two short runs remain that I judged acceptable: "The Associated Press published the footage" (line 471) and "drone footage … confirmed that the structure had been destroyed" (line 472). Line 295 "Be cautious with video that is of low quality or was filmed in low light" is close to the field guide's "Be cautious of video of low quality or low light" but is under eight consecutive words.

=== NOTE
Still not verifiable here (Digital Witness not in the container), same eight citations as the first pass: lines 277, 295, 311, 323, 341, 365 (two) and tool note 508. I checked these sentences only for internal consistency. Tool notes at lines 482–496 that carry no citation (colour filters, Bing live-crop, Yandex, TinEye, ImageEdited, GifMaker, Shapecatcher, WhatTheFont, FIRMS, FrameFinder, copy-text tools, shelf OCR, LLM transcripts) could not be traced to a source sentence; their chips follow the user's decision of 2026-12-06. The first-pass NOTE on "Google Podcasts … has since closed" (line 498, not in the 2022 post) still stands.

## Coverage

- Items in slice: 85 (46 techniques, 8 worked cases, 31 tool notes), plus the chapter introduction.
- Checked sentence by sentence against the opened source: 45 of 46 techniques, all 8 cases (all fields and steps), and the 16 tool notes that carry a citation. Sources read: SearchReSearch posts in data/text; Bellingcat, techpolicy.press and blog.witness.org pages saved in distilled/review3/raw/img/; WITNESS PDFs (community, judges, field guide, immigration, downloading, aftermath, tips, TRIED, things, Nepal) by PDF page; Verification Handbook 2; Caulfield PDF; Al Jazeera handbook; Berkeley Protocol p. 57 and p. 64; Exposing the Invisible; Dutch OSINT Guy, OSINTme, Quiztime, Nixintel and Digital Digging local copies. Nothing was fetched.
- Checked by keyword search only, not line by line: "Zoom to full resolution and read everything" (line 299; five posts, first-pass fix already applied), parts of "Crop to the part other people photograph" (281) and "Search video for moving things" (329), and the general-advice sentences in items 285 and 303.
- Fixes: 30 blocks. By tag: ERROR 4, HEDGE 4 (one shared with CLARITY), MINOR 5, COPY 11 (one shared with CLARITY), CLARITY 6 on their own plus 2 shared.
- Items with no change needed: 62.
- Not verifiable: the eight Digital Witness citations; the 15 uncited tool notes; tool currency (no live tests, per the brief).
- No new conflict with the Berkeley Protocol found. Each error was grepped across the whole guide; none of the wrong claims recurs outside this slice (the "mid-2026" date occurs twice, lines 301 and 454, both fixed above).
