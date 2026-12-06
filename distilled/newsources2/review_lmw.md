=== FIX | techniques_lmw.txt
OLD: Its examples are digital archivists, journalists and other groups or individuals who are preserving online content that might be relevant.
NEW: Its examples are digital archivists, journalists and others who are saving online material that an investigation might need.
WHY: Copied phrase: 13 consecutive words match Berkeley Protocol para. 118, p. 47 ("other groups or individuals who are preserving online content that might be relevant"; pdftotext -f 60). The citation itself is correct: para. 118 is on printed p. 47 = PDF p. 60 and says investigators "may want to map" other actors.

=== FIX | techniques_lmw.txt
OLD: They warn that when several groups work on the same events with different standards and tools, there is a risk of over-documentation.
NEW: They warn that when several groups work in the same field with different standards and tools, there is a risk of over-documentation.
WHY: Eurojust p. 4 says groups "in the same accountability sector", not groups working on the same events (pdftotext -f 6).

=== FIX | techniques_lmw.txt
OLD: The guidelines say that the fewer people have access to information, the better it is preserved.
NEW: The guidelines say that information is better preserved when fewer people can reach it.
WHY: Near-copy of Eurojust p. 38, "the fewer people who have access to the information, the better it is preserved" (pdftotext -f 40); reworded, meaning unchanged.

=== FIX | techniques_lmw.txt
OLD: a defence expert drew conclusions from photographs of a shell crater that defence experts had taken in 2010.
NEW: a defence expert drew conclusions from photographs of a crater that defence experts had taken in 2010.
WHY: Leiden B.3, pp. 22–23 says only "crater"; "shell" is not in the source (pdftotext -f 23; grep -i shell leiden.txt finds nothing).

=== FIX | techniques_lmw.txt
OLD: After an internet blackout is lifted, people may suddenly post about an event that took place weeks before.
NEW: After an internet blackout is lifted, people may suddenly start posting about something that happened weeks earlier.
WHY: Copied phrase: 11 consecutive words match the Murad Code guide p. 36 ("may suddenly post about an event that took place weeks before"; pdftotext -f 36).

=== FIX | techniques_lmw.txt
OLD: It says a special effort was made to label all graphic content as such.
NEW: It says the authors took particular care to mark graphic material as graphic.
WHY: Near-copy of the Kherson report's Methodology section ("a special effort made to label all graphic content as such"); reworded, meaning unchanged.

=== FIX | techniques_lmw.txt
OLD: The Dart Center suggests a deliberate ritual, such as walking around the block, washing your hands or face, or tidying the space you work in.
NEW: The Dart Center suggests a deliberate ritual, such as a walk round the block, washing your face or hands, or tidying your workspace.
WHY: Copied phrase: 10 consecutive words match the Dart SOP ("walking around the block, washing your hands or face, or"; line 150 of the downloaded page).

=== FIX | techniques_lmw.txt
OLD: The Dart Center says there is evidence that looking at pleasant images, unlike the material you have been verifying, can help disrupt how distressing material is stored in memory.
NEW: The Dart Center says there is evidence to suggest that pleasant images, different from the material you were checking, can help to interrupt the way distressing material is stored in memory.
WHY: Copied phrase (11 consecutive words, "you have been verifying can help disrupt how distressing material is") and a dropped hedge: the Dart SOP says "evidence to suggest" (line 148 of the downloaded page).

=== DROP | techniques_lmw.txt | **Plan which signs of sexual violence to look for, and which words.**
WHY: Already taught by "Recognise sexual violence in material; handle it lawfully.", which lists indirect warning signs (including separating men from women and children) and says survivors and perpetrators use coded language, so ask experts or local groups which terms to search for. The draft also copies two phrases from the guide (14 words of the p. 38 list; "touching or taking down women's clothes would be taboo and humiliating", p. 35).

=== NOTE
Dropped item, if the coordinator wants an extension instead: its facts and pages are correct (Murad Code guide p. 38: proxy-indicator list, choose the indicators at planning, ISIS "slave" market prices; p. 35: slang, memes, hashtags, emojis, "53X", the Myanmar sarong case; p. 28: several searches, platforms and languages). The details the existing technique lacks are the longer indicator list, the planning step and the sarong case. Any reuse must reword the two copied phrases.

=== NOTE
"Never pay for information, and record any costs you cover." is accurate (Eurojust pp. 7 and 15). The p. 15 half comes from the guidelines' section on taking a person's account. I kept it because the rule is about paying sources, not how to question a witness, and p. 7 states it as a general principle. The user excluded witness-questioning advice (DECISIONS.md), so the coordinator should confirm it is wanted. "Find out who else is documenting the same events." mentions repeated questioning only as a reason to coordinate; it gives no questioning advice.

=== NOTE
"Check a broadcast clip against the broadcaster's own copy." ends with the Bemba audio recording CAR-DEF-0001-0830 (Leiden F.4, p. 53: an undated interview recording with no questions, which the prosecution said was a monologue). "Keep the whole recording, not just the clip that matters." in lessons.md already mentions a Bemba "audio monologue" that was refused as an excerpt (Leiden F.1). It is very likely the same recording: both passages call it a monologue attributed to the Secretary-General of the Movement for the Liberation of the Congo. Both descriptions match their passages, so nothing is wrong, but a reader could take them for two recordings.

=== NOTE
"Refer to sources by code, and keep the key somewhere else." states as a flat rule what Eurojust offers more loosely ("such as codes to anonymise sources", p. 10; "consider ... or use codes", p. 37; "as much as possible", p. 38). I left it, because the guidelines do recommend it. It applies to people who give you information, not to online accounts, which "Grade your confidence and keep records." says to name exactly; the draft's wording ("outside source who gave you information") covers this.

=== NOTE
All page offsets were checked with pdftotext and are correct: Leiden PDF = printed + 1 (A.5 p. 15, A.6 p. 17, A.7 p. 18, B.2 p. 21, B.3 pp. 22–23, F.4 p. 53); Eurojust PDF = printed + 2 (pp. 4, 7, 8, 10, 15, 32, 37–38, 39); Murad Code guide and Eyewitness Media Hub PDF = printed (pp. 9, 11, 28, 29, 35, 36, 38; pp. 23–24); Mnemonic Methodology PDF p. 6; Berkeley Protocol p. 47 = PDF p. 60. The Syrian Archive, Kherson and Dart passages were found in the downloaded pages. `check_citations.py` reports no link outside the allowlists. Every `[[...]]` link and `after:` anchor names a real title, and every EXTENSION OLD line is in lessons.md unchanged. I did not run the `apply_additions.py` dry run, because it writes a preview file into the shared folder.

=== NOTE
Style, not fixed because the text is correct: about 30 new sentences run to 28–37 words, mostly because they carry a full source name ("Guidelines published in 2022 by Eurojust and the prosecutor's office of the International Criminal Court ..."). The longest is in the extension of "Describe each saved item so others can use it later." (the sentence on who the archive consulted, 37 words). Two 8-word runs in "Say how you chose the incidents you report." match the Kherson report ("the highest casualty counts among similar incidents in"; "public transport in the Ukrainian-controlled parts of"); they are at the limit, not over it.

SUMMARY: 26 items checked, 8 fixes, 1 drops
