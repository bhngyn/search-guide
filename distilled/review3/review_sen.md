# Review: Sensemaking & the research process (key `sen`, lessons.md lines 1542–1706)

=== FIX | lessons.md
OLD: such as a different inventor with a similar surname
NEW: such as a different inventor with the same surname
WHY: [ERROR] The cited post is about two different men both named Foster, not similar surnames — evidence: data/text/1713416427551279105.txt line 95, "thinking that only one person named Foster would be involved in apple peeler patents"; the two patents are by Calvin Foster (1871) and Sargent and Foster (1853).

=== FIX | lessons.md
OLD: [The Future Through the Past, 2020](https://searchresearch1.blogspot.com/2020/04/answer-future-through-past-using.html); [Berkeley Protocol, 2022, p. 56]
NEW: [The Future Through the Past, 2020](https://searchresearch1.blogspot.com/2020/04/answer-future-through-past-using.html); [Comment on The Future Through the Past, 2020](https://searchresearch1.blogspot.com/2020/05/comment-on-future-through-past-using.html); [Berkeley Protocol, 2022, p. 56]
WHY: [CITATION] "Save, screenshot and cite archive finds as soon as you see them, because you often cannot find them again" is not in the cited Answer post (it supports only the note-taking of terms, lines 80–83). The lesson is in the follow-up post, which is in data/posts.json (id 1813589797279687989) — evidence: data/text/1813589797279687989.txt line 148, "MAKE A COPY OF IT! ... I was unable to re-find the original citation".

=== FIX | lessons.md
OLD: the period begins with a considerable increase in drone attacks on public transport in the Ukrainian-controlled parts of Kherson Oblast
NEW: the period starts when drone attacks on public transport rose considerably in the parts of Kherson Oblast that Ukraine controls
WHY: [COPY] Run of more than eight words taken almost word for word from the source — evidence: distilled/newsources/raw/mnemonic/ua_inv_kherson.txt line 33, "a considerable increase in drone attacks against public transport in the Ukrainian-controlled parts of the Kherson Oblast".

=== FIX | lessons.md
OLD: Second, the incidents had the highest casualty counts among similar incidents in the oblast in that period.
NEW: Second, the four caused more casualties than other incidents of the same kind in the oblast in that period.
WHY: [COPY] Eight-word run copied from the source — evidence: ua_inv_kherson.txt line 33, "having the highest casualty counts among similar incidents in Kherson Oblast over the selected period".

=== FIX | lessons.md
OLD: such as tear gas fired into a dense crowd, or live rounds fired at a protest where children are present
NEW: such as tear gas canisters thrown straight into a dense crowd, or live bullets at a protest where students and children are present
WHY: [MINOR] The handbook does not say the rounds were fired; it speaks of photos of live bullets at a protest, and of canisters thrown — evidence: distilled/rescreen2/raw/books/handbook.pdf p. 23, "tear gas canisters thrown directly into a dense crowd of people, or photos of live bullets at a protest involving the presence of students and children".

=== FIX | lessons.md
OLD: keep failing for 20–30 minutes
NEW: keep failing for about 30 minutes
WHY: [MINOR] None of the seven cited posts gives 20 minutes; the only figure is 30 — evidence: data/text/672079042817149157.txt line 21, "spending at least 30 minutes poking around ... and NOT finding anything" (grep for 20/15/10 minutes in the other six cited posts finds nothing relevant).

=== FIX | lessons.md
OLD: Russell opened the coordinates in Google Earth Pro and used its historical imagery slider
NEW: Russell opened the coordinates in Google Earth and used its historical imagery slider
WHY: [MINOR] The 2013 post says Google Earth, not Earth Pro — evidence: data/text/6591895360367910435.txt, "I just launched Earth and started exploring with the Time slider". (The "Earth Pro" caveat belongs in the tool note, where it already is.)

=== NOTE
Digital Witness is not available in this container, so its claims were checked for internal consistency only. Items in this slice with Digital Witness citations (unverified: source not available): "Define the question before you search." (ch. 15, PDF p. 573: the court-work plan, and probably the sentence on keeping background reading separate from the formal investigation, which is not in the Berkeley Protocol pages cited); "Ask what never gets posted online." (ch. 14 pp. 556–557; ch. 15 pp. 571–573); "Look for the competing explanation." (ch. 15 p. 569); "Treat "not found" as weak evidence and show your work." (ch. 5 p. 181; ch. 11 pp. 442–443); "Treat online material as one piece of the puzzle." (ch. 3 pp. 113–114; ch. 14 pp. 545–546, 552, 556; ch. 15 p. 567, including the Al-Werfalli warrant details); "Don't let a map or chart claim more than your data." (ch. 14 p. 548); "Compare search paths with a colleague, and correct openly." (ch. 2 pp. 86–87); "Show your methods and authors if a report may go to court." (ch. 3 pp. 110, 112–113; ch. 15 pp. 579–580). Nothing in them contradicts the Berkeley Protocol or another part of the chapter. All other citations in those items were checked and hold.

=== NOTE
Case "The phone track in an unknown file", step 2: the sentence "In fact a degree of latitude is about 69 miles; 55 miles is closer to a degree of longitude at that latitude." is not in the source. The post (data/text/5353595596439820552.txt) says only "at this latitude, 1 degree of latitude is roughly 55.3 miles. That's not exactly right, but it's a good enough approximation". The added correction is right as arithmetic (69 miles x cos 37° is about 55 miles), and it stops readers copying a wrong constant, but it is the guide's own fact, not Russell's. Coordinator to decide: keep it as an explicit guide comment, or cut back to "which he calls a degree of latitude and says is not exactly right". No FIX written.

=== NOTE
"Estimate deaths from the records they leave.": the cited OSINTme post does not describe InformNapalm as "a volunteer research group"; it only links to an InformNapalm article. ("Molfar, a Ukrainian research firm" is supported by OSINTme's own Molfar interview, distilled/rescreen2/raw/osint/osintme/text/2023_05_15…molfar, "a Ukrainian up and coming OSINT company".) The year 2022 for "first week of hostilities" is inferred from the linked article's title. Low priority: either drop "a volunteer research group," or leave it as a gloss.

=== NOTE
Tool note "Google Earth historical imagery (the time slider) and the ruler tool" (line 1692) says "The web version offers only partial historical imagery." The Geolocation tool note at line 775 says "The web version has gained historical imagery as well [unverified]", and toolnotes_status.md (note 137) records the toolkit as saying the web version has historical Street View only. The three statements do not agree. Suggest one wording for both notes, with the web-version sentence marked [unverified]. Line 775 is outside this slice, so no FIX written.

=== NOTE
Case "The dead fisherman's list of lakes", step 4 says the GNIS coordinates "appeared slightly off when plotted on a map", while the technique "Look up a dataset's coordinate format, then plot the points." says the same wrong conversion put Horse Lake "about 59 miles south". Both follow the source: part 1 says the points were "close, but not EXACTLY on the lake" (data/text/1642173475495223115.txt), part 2 says "about 59 miles south" (data/text/3524679450661519220.txt). The inconsistency is Russell's. Optional: change step 4 to "did not fall on the lakes when plotted on a map" so the two items read the same. Also in that case, step 2 says searches with "stocking" "found little"; the post says only that he tried "stocking" first and "quickly learned that the preferred term of art was 'planting'". Minor; no FIX written.

=== NOTE
Small points checked and left alone. (1) "Confirm a fact through independent routes.": "at least three routes" is the guide's own number; the cited posts show several routes (windmills, 2013) and four strategies (Mediterranean, 2016) without naming a minimum. (2) Tool note "Bellingcat's Online Investigations Toolkit" says "The site responded on 4 December 2026" while toolnotes_status.md records a fetch on 2026-12-06; both may be true. The rest of the note matches the 2024 Bellingcat article (fetched to distilled/review3/raw/sen/bc_toolkit.txt): volunteers keep it up to date, entry fields, answers of the AI search "are based on the tool descriptions in our toolkit". (3) The uncited tool notes (Ctrl-F, View Source, auto-translate, Manypedia, alerts, WebCASPAR, merging datasets, monitoring without RSS) have no source link to check; their chips match toolnotes_status.md, which found none of them contradicted. (4) Sources fetched for this review, from their own sites: WITNESS Al Mahdi field note PDF (linked from the cited library page), Bellingcat "How To Tell Stories" (2019) and the 2024 toolkit article; saved under distilled/review3/raw/sen/. All three support the guide's text.

## Coverage

- Items in slice: 55 (37 techniques, 4 worked cases, 14 tool notes).
- Checked against the source text: all 37 techniques and all 4 cases (every cited SearchReSearch post, Berkeley Protocol page, Eurojust/ICC page, WITNESS PDF, Al Jazeera handbook page, Mnemonic PDF and report, Verification Handbook chapter, Kit chapter, Caulfield page, Nixintel, OSINTme, Dutch OSINT Guy, Bellingcat and Murad guide page was opened); the 3 tool notes that carry citations; chips of all 14 tool notes against toolnotes_status.md.
- No FIX needed: 49 of 55 (32 techniques, 3 cases, 14 tool notes). Of the 32 techniques, 8 have Digital Witness portions that could not be verified here (listed in the first NOTE) and 1 has a NOTE on an unsourced gloss ("Estimate deaths from the records they leave."); 2 of the 3 cases and 1 tool note also have a NOTE.
- Fixes: 7 — ERROR 1, CITATION 1, COPY 2, MINOR 3. They touch 5 techniques ("Check your assumptions when results never fit.", "When something surprises you or does not match, check it.", "Tag every verified item from one shared list.", "Keep a running research log and save finds at once.", "Say how you chose the incidents you report.") and 1 case ("The rectangle on the coastal bluff").
- Notes: 6 (Digital Witness; added latitude correction in the phone-track case; InformNapalm gloss; Google Earth web-version wording across two tool notes; lakes case wording; small points).
- Could not verify: Digital Witness claims in 8 techniques (book not in this container); the 11 tool notes without citations beyond their status chips. No conflicts with the Berkeley Protocol found; all Protocol page numbers and PDF offsets in the slice are correct.
