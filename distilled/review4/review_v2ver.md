# Second-pass review: core habits and Verification & provenance (key v2ver)

Slice: `distilled/review4/lessons.md` lines 5–266.

=== FIX | lessons.md
OLD: Real footage with a false date or place passes many checks, including AI-image detection.
NEW: Real footage with a false date or place passes many basic checks, including AI-image detection.
WHY: [HEDGE] the source limits the claim to basic checks — evidence: distilled/rescreen2/raw/osint/dog/text/evidence-poisoning-*.txt line 281, "real material passes many basic verification checks".

=== FIX | lessons.md
OLD: such as a false attribution, the wrong century or a monument that does not exist
NEW: such as a false attribution, the wrong century or a wrong number
WHY: [ERROR] no cited post has a monument that does not exist. The 2013 post is a poem credited to the wrong man (data/text/1911643895970618346.txt lines 97–109); the 2025 post is 18th-century Prussia, not 19th-century Germany (data/text/7554036427706337517.txt line 18); the 2020 post is a wrong passenger count in the question (data/text/5727123306258798623.txt line 16, "Sorry about the typo in the number of passengers: it was never 109"); the 2012 post is the single-finder assumption (data/text/5903092020996493011.txt line 44). Not repeated elsewhere in the guide.

=== FIX | lessons.md
OLD: with words like *hoax*, *fraud*, *debunk* or *fact check*
NEW: with words like *hoax*, *fraud* or *fact check*
WHY: [MINOR] "debunk" is not a query word in any of the three cited posts. They give "hoax", "credible" and "fraud" (data/text/907150022823503295.txt line 22) and "fact check" (data/text/4760411079690180382.txt line 78); "debunks" appears once, describing the AFP fact-check site (907150022823503295.txt line 24), not as a search term.

=== FIX | lessons.md
OLD: per acre versus per fish, feet versus metres, or a rate per 10,000 versus a percent
NEW: per acre versus per fish, US versus Imperial measures, or a rate per 10,000 versus a percent
WHY: [ERROR] no cited post has a feet/metres discrepancy (the cited posts mention feet and metres only as paired conversions). The unit mismatch in the cited sources is US cups versus the Imperial gallon — evidence: data/text/7435362308042506854.txt lines 46–47 ("check your units"). Not repeated elsewhere in the guide.

=== FIX | lessons.md
OLD: for example national level vs. state level, or all fields vs. a subset.
NEW: for example national level vs. state level.
WHY: [ERROR] national vs. state is supported (data/text/5453532570432184882.txt line 95: the figures were for the whole country, not California). "All fields vs. a subset" is not: the NSF/Census gap in data/text/7495563219005486918.txt is left unexplained there ("haven't yet figured out why they're so different"), and no other cited post gives that cause.

=== FIX | lessons.md
OLD: A large fireball shows that fuel is burning, not how powerful the blast was.
NEW: A large fireball does not necessarily mean a powerful blast: burning fuel can make a large fireball with little blast pressure.
WHY: [HEDGE] the source says size "does not necessarily indicate the blast's power" and gives petrol set off by a small charge as an example; it does not say every large fireball is burning fuel — evidence: distilled/review3/raw/ver/www-bellingcat-com-resources-2026-03-30*.txt line 58.

=== FIX | lessons.md
OLD: Run the same prompt again, because the answers change from run to run.
NEW: Save the answer you are checking, because the same prompt gives a different answer on another run.
WHY: [ERROR] no cited post advises rerunning the prompt as a check. The source draws the opposite instruction from the same fact: capture the answer, because you cannot rely on asking again — evidence: data/text/2071970827312699140.txt line 65 ("You cannot rely on 'I'll just ask the AI again later,' because the model's non-deterministic nature guarantees a different response"). The other five cited posts do not mention rerunning (data/text/2047443825276388131.txt line 74 says asking the model again is not verification). Not repeated elsewhere in the guide.

=== FIX | lessons.md
OLD: The caption said that pro-Russian separatists had fired on the post.
NEW: The video's description said that, according to reports, pro-Russian separatists had fired on the post.
WHY: [HEDGE] the description was itself hedged — evidence: distilled/rescreen2/raw/bellingcat/art/2016-05-03_the-importance-of-osint*.txt line 14, description "Reports suggest the pro-Russian separatists fired on the Police checkpoint".

=== FIX | lessons.md
OLD: Leaked copies are often edited or re-encoded, which means saved again in a new format or quality, and that destroys the details you need to check.
NEW: Leaked copies may have been edited or re-encoded, which means saved again in a new format or quality, and that destroys the details you need to check.
WHY: [HEDGE] "often" is not in either source. Bellingcat reports one case (leaked calls edited to disguise a voice, so it asked for the unedited originals); the Protocol says platforms "often transcode" uploads, which the item states separately — evidence: distilled/review3/raw/ver/www-bellingcat-com-resources-2021-11-17-the-data-and-the-dossier-*.txt line 40; Berkeley Protocol p. 64, para. 184.

