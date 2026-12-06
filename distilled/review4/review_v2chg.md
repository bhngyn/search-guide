# Review v2chg: first-pass changes and cross-chapter consistency

Scope: (1) every difference between `distilled/backups/lessons.md.bak-20261206-prereview` and `distilled/review4/lessons.md` (98 changed line groups, 127 changed passages), and the 8 changed rows of `operators.json` (against commit cd11195); (2) facts, tools, dates and statuses stated in more than one place in `distilled/review4/lessons.md`.

## Part 1: errors and rough edges left by the first pass

=== FIX | lessons.md
OLD: none of the five short biographies he asked for was free of errors
NEW: none of the five biographies he then asked Bard for was free of errors
WHY: [ERROR] The first-pass rewrite reads as if ChatGPT-4 wrote all five. In the post the 50%-correct biography is ChatGPT-4's, and the five are Bard's; the post does not call those five "short" (the prompt was for 500 words) — evidence: data/text/6307407134923161976.txt line 11 ("When I asked ChatGPT-4 ... about 50% correct") and line 20 ("I tested the 'write a 500 word biography' prompt on Bard ... Out of the 5 bios I tried, none of them were blunder-free")

=== FIX | lessons.md
OLD: The street was a set built in Hamburg for one episode of a German TV series.
NEW: The photo showed a film set in Hamburg, which a German TV series had used for an episode.
WHY: [ERROR] The first-pass rewording (made to remove a copied run) added two claims: that the set was built for the series, and that it was for one episode only. The source says only that the set was used for an episode — evidence: distilled/newsources/raw/feeds/mq_quiztime-december-8-2017-827b83079f7a.txt ("a film set in Hamburg, used for an episode of a German TV-series")

=== FIX | lessons.md
OLD: There they beat the prisoners for several hours and then shot them.
NEW: There they beat the prisoners for several hours and then shot them dead.
WHY: [HEDGE] The first-pass rewording dropped the fact that the prisoners were killed; the next sentences speak of "the killings" without having said so — evidence: distilled/review3/raw/geo/dok.pdf p. 1 ("then shot and killed them")

=== FIX | lessons.md
OLD: the case study says, the judges could hardly trust, if at all, his other sworn statements.
NEW: the case study says, the judges found it hard, perhaps impossible, to trust his other sworn statements.
WHY: [CLARITY] "could hardly trust, if at all" is hard to parse. Same fact and the same hedge as the source — evidence: dok.pdf p. 2 ("found it difficult, if not impossible, to trust other statements he made under oath")

=== FIX | lessons.md
OLD: low-resolution satellite imagery of Israeli-occupied territories.
NEW: low-resolution satellite imagery of Israeli-occupied territories, with several exceptions.
WHY: [HEDGE] The sentence added in the first pass left out the source's qualifier — evidence: distilled/newsources/raw/eti/critical-maps.txt ("only allowed to disseminate low resolution satellite imagery over Israel-occupied territories (with several exceptions)")

=== FIX | lessons.md
OLD: had adopted the C2PA standard, but it says that content without verifiable provenance should not be discredited for that reason alone.
NEW: had adopted the C2PA standard. The same article says that content without verifiable provenance should not be automatically discredited.
WHY: [CLARITY] The join made in the first pass ("reported ... but it says") shifts tense and sets up a contrast that is not in the source; the two points are separate. "automatically" is the source's word — evidence: distilled/review3/raw/ver/blog-witness-org-2025-03-tomorrows-great-digital-divide.txt ("content without verifiable provenance should not be automatically discredited or undermined")

=== FIX | lessons.md
OLD: Ask whether it captured everything in the image, and tell it to write
NEW: Ask the assistant whether it captured everything in the image, and tell it to write
WHY: [CLARITY] After the first-pass edit the paragraph switches from "they" (AI assistants) to "it" with no referent — evidence: lessons.md line 293 ("They rarely warn you ... Ask whether it captured")

=== FIX | lessons.md
OLD: Try several crops quickly. A live-crop tool lets you try many crops very quickly.
NEW: Try several crops. A live-crop tool lets you run through many of them quickly.
WHY: [CLARITY] The first-pass edit left two consecutive sentences that say "try ... crops ... quickly". Same content — evidence: data/text/4432120164941021263.txt line 47 ("you can very quickly search through many cropped versions")

=== FIX | lessons.md
OLD: Shadowmap: [changed]: as of October 2026 its free version
NEW: Shadowmap: [changed]. As of October 2026 its free version
WHY: [CLARITY] Two colons round one chip; every other tool note ends the chip with a full stop — evidence: lessons.md line 260

