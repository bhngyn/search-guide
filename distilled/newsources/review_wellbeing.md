=== FIX | techniques_dart.txt
OLD: Do not leave footage of a death playing on a loop.
NEW: If you edit video, avoid loop play when you cut around footage of a death or of body parts.
WHY: Both Dart pages give this advice to film editors only, for trimming or cutting footage ("Film editors should avoid using the loop play function when trimming ... or use it very sparingly", 2014; "Specifics for film editors: Avoid using loop play ... when cutting around images of death or body parts", 2017 SOP Step 4); the draft dropped that condition and stated it as a general rule.

=== FIX | techniques_emh.txt
OLD: In a 2015 study by Eyewitness Media Hub, several journalists said they listened to a video once and then watched it muted.
NEW: In a 2015 study by Eyewitness Media Hub, interviewees in journalism and human-rights work said it helped to listen to a video's sound only once, or to keep the sound very low.
WHY: p. 30 attributes this to "interviewees across sectors", not journalists, and names two methods (sound once, or very reduced volume); the person quoted as watching muted after one hearing is a human rights professional, and the journalist quoted kept the audio low (pdftotext -f 30; photo editor on p. 29 turned audio off after the first viewing).

=== FIX | techniques_emh.txt
OLD: The only Arabic speakers in a newsroom ended up verifying most of the footage from Syria and Iraq.
NEW: Arabic speakers, for example, often ended up verifying the footage from Arabic-speaking countries, in particular Syria and Iraq.
WHY: p. 25 makes a general statement ("Arabic speakers, for example, often bear the brunt of verifying all of the content from Arabic speaking countries ... in particular, Syria and Iraq"); there is no single newsroom, and the supporting quote is from a Senior Legal Advisor at an NGO, not a news organisation. "The only", "in a newsroom" and "most" are not in the source, and "often" was dropped (pdftotext -f 25).

=== FIX | techniques_murad.txt
OLD: If they did not, and you cannot reduce the risk to them, do not use it.
NEW: If you cannot confirm that they agreed, and you cannot reduce the risk to them, do not use or share it.
WHY: Murad Code 8.4 (p. 10) sets the test as being unable to verify the survivor's consent or intent, not as knowing they refused, and it bars both use and sharing ("If we cannot verify the survivor's consent or intent ... we will not use or share such information if we cannot properly mitigate the associated risks and harms"; pdftotext -f 10).

=== FIX | techniques_murad.txt
OLD: Do not collect in bulk where sexual violence may appear in the material.
NEW: Do not scrape or bulk-collect material related to sexual violence.
WHY: Guide p. 14 bars scraping or mining "material related to SCRSV en masse"; it does not bar bulk collection of any source where sexual violence "may appear", and p. 53 only asks practitioners to "think carefully before scraping large quantities of data". The wider wording would also go beyond Berkeley Protocol para. 31 (printed p. 13–14, BP.txt lines 1166–1205), which favours itemised collection but says bulk, automated collection "may be appropriate in some cases", and it would contradict the technique it is inserted into (pdftotext -f 14, -f 53).

=== FIX | techniques_murad.txt
OLD: Survivors' images could also leave your control through a hack, disclosure to the defence in a trial, or a records request.
NEW: Collected material could also leave your control through a hack, through disclosure to the defence in legal proceedings, or, if a government body holds it, through a public records request.
WHY: p. 52 speaks of "collected material" in general (risks to "survivors and others"), not survivors' images; the disclosure-request risk is stated only for "material held by a government actor", a condition the draft dropped; "in a trial" narrowed "material collected for legal investigation purposes may be potentially disclosable to the defence" (pdftotext -f 52).