=== FIX | lessons.md
OLD: by comparing features such as buildings, mountain ranges, trees and minarets with satellite imagery
NEW: by comparing landmarks in the video, for example minarets, trees, buildings and mountain ranges, with satellite imagery
WHY: [COPY] the list and the words after it follow the source in the same order — evidence: distilled/newsources/raw/mnemonic/sa_about_full.txt line 1184, "visual references (e.g. buildings, mountain ranges, trees, minarets) with satellite imagery".

=== FIX | lessons.md
OLD: That figure traces back to the 1984 textbook, which gives no source.
NEW: The websites' 200-pound figure traces back to the 1984 textbook, which gives no source.
WHY: [CLARITY] "That figure" reads as Russell's own result in the sentence before (about 200 lb, from the 1996 study's 300 g a day). The figure that traces to the 1984 textbook is the 200-pound figure the websites repeat — evidence: data/text/6081426328310316004.txt lines 37 (Wikipedia's 200 pounds points to Thurman 1984) and 204–209 (Russell's own figure from Bruggemann). No fact changed.

=== FIX | lessons.md
OLD: In the post, SunCalc and Shadowmap gave times
NEW: In Russell's 2021 test, SunCalc and Shadowmap gave times
WHY: [CLARITY] the tool note names no post, so "the post" has no referent — evidence: data/text/7347510131919579637.txt lines 31, 38 and 62 (the 30-minute difference, SearchReSearch 2021).

=== NOTE
"WITNESS Africa's 2025 verification guide" (line 39; the same attribution is on lines 323 and 1718, outside this slice). The local PDF (distilled/rescreen2/raw/witness/community.pdf, "Version 1.1, 2025") does not contain the words "WITNESS Africa". The attribution may come from the WITNESS library page, which is not saved locally. Not changed; the coordinator may want to check it or shorten it to "WITNESS's 2025 verification guide" in all three places.

=== NOTE
Line 89: "an AI identified the species of a leaf". In the source the tool is Google Lens (data/text/4579911772678225794.txt); Russell himself calls it "the AI". Left as is.

=== NOTE
Line 83: "Researchers have found that content which stirs strong emotion spreads fastest" is close to Caulfield p. 8 but has no continuous run of eight words. Left as is.

=== NOTE
Tool notes (lines 257–265): chips match distilled/newsources/toolnotes_status.md and the COORD.md decisions ("About this result" and "past week" video filter unverified; Shadowmap changed; C2PA narrowed). The C2PA note matches distilled/review3/raw/ver/blog-witness-org-2025-03-tomorrows-great-digital-divide.txt lines 30 and 37. The RDAP and 2018 redaction facts come from the Bellingcat toolkit pages recorded in toolnotes_status.md lines 76–77, which the guide does not cite by design.

=== NOTE
First-pass fixes re-checked in the current text and found correct: survey-method wording, Medical Repository, "a second elephant" in the Juliet case, 33 mercenaries, "water of Lake Chad", "weeks around the event", and the citations added to lines 87 and 95.

=== NOTE
Domino's WhatsApp case (lines 228–239) checked step by step against distilled/rescreen2/raw/osint/osintme/text/ (2020-05-22 post): registration date, Namecheap, both scans, geoplugin redirect table, four further sites, Adidas page for India, randomuser.me reviews, user-agent share prompt and both of Makowski's guesses all match. Wagnergate case (lines 213–226) checked the same way against the Bellingcat article: no discrepancy.

## Coverage

- Items in slice: 12 habits, 1 chapter introduction, 52 techniques, 8 worked cases, 9 tool notes.
- Checked sentence by sentence against the cited sources: all 52 techniques, 7 of the 8 cases and all 9 tool notes, except the Digital Witness parts listed below. The habits and the introduction carry no citations; they were read for consistency with the techniques they link to and for clarity, and need no change.
- Fixes: 12. ERROR 4 (lines 75, 87 twice, 95); HEDGE 4 (lines 53, 93, 119, 121); COPY 1 (line 137); MINOR 1 (line 81); CLARITY 2 (lines 155, 260).
- For each error, the whole guide was searched for the same claim; none is repeated outside this slice.
- Not verifiable (Digital Witness is not in this container): the Digital Witness sentences in the techniques on lines 61, 91, 99, 111, 115 and 133; the whole technique on line 101; the whole Cameroon case (lines 241–253), which was read for internal consistency only.
- Not verifiable from local copies: the "WITNESS Africa" attribution (see NOTE). No pages were fetched in this pass.