=== FIX | lessons.md
OLD: (2011, 2024): [unverified] under Google Images Tools.
NEW: (2011, 2024): [unverified]. The filters were under Tools in Google Images.
WHY: [CLARITY] "[still works] under Google Images Tools" made sense; after the chip change "[unverified] under Google Images Tools" does not read as a sentence — evidence: lessons.md line 482 (chip changed by the user decision recorded in distilled/review3/COORD.md)

=== FIX | lessons.md
OLD: (2019): [unverified], though access and coverage vary by region.
NEW: (2019): [unverified]. Access and coverage vary by region.
WHY: [CLARITY] "though" contrasted with the old "[still works]"; after the chip change the contrast is gone — evidence: lessons.md line 484

=== FIX | lessons.md
OLD: (2023): [unverified] for Google Alerts and Scholar alerts. [unverified] for the others.
NEW: (2023): [unverified].
WHY: [CLARITY] After the chip change both halves carry the same chip, so the split says nothing — evidence: lessons.md line 1699; COORD.md (36 chips changed to [unverified])

=== FIX | lessons.md
OLD: - Lens refusing to identify faces (2026):
NEW: - Lens doing badly with faces (2026):
WHY: [CONFLICT] The first pass corrected the body of this note ("does badly with faces ... though it will identify famous people") but left a label that still says Lens refuses — evidence: data/text/3716172633013057151.txt line 46 ("does a terrible job with faces, mostly to preserve individual privacy. (Though it will identify famouse people.)")

=== FIX | lessons.md
OLD: WHOIS was the lookup system that registries used to answer domain registration queries; RDAP has replaced the WHOIS protocol since January 2025.
NEW: WHOIS is the older lookup protocol for domain registration records; RDAP has replaced it since January 2025.
WHY: [CONFLICT] "WHOIS was the lookup system that registries used" puts all of WHOIS in the past, while the same note ("Historical WHOIS services") and lines 232, 850, 1137 and 1145 speak of WHOIS records in the present. The status file says only that the protocol was replaced — evidence: distilled/newsources/toolnotes_status.md line 76 ("RDAP has replaced the WHOIS protocol since January 2025")

=== FIX | operators.json
OLD: Reportedly covers only the last 7 to 10 days.
NEW: Reportedly covers only about the last 7 to 10 days.
WHY: [HEDGE] The first-pass fix dropped the source's "or so" — evidence: distilled/review3/raw/qai_tw/README.md lines 52–53 ("Only works within the last 7-10 days or so")

## Part 2: cross-chapter disagreements

=== FIX | lessons.md
OLD: could not have been made later than 1967.
NEW: pointed to about 1967, although the same globe also showed a country that became independent in 1968.
WHY: [CONFLICT] The technique states a hard limit that the guide's own case "Dating the globe" (lines 901–912) contradicts: the globe shows Equatorial Guinea as independent (1968), old labels linger, and the answer is "about 1967, within a year or two", with a dealer's listing pointing to about 1968 — evidence: lessons.md line 908 ("A map that shows Equatorial Guinea as independent cannot be older than 1968. Yet the same map still shows South Arabia"); data/text for "What's the date of this globe?, 2014" (Russell: "pretty well to 1967, with a little room for error")

=== FIX | lessons.md
OLD: gave times for the same shadow that consistently differed by 30 minutes.
NEW: gave times for the same shadow that differed by 30 minutes; Russell counted his second test as the same gap, though his own times there are 21 minutes apart.
WHY: [CONFLICT] The Verification tool note says "consistently", while the Skytree case in the Geolocation chapter (line 655) points out that the second test's times, 9:03 and 8:42, are 21 minutes apart — evidence: data/text/7347510131919579637.txt lines 42 and 62 ("took a photo of its shadow at 9:03AM"; "at 8:42AM, which is 30 minutes off")

=== FIX | lessons.md
OLD: Shadowmap, ShadowCalculator, FindMyShadow, 2017–2021: [unverified]. Shadowmap's free version is now fixed to today's date, so timing a past shadow with it needs a paid plan.
NEW: Shadowmap, 2017–2021: [changed]. As of October 2026 its free version is fixed to today's date, so timing a past shadow with it needs a paid plan. ShadowCalculator, FindMyShadow, 2017–2021: [unverified].
WHY: [CONFLICT] Shadowmap carries [changed] in the Verification tool note (line 260) and [unverified] here, for the same fact; "now" is also undated here and dated there — evidence: lessons.md line 260; distilled/newsources/toolnotes_status.md line 51 and note 5 (toolkit Shadowmap page, 2026-10-29)