=== NOTE
38 per cent figure in `distilled/lessons.md` line 1465 ("**If you manage a team, make asking for help normal.**"): confirmed wrong. The Eyewitness Media Hub report, p. 7 (pdftotext -f 7), says: "In our survey, only 38 percent of human rights and humanitarian professionals agreed with the statement: 'My workplace culture is such that I would feel comfortable asking for support in handling traumatic UGC.'" The survey had 209 respondents, 122 journalists and 87 human rights and humanitarian professionals (p. 13, "received 209 useable responses"); the 38 per cent is the second group only, and 60 per cent of journalists agreed with the same statement (p. 51, discussion of Table 8). The survey was not of "people who verify human-rights footage".
Exact current sentence: In a survey of people who verify human-rights footage, only 38 per cent felt that their workplace culture would let them comfortably ask for help.
Exact corrected sentence: In a survey, only 38 per cent of human rights and humanitarian professionals felt that their workplace culture would let them comfortably ask for help.
Two things follow. (1) The same sentence is copied in both the OLD: and NEW: lines of the second EXTENSION in `techniques_emh.txt`. `apply_additions.py` needs OLD: to match `lessons.md` exactly, so correct `lessons.md` and both of those lines together, or apply the extension first and correct the sentence afterwards. I have not issued this as a FIX because the brief forbids changing an OLD: line. (2) The line's present citations are the Berkeley Protocol and Digital Witness ch. 12; the EMH extension adds p. 25 and pp. 64–65 but not p. 7. If the sentence is corrected from the report, add `[Making Secondary Trauma a Primary Issue, Eyewitness Media Hub, 2015, p. 7](https://firstdraftnews.org/wp-content/uploads/2018/03/trauma_report.pdf#page=7)` (the URL is already in the allowlist). I could not check how Digital Witness words the figure: `guides/` is not present in this session.

=== NOTE
CSAM item ("**If you find child sexual abuse material, record its details and report it; never save it.**") checked against the Berkeley Protocol text: no conflict, no fix needed. The Protocol does not mention child sexual abuse material at all (no match in BP.txt for "pornograph", "abuse material", "CSAM"; "child" appears only in treaty names). Its relevant provisions are para. 32 (preservation, avoid under-collection), para. 151 (decide whether an item is safe to collect) and para. 152 (duties that arise from taking custody), none of which requires saving illegal material. The item rests only on the Open-Source Practitioner's Guide, which says on p. 10 that it is drafted to be consistent with the Protocol and modifies nothing in it, and on p. 53 calls this "a notable exception to the preservation principle". All cited pages hold what the item says: pp. 13–16 (law, the five-step response, planning first) and pp. 52–53 (cross-reference and the exception). The source's list of details to record also includes size and location, and its step 4 says to contact the authorities "immediately" and names Interpol and national law enforcement in the country where the content was accessed; the draft's shorter version is accurate but the coordinator may want "at once" added to the reporting sentence.

=== NOTE
Bulk-collection item: with the FIX above it agrees with the Protocol and with the guide's "Collect only what the question needs" (Protocol paras. 31 and 147). As drafted it did not. Note also that it is inserted into "Archive whole sources, and decide what matters later", whose example (Syrian Archive collecting everything from 3,000 channels) is itself bulk collection of conflict material; the fixed wording limits the warning to material related to sexual violence, as the source does.

=== NOTE
Other checks, all passed. Dart: every remaining inserted sentence is in the cited page (SOP 2017 Step 1 pause and play-head; Step 4 notes, partial screenshots, black box; Step 5 warning line in subject headings and log sheets, description, children or sexual violence, time-codes; 2014 tip sheet for notes, mask and loop play). Dates 12 August 2014 and 4 April 2017 match the pages and the allowlist. EMH: printed page = PDF page confirmed for 25, 29, 30, 64, 65; "Some investigators who asked to come off one conflict were moved to another" and the one-week-on, one-week-off quote are on p. 25 (the quote is from one journalist about two social media producers; "in one newsroom staff" is acceptable); pp. 64–65 support spreading the work. Murad: Code "Page 6 of 12" and "Page 10 of 12" equal PDF pages 6 and 10; guide pp. 13–16, 14, 41–43, 52–53 confirmed; cover says November 2025. No copied run of 8 or more words found in any item. All OLD: lines occur exactly once in `lessons.md`; all NEW: lines only insert whole sentences and append citations; both `[[...]]` targets exist; `check_citations.py` passes on all three files. `techniques_dart.txt` and `techniques_emh.txt` both extend "Reduce the impact of graphic material."; `apply_additions.py` merges such drafts, and `techniques_mnemonic.txt` also touches a line in this set, so re-run the dry run after fixes.

=== NOTE
A numbering discrepancy inside the source, for information only: guide p. 41 quotes a principle on looking for information "not from or about survivors" under the number 8.3, but in the Code PDF 8.3 (p. 10) is a different commitment (rights and risks of indirectly sourced information). The draft cites pages, not principle numbers, and Code p. 6 (4.3, alternative sources) supports the sentence, so nothing needs changing; do not add principle numbers to these citations without checking them.

SUMMARY: 7 items checked, 6 fixes, 0 drops
