# Review: Verification & provenance (key `ver`, lessons.md lines 22–266)

=== FIX | lessons.md
OLD: In another case, a company survey gave no description of its methodology at all, and an email to the authors confirmed that it had none.
NEW: In another case, a company's survey report gave almost no description of its method beyond the number of drivers surveyed, and the authors replied by email that no other details of the method were available.
WHY: [ERROR] The post does not say the survey had no methodology; the report says how many drivers were surveyed, and the emailed reply was that no further methodological details were available — evidence: data/text/532476572661901524.txt lines 34–36 ("We surveyed more than 1,060 drivers"; "no other methodological details are available")

=== FIX | lessons.md
OLD: go to that source yourself. [Gemini has serious hallucinations, 2024](
NEW: go to that source yourself. [More on: Do not believe citations created by Gemini, 2024](https://searchresearch1.blogspot.com/2024/07/more-on-do-not-believe-citations.html); [Capture that content... or lose lots of great stuff, 2026](https://searchresearch1.blogspot.com/2026/07/searchresearch-71026-capture-that.html); [Gemini has serious hallucinations, 2024](
WHY: [CITATION] Two instructions in "Check AI output line by line" (watch for broken citation markers; answers change from run to run) are not in any of the four posts cited there. They are in two other posts already in data/posts.json — evidence: data/text/7371056113436975697.txt (reference numbers such as [1] with no citation behind them); data/text/2071970827312699140.txt line 65 (the model's non-deterministic nature gives a different response each time)

=== FIX | lessons.md
OLD: [Floods, floods, and history?, 2021](https://searchresearch1.blogspot.com/2021/09/searchresearch-challenge-9121-floods_17.html); [A war on pests?, 2021](https://searchresearch1.blogspot.com/2021/02/answer-war-on-pests.html)
NEW: [Floods, floods, and history?, 2021](https://searchresearch1.blogspot.com/2021/09/searchresearch-challenge-9121-floods_17.html); [A war on pests?, 2021](https://searchresearch1.blogspot.com/2021/02/answer-war-on-pests.html); [Who made it to the first Thanksgiving?, 2020](https://searchresearch1.blogspot.com/2020/12/answer-who-made-it-to-first-thanksgiving.html); [Parrotfish and sand production (part 2), 2013](https://searchresearch1.blogspot.com/2013/09/parrotfish-and-sand-production-part-2.html); [How much does it rain in Northern California?, 2012](https://searchresearch1.blogspot.com/2012/11/answer-how-much-does-it-rain-in.html)
WHY: [CITATION] Three examples in "When numbers disagree, find out why" (the 44, 50 or 53 people; the 200 or 2,000 pounds, per acre or per fish; 9999 standing for "not measured") come from posts that the technique does not cite — evidence: data/text/5727123306258798623.txt; data/text/6081426328310316004.txt; data/text/4399915935520946821.txt lines 113–114 ("9999 to denote 'rainfall not measured'")

=== FIX | lessons.md
OLD: but platforms differ in whether they keep or show the credentials after upload.
NEW: but it says that content without verifiable provenance should not be discredited for that reason alone.
WHY: [ERROR] The cited WITNESS article says nothing about platforms keeping or showing credentials after upload, and the toolkit snapshot has no evidence for it either — evidence: distilled/review3/raw/ver/blog-witness-org-2025-03-tomorrows-great-digital-divide.txt; distilled/newsources/toolnotes_status.md line 88

=== FIX | lessons.md
OLD: The liar's dividend is the advantage people gain by dismissing real evidence as made by AI.
NEW: People increasingly dismiss real evidence by claiming that AI made it.
WHY: [MINOR] The term "liar's dividend" and its definition are in neither cited source; the techpolicy.press article speaks of plausible deniability being used to dismiss real evidence — evidence: distilled/review3/raw/ver/ techpolicy.press five-things text ("Plausible deniability is increasingly used to dismiss real evidence")

=== FIX | lessons.md
OLD: In 1808 a journal reprinted the letter as genuine.
NEW: In 1808 the Medical Repository reprinted the letter as genuine.
WHY: [MINOR] The post describes the 1808 source as a book, "Medical Repository, Vol. 5", not as a journal; naming it avoids the label — evidence: data/text/8017225576186207504.txt ("the 1808 book 'Medical Repository, Vol. 5'")

=== FIX | lessons.md
OLD: Romeo's mate, Juliet,
NEW: a second elephant, Juliet,
WHY: [MINOR] The post does not call Juliet Romeo's mate — evidence: data/text/7671941047449553743.txt ("a smaller female, Juliet"; no statement that the two were mates)

=== FIX | lessons.md
OLD: In July 2020 Belarus arrested 33 Russian mercenaries in Minsk.
NEW: In July 2020 Belarus arrested 33 mercenaries in Minsk.
WHY: [MINOR] The article says "33 mercenaries" and names a Belarusian citizen among the group, so "Russian" for all 33 is not supported — evidence: distilled/review3/raw/ver/ Wagnergate text (2021)

=== FIX | lessons.md
OLD: over the open water of Lake Chad
NEW: over the water of Lake Chad
WHY: [MINOR] The article says the detections were predominantly over water and describes the lake as shallow and marshy; "open water" is not in the source — evidence: Bellingcat text on the Lake Chad fire script ("predominantly over water"; "shallow, marshy")

=== FIX | lessons.md
OLD: limit the search to its country domain and to the days after the event.
NEW: limit the search to its country domain and to the weeks around the event.
WHY: [MINOR] In the case's source Russell limited results to the past month, not to the days after the vote — evidence: data/text/5760445288698268889.txt (time filter set to the past month)

=== FIX | lessons.md
OLD: WHOIS and the newer RDAP are the two lookup systems that registries use to answer domain registration queries.
NEW: WHOIS was the lookup system that registries used to answer domain registration queries; RDAP has replaced the WHOIS protocol since January 2025.
WHY: [DATED] The guide's own status file records that RDAP replaced the WHOIS protocol in January 2025, so the two are no longer parallel systems — evidence: distilled/newsources/toolnotes_status.md line 76

=== FIX | lessons.md
OLD: Shadowmap: [unverified].
NEW: Shadowmap: [changed]: as of October 2026 its free version is fixed to today's date, and timing a shadow on a past date needs a paid plan.
WHY: [DATED] The toolkit snapshot records the free/paid change; the note presents the 2021 workflow (dating a past shadow) without it — evidence: distilled/newsources/toolnotes_status.md lines 51 and 71–73

=== NOTE
Tool note "SunCalc/Shadowmap", second point: if the fix above is applied, the Maps chapter line `- SunCalc, 2021: [still works]. Shadowmap, ShadowCalculator, FindMyShadow, 2017–2021: [unverified].` (lessons.md line 781, outside my slice) should carry the same Shadowmap status. If the chip vocabulary does not allow `[changed]` followed by a colon, keep `[unverified]` and add the sentence after it.

=== NOTE
Technique "Expect real footage to be called fake; show your working.": "WITNESS's forensic team" is, in the cited techpolicy.press article (Zuzanna Wojciak and shirin anlen, 16 December 2025), the WITNESS-led Deepfakes Rapid Response Force. Not wrong, but the coordinator may prefer the source's name. The rest of the technique (Georgia video, blurred sections and red circle, authenticity harder to show than fakery) is supported.

=== NOTE
Case "the lobster engraving" (Verification chapter), step 2: the remark that the date falls "six years before he took that title" is an outside fact that the cited post does not contain (the case text itself says the post does not remark on it). It is reviewer knowledge, not source content. Coordinator to decide whether to keep it, hedge it, or drop it.

=== NOTE
Case on the parrotfish sand figures: the guide's own corrections of the source's arithmetic were rechecked and are right: 90 kg = 198.4 lb, 109.5 kg = 241.4 lb, 13.5 x 4 = 54. No change needed. They are our arithmetic, not statements from the post, and the case says so.

=== NOTE
Tool notes whose status chip has no evidence in the corpus or in distilled/newsources/toolnotes_status.md (I did not test anything live):
- `"About this result" menu` (2014): [still works]. No cited post contains the phrase "About this result"; the earlier chapter draft (distilled/chapters/verification.md) described an "About this site" panel marked [changed]. The feature name, the 2014 date and the chip cannot be confirmed together. Suggest [unverified] or a check by the user.
- `Searching fact-checkers directly` (2020): the sentence "Google is phasing out fact-check labels in results" is not in the 2020 source and is not in the status file. Suggest removing that clause or marking it [unverified].
- `Video search with the "past week" filter` (2013): [still works]; "The date filter is under Tools" has no evidence in the status file. Suggest [unverified].
The FotoForensics and Chrome "Search with Google Lens" notes agree with the toolkit snapshot.

=== NOTE
Technique on searching for a quotation: the 2017 post searches a short distinctive fragment in double quotes, and the 2025 post advises against quotes for quotation checks. The guide follows the 2025 advice only. Not an error (the newer post is the author's later position), flagged in case the coordinator wants both stated with dates.

=== NOTE
Digital Witness is not available in this container, so the following could be checked for internal consistency only (all consistent; unverified against the book):
- "Rate the source and the information separately" — the parts cited to ch. 3 (Freeman), PDF pp. 125–127.
- The weather technique — the Wolfram Alpha / Prague part cited to ch. 9 (Toler), PDF pp. 379–381.
- "Check an image fully" — the CNN 2016 and airsoft parts cited to Toler, PDF pp. 345–349.
- "Separate a borrowed image" technique — wholly Digital Witness (ch. 4 and ch. 5).
- The upload-time conversion technique — the YouTube / sarin part cited to Toler, PDF pp. 338–339.
- The correct-location technique — the Abu Kamal part cited to Toler, PDF pp. 369, 371.
- "Grade your confidence and keep records" — the Al-Werfalli part (Freeman, PDF pp. 113–114) and Edwards, PDF p. 192.
- Case "The torture video from Cameroon's Far North" — wholly Digital Witness (ch. 1, PDF pp. 58–60).

=== NOTE
No runs of eight or more copied words were found in the slice, no conflicts with the Berkeley Protocol, and the `[[...]]` cross-links fit their sentences. Sources not saved locally (eight Bellingcat articles, the techpolicy.press article, the blog.witness.org article, one Nixintel post and the SIFT post) were fetched from their own sites into distilled/review3/raw/ver/.

## Coverage

- Items in the slice: 69 (52 techniques, 8 worked cases, 9 tool notes), plus the chapter introduction.
- Checked against the source text: 67 in whole or in part. Two are wholly Digital Witness and were checked for internal consistency only ("Separate a borrowed image"; the Cameroon case). Six more have a Digital Witness part that could not be checked; their other citations were checked.
- Fully supported as written: 51 (6 of them apart from a Digital Witness part that could not be checked). The other 18: 12 items with a fix, 3 tool notes with unconfirmed chips, the lobster case (one outside fact), and the 2 wholly Digital Witness items.
- Fixes: 12. ERROR 2, CITATION 2, DATED 2, MINOR 6. HEDGE 0, COPY 0, CONFLICT 0.
- Notes: 8.
- Not verifiable: the eight Digital Witness items listed above (book not available); three tool-note status chips ("About this result", fact-check labels, video "past week" filter) with no evidence in the corpus or the toolkit snapshot; the "six years before" remark in the lobster case (not in the cited post).