=== FIX | lessons.md
OLD: [still works] in Google Earth Pro. The web version offers only partial historical imagery.
NEW: [still works] in Google Earth Pro. The web version offers only partial historical imagery [unverified].
WHY: [CONFLICT] The same sentence in the Geolocation tool note (line 775) carries [unverified]; COORD.md aligned the wording of the two notes but not the chip — evidence: lessons.md line 775; toolnotes_status.md line 183 (the toolkit confirms only historical Street View on the web)

=== FIX | lessons.md
OLD: - Google Earth historical imagery slider (2013, 2014) [still works]; Street View
NEW: - Google Earth historical imagery slider (2013, 2014) [still works] in Earth Pro; Street View
WHY: [CONFLICT] The other two notes on the same slider (lines 775 and 1692) limit [still works] to Earth Pro; the Archives note states it without the limit — evidence: lessons.md lines 775, 1692; toolnotes_status.md line 183 ("only via Google Earth Pro")

=== FIX | lessons.md
OLD: for old aerial photographs** (2024): [unverified]. In 2024 Russell
NEW: for old aerial photographs** (2024): [still works] for USGS Earth Explorer, [unverified] for the other two. In 2024 Russell
WHY: [CONFLICT] The same tool, for the same year, is [still works] in the Geolocation tool note "USGS EarthExplorer historic aerials, 2024" (line 782) and [unverified] here — evidence: lessons.md line 782; toolnotes_status.md note 50 (toolkit EarthExplorer page describes the working portal)

=== FIX | lessons.md
OLD: SecurityTrails (free account), WhoisRequest's name-server history and CompleteDNS showed
NEW: SecurityTrails (free account), WhoIS Request's name-server history and Complete DNS showed
WHY: [MINOR] The tool note and the perl.com case (line 921: "WhoIS Request, Complete DNS") spell the same two services differently; the case follows the source — evidence: distilled/rescreen2/raw/osint/osintme/text/2021_02_09_the-curious-case-of-the-perl-com-domain-hijack.txt ("WhoIS Request", "Complete DNS")

## Notes

=== NOTE
Toolkit facts now stated in the text without a citation. CLAUDE.md says the Bellingcat Online Investigations Toolkit is "used only to check tool-note status chips; never cited". The first pass and the two user decisions put toolkit facts into sentences, all in tool notes except the two archive.today techniques (lines 964, 968): Shadowmap's paid past dates (260, 781), RDAP replacing WHOIS in January 2025 (261), Earth Pro downloads ending 25 June 2027 (775), Wikimapia edited daily and its dead Statistics pages (779), Bing Streetside gone as of January 2026 and "Yandex Panorama remains" (793), and the February 2026 archive.today reports and Wikipedia ban (964, 1015). Each matches distilled/newsources/toolnotes_status.md (lines 47–51, 76, 183, 195, 245). I found no error in them. They are flagged only so the user knows these sentences rest on the uncitable toolkit snapshot, by decision.

=== NOTE
Tool note "Lens ... faces (2026)" (line 487) keeps `[still works]` although the user decision moved unsupported `[still works]` chips to `[unverified]`. Its only evidence is the February 2026 post itself. With the corrected body the chip no longer describes a feature that "works"; consider `[unverified]`.

=== NOTE
Tool note "`AROUND(n)` in capitals (2010, 2014, 2023)" (line 1414): the first pass swapped the citation from the 2014 post to the 2010 post, which is right for the two facts stated, but the heading still lists 2014 and 2023 with no citation for them. The technique at line 1348 cites the 2023 and 2010 posts. Either add the 2014 and 2023 citations back or cut the heading to (2010).

=== NOTE
Technique "Limit book search by date to see when a phrase existed" (line 822): the AROUND sentence is now supported, but only by the 2021 colours post among the three cited ("The AROUND operator works in the Books corpus as well", data/text/2387295893468551199.txt line 64). The clause "check the snippets to see whether it worked" rests on the 2010 post, which this technique does not cite; it is cited at line 1348. Low risk; add the 2010 citation if wanted.

