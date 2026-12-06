=== FIX | techniques_sr1.txt
OLD: A claim can pass one test and fail the others.
NEW: One claim may meet one of the three tests and still fail another.
WHY: Copied sentence: the post has "A claim can pass one test and fail the others." word for word (data/text/2047443825276388131.txt, paragraph after the True/Correct/Valid table).

=== FIX | techniques_sr1.txt
OLD: and a fake often uses words from a later time.
NEW: and a fake may use words from a later time, such as "gun control".
WHY: "often" is not in the source; the 2015 post only lists "the use of anachronistic language... such as 'gun control'" as a sign (data/text/8409536422316205438.txt).

=== FIX | techniques_sr1.txt
OLD: ReviewSkeptic, a website that claims to score how deceptive
NEW: ReviewSkeptic, a website that in 2015 claimed to score how deceptive
WHY: Dated tool written in the present tense; lessons.md lists ReviewSkeptic (2015) as [unverified], so the technique must not read as if the site still works.

=== FIX | techniques_sr1.txt
OLD: A publication also does not speak with one voice.
NEW: Also, a publication often does not speak with one voice.
WHY: Hedge dropped: the 2022 post says news sources are "often not monolithic" and "often have a composite nature" (data/text/6605659115583098902.txt, line 36).

=== FIX | techniques_sr1.txt
OLD: Twitter placed a tweet by the device's GPS position,
NEW: In 2017 Twitter placed a tweet by the device's GPS position,
WHY: Tool note must stay dated: the sentence follows "the platform is now X", so without a year it can be read as describing X today; the source describes Twitter in May 2017.

=== FIX | techniques_sr1.txt
OLD: He judged that this is not a statistically useful sample for most purposes.
NEW: He judged that this was not a statistically useful sample for most purposes.
WHY: Same note: the judgement is about 2017 figures (about 1%, "less than 2%"), so past tense keeps the [unverified] 2017 note honest.

=== NOTE
Coordinator: DROP withdrawn (the sr3 duplicate sentences were removed instead, in review_srr234.md). Was: **When records conflict, ask the AI to map the contradictions.**
WHY: Duplicate of another draft: the EXTENSION to "Write deep-research prompts as a detailed brief." in rescreen2/techniques_sr3.txt adds the same instruction from the same 2026 post ("ask the tool to extract what each source claims and to flag the discrepancies. Tell it not to give you one final number.").

=== NOTE
Dropped AI item: the text itself is accurate against the post. If the coordinator prefers this fuller version, keep it and remove the two matching sentences from the sr3 extension instead; do not apply both. If it is kept, change "a county that exported more apples" to "a county that claims to have exported more apples" (the post says "claims to have exported"). If the sr3 reviewer also drops their two sentences, restore one of the two.

=== NOTE
Overlap, not dropped: "Before compiling data by hand, look for a compilation, then spot-check it." is close to the new technique "Search for a ready-made list, then check its entries." in rescreen2/techniques_sr3.txt (Query craft). I kept it because the object differs (figures extracted from primary reports, not a list of category members) and so does the check (compare against the stated source at the start, middle and end; check what the figures cover). Its last two sentences repeat the wildfire scope example that "When numbers disagree, find out why." already cites. The coordinator may prefer to merge the two or cross-link them with [[...]].

=== NOTE
Same OLD line in two folders: "Name the document type in the query." is also extended in newsources2/techniques_vh.txt (different sentences, different position). apply_additions.py merges extensions only within one --dir, so whichever folder is applied second will fail its OLD match unless its OLD line is refreshed.

=== NOTE
Twitter geocode block: OLD matches lessons.md exactly (one occurrence); the line does not start with ** so the script does a plain replacement. With the two fixes above, the date (2017) and the [unverified] chip are unchanged and the inserted facts read as 2017 facts. The post also cites a 2014 figure of 0.7%, which the draft's "about 1%" covers.

=== NOTE
Existing inconsistency in lessons.md, not in this draft: the 2026-10 post is cited as "How to verify assertions in an agentic age, 2026" in "Grade your confidence and keep records." and as "How to Verify Assertions, 2026" in "Ask the AI to argue against its own answer." The post's title is "How to Verify Assertions in an Age of Infinite Noise"; "agentic age" is not in it. The draft uses the second form.

=== NOTE
Checked and found correct with no change: the true/correct/valid technique apart from the copied sentence (not taught by "Strip a statement down to its core claim." or any other technique); the caption search (1964 book, ca. 1885, DeGolyer Library, SMU); the review technique's counts (6 reviews, 5 positive and 1 negative; 59 reviews over 10 years); the wildfire spot-check (four Redbooks; Wikipedia list since 2000); the 1899 directory sentence; the Commons "File usage" note (2020, [unverified], French article "Bredzon"). All four OLD lines occur exactly once in lessons.md, all [[...]] targets exist, all cited posts are in data/posts.json with matching years, and no item conflicts with the Protocol.

SUMMARY: 10 items checked, 6 fixes, 1 drops