=== NOTE
Operators reference versus chapters, AROUND syntax (already flagged to the user in COORD.md, not re-proposed): the reference row writes `AROUND n` with spaces after Russell's 2024 doc; all six chapter mentions write `AROUND(n)` (lines 822, 934, 1282, 1348, 1405, 1414). The 2014 source for line 1282 writes `AROUND (9)` with a space before the bracket.

=== NOTE
Checked and found consistent across chapters (no change): archive.today (964, 968, 1015 agree; 71, 854 and 950 report dated past uses of archive.is); Al-Werfalli warrant (133, 717, 964, 1065, 1582: August 2017, seven videos); perl.com dates (850, 921: 30 December 2020 and 27 January 2021); urlscan "at least four" copies (1143, 1243); Dutch police vlogs (1726 "published in 2018", 1798 "In 2017", 23 incidents in both); link-preview apps (1826 case, 1841 note); Al-Hamidiya times (598, 741, 796); stained-glass window (287, 412); irrigation-circle counts (319, 688); Westminster Bridge tweet (107, 141); Cameroon video (241–251, 365); C2PA adoption (265, 341); smaller engines' indexes (1476, 1855); DuckDuckGo/Bing and Startpage/Google; missing-value codes 9999 (87, from the 2012 rain post) and -9999 (91, 1008, from the 2014 snow post); FotoForensics and ImageEdited chips (257, 488); Google Alerts chips (1419, 1699); number-range chips (933, 1415); Auto Archiver (968, 976, 1017); OpenCorporates (1093, 1285); Polar and Strava (582, 1720, 1813, 1843); MH17 items (542, 578, 596, 612, 703).

=== NOTE
Left as decided in COORD.md and not re-proposed: "about 400 ft" (line 604) against the measured 383 feet in the case (line 1668); the lakes case "slightly off" against "about 59 miles south" (both follow their posts).

## Coverage

- Changes checked (part 1): all 98 changed line groups in lessons.md, which hold 127 changed passages (sentences, citation lists or chips). By kind: 39 status chips changed from [still works] to [unverified] (counted in both files: [still works] 79 to 40; this is the user decision's 36 plus three chips changed by coordinator decisions on the Verification and People reviews); 15 citation lists with one or more citations added; the archive.today wording at lines 964, 968 and 1015 (user decision); the rest are FIX-block and coordinator rewordings. Plus the 8 changed rows in operators.json (diff against commit cd11195; the file has not changed since ed26a95).
- Checked against the source text: every rewording whose source is local (SearchReSearch data/text, Bellingcat and WITNESS pages under distilled/review3/raw/, the Al Jazeera handbook, OSINTme texts, Exposing the Invisible, the Dokmanović PDF, Russell's operators doc, the Twitter README, toolnotes_status.md for the toolkit facts). For 14 of the 15 citation additions I confirmed that an added post holds the example it was added for; for the other (the 3 January 2025 "most significant thing" post at line 1452) I confirmed only the URL, title and year. The WITNESS 2014 chart (line 978) is not saved locally; checked only against the quotation in distilled/witness_library/inventory_B.md. Digital Witness is not available. The chip changes were checked as a count and by position, not tool by tool.
- Result for part 1: 15 of the changed passages need a further fix (the 15 FIX blocks in part 1): 2 ERROR (a new unsupported claim), 3 HEDGE (a fact or hedge dropped by the fix; one is in operators.json), 2 CONFLICT (a label or tense left inconsistent), 8 CLARITY (broken joins, a pronoun, chip wording). The other changes are supported by their sources and read cleanly. In every case I checked, the WHY evidence said what the first reviewer claimed.
- Cross-chapter facts compared (part 2): all 167 tool-note lines read side by side across the ten chapters; the 32 groups of items that share a source URL with a worked case, compared on their numbers and dates; 262 machine-matched sentence pairs from different items that share two or more rare names or numbers; and about 40 keyword searches for repeated tools, events and figures (the main ones are listed in the "Checked and found consistent" note). Result: 7 disagreements, all fixed above (1 fact, 5 tool statuses, 1 spelling); none left unresolved.
- Fixes by tag: ERROR 2, HEDGE 3, CONFLICT 8, CLARITY 8, MINOR 1 (22 FIX blocks: 21 in lessons.md, 1 in operators.json). All 22 pass `apply_reviews.py --dir=review4 --dry-run`.
- Not done: I did not re-read unchanged items (the slice reviewers do that). The pair matching misses a fact that is repeated with no shared rare name or number, and of the 262 matched pairs I read about 190 in full; the rest were repeats of the same source description (for example the standard sentence introducing the Leiden Guidelines).
