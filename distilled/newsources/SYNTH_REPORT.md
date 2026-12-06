# Synthesis report: new sources (2026-12-06)

Totals: 24 new techniques, 21 existing lines extended (23 extension blocks; "Reduce the impact of graphic material." is extended from two files), 1 tool note, 4 worked cases. No `groups.txt` was needed: after the merge Collecting & preserving has 19 techniques and Archives & the past has 13. `python3 -I scripts/apply_additions.py --dir=newsources --dry-run` succeeds, `check_citations.py` passes on the merged preview and on every output file, every `[[...]]` resolves, and `lessons.preview.md` has been deleted.

How this was checked. Every accepted item was written from an inventory entry with a stated location. The four cases were written from the raw source text in `raw/`, not only from the inventory. Conflicts were judged against the local Berkeley Protocol text (`raw/protocol/BP.txt`): data minimisation (para. 31), misrepresentation and virtual identities (para. 37), VPNs (para. 101), over-collection (para. 147) and collection methods (para. 153). The Protocol has no passage on child sexual abuse material, so that item rests on the Murad guide alone. One limit: I read `lessons.md` as a full list of technique, case and tool-note titles plus the full text of the 21 lines extended; I did not read every step of the 46 existing cases, so overlap with a detail inside an existing case is possible.

## Accepted

### Caulfield (`techniques_caulfield.txt`)
- NEW, Verification: **Check who produced a piece, not just which site carries it.** (B1; pp. 29–31, 35–37)
- NEW, Verification: **Treat a strong reaction to a claim as a signal to check it.** (A1; pp. 7–9 and SIFT)
- NEW, Archives: **Check a page's date against its archived copies.** (D3; pp. 159–161)
- EXT **Read the scanned page, not the OCR text.** OCR joined a headline to a Sears advert (E3; pp. 211–214)
- EXT **Don't take the top result as the answer.** Three ways direct answers fail (E2; pp. 181–189)

### Exposing the Invisible: The Kit (`techniques_eti.txt`, `cases_manhattan_deed.md`)
- NEW, People: **Find the hidden owner in papers a person had to sign.** (A3, E1)
- NEW, People: **Find who shipped to whom in customs records.** (B4; text says the Kit described this in 2019)
- NEW, Sensemaking: **Give the people you accuse a chance to reply.** (G9)
- EXT **Link anonymous sites through shared tracking IDs.** Copied code carries the ID (C5)
- EXT **Identify a ship by its IMO number, then follow its track.** Berth time and draught (B3)
- EXT **Look for the competing explanation.** Table of evidence against rival explanations (F2)
- CASE, People: **Whose money bought the Manhattan penthouse?** (A11; the signatory is not named in our text)

### Verification Handbooks (`techniques_vh.txt`, `cases_westpapua.md`)
- NEW, Sensemaking: **Test a dataset for gaps, duplicates and errors before you analyse it.** (VH2 E1–E6)
- NEW, People: **Search a registry in the script it uses.** (VH2 D9)
- NEW, Geolocation: **Predict the route between sightings, and search the places along it.** (VH2 C7)
- NEW, People: **Judge a suspected bot by several signals, never by one score.** (VH3 A1, A2)
- NEW, People: **Attribute an operation only as far as the evidence goes.** (VH3 B9, B3)
- EXT **Count independent origins, not matching pages.** Quote a sentence from deep in the article (VH3 B4)
- EXT **Record an account's numeric ID, not only its username.** ShamiWitness and Jacksonville examples (VH2 D1; VH3 A10)
- EXT **Convert upload times to the time where the event happened.** Unix time in page source (VH3 D4)
- EXT **Read a weapon's markings, then trace it in trade records.** Amnesty rifle ID (VH2 C14)
- CASE, People: **Who ran the West Papua accounts?** (VH3 ch. 11b; the individual behind the second network is not named in our text)

### Eurojust/ICC guidelines and Leiden Guidelines (`techniques_legal.txt`)
- NEW, People: **When a witness contacts you, note what they know, not their full account.** (EJ-1, EJ-2)
- NEW, Collecting: **Keep the whole recording, not just the clip that matters.** (LG-1)
- NEW, Verification: **Separate what a recording shows from what its narrator says.** (LG-11)
- NEW, Working safely: **Ask for consent to share with investigators, and promise nothing.** (EJ-4)
- EXT **A correct location does not prove the event.** Broadcast date is not filming date (LG-3)
- EXT **Work out date and time from shadows; expect two answers.** Swedish courts accepted it (LG-4)
- EXT **Use dated imagery to find when something changed.** Late images prove less (LG-9)
- EXT **Keep a chain-of-custody log for every item.** History before receipt; access log (EJ-8)

### Mnemonic archives (`techniques_mnemonic.txt`, `cases_alhamidiya.md`)
- NEW, Verification: **Verify with people who did not supply the material.** (M1)
- NEW, Geolocation: **When you cannot measure the sun, set a time window.** (M3)
- NEW, Collecting: **Check regularly which saved items have gone offline.** (M20)
- NEW, People: **Rebuild a commander's career from dated posts, then test official claims against it.** (M26, C2)
- EXT **Hash each file when you collect it, and recheck it later.** Outside timestamp (M16)
- TOOL NOTE, Geolocation: **ARES Crater Analysis Tool** (2026) [unverified], named by the case
- CASE, Geolocation: **The strike on Al-Hamidiya camp** (C1; uses M3, M4, M5, M10, M12, M13)

### Quiztime and Nixintel (`techniques_quiztime.txt`, `cases_quiztime_flight.md`)
- NEW, Geolocation: **Rule a place out with a clue that cannot exist there.** (C1)
- NEW, Images: **Use published schedules to list candidate dates.**
- NEW, Images: **Look up an object in enthusiasts' databases and forums.** (C5 and others)
- EXT **Date a photo from things that change.** Lockdown quiz, several weak clues (C6)
- CASE, Geolocation: **The hotel under the flight path** (C4)

### Digital Digging (`techniques_digitaldigging.txt`)
- NEW, Query craft: **Search for the words the answer would contain.**
- EXT **Try the AI maker's own detector, and treat no result as no answer.** Same image, two answers (November 2025)

### Dart Center (`techniques_dart.txt`)
- EXT **Reduce the impact of graphic material.** Black box, no loop, pause and park, notes and partial screenshots (D1, D2, D3)
- EXT **Make resilience a team practice.** Standard warning line, description, time-codes (D8)

### Eyewitness Media Hub (`techniques_emh.txt`)
- EXT **Reduce the impact of graphic material.** Listen once, then mute (D4)
- EXT **If you manage a team, make asking for help normal.** Spread the load; rotation (D10)

### Murad Code and Open-Source Practitioner's Guide (`techniques_murad.txt`)
- NEW, Working safely: **If you find child sexual abuse material, record its details and report it; never save it.** (M3)
- EXT **Recognise sexual violence in material; handle it lawfully.** Look first for non-survivor material; a public post is not consent (M1, M2)
- EXT **Archive whole sources, and decide what matters later.** No bulk collection where sexual violence may appear (M4)

## Rejected

### Conflict with the Protocol or the guide
- Kit G4 (claims a VPN makes you anonymous; Protocol para. 101 says only that it masks the IP address and adds an encrypted channel, and warns it can be blocked or flagged). Kit G12 (cover stories and backed-up personas) and VH2 X1 (posing as investors with dummy profiles): the Protocol's para. 37 warns against misrepresentation and allows virtual identities for security only. VH3 D8 (hiding who you are in closed groups): same ground.
- Kit G13 (third-party viewers for sensitive files), Kit G14 (PDF copies as backups) and Mnemonic M23 as far as it treats a screenshot as the capture: the guide and the Protocol keep PDFs and screenshots for working notes.
- VH2 X2 (blurring faces with YouTube's tool): conflicts with "Cover a face completely, and hide every other route to the person."
- Mnemonic M21 (archive whole sources, 2026 update): kept out as a new item; the Murad caveat was added to the existing technique instead, because Protocol para. 31 favours itemised over bulk collection.
- Quiztime live mapping of a protest and the image-cleaning tool post: conflict with the guide's safety and verification rules.

### Overlap (existing technique in brackets)
- Caulfield A2, A3, A4, C1, C3, C4 (Read laterally to learn who is behind a source); B2, B3 (Trace every claim back to whoever first recorded it); B4 (reverse image search techniques); C2 (Check a domain's ownership history, not just its old pages); C5–C7 (Look for the competing explanation); C8, C9 (Find out who backs a site or group); D1, D2 (account-checking techniques); E1 (query-wording techniques); E4 (quotation techniques); E5, E6 (existing fact-checker and Wikipedia items).
- Kit A1, A2, A4, A7, A8, A9, A10 (Read company filings, not just the summary; Trace property through the assessor, then the owner's owner); B1, B2, B5 (Trace a component down to the firm that made it); C2, C6, C7 (website techniques); D1, D2 (Save a copy before the page disappears; Wayback techniques); E2 (assessor technique); F1, F3 (Grade your confidence and keep records); G1, G2, G3, G5–G8, G10, G11, G15 (Working safely chapter); H3 (Geolocation chapter).
- VH1/VH2 A1–A11, B2, B4, C1–C6, C8–C13, D2–D8, D10, F1–F6, G1–G5 (Verification, Geolocation, People and Working safely chapters already teach each of these, mostly from Bellingcat and Digital Witness).
- VH3 A3–A9, A11, A12, B1, B2, B5–B8, B10, B11, C1–C9, D1, D2, D5, D9, E1, E2 (existing account, website and synthetic-media techniques).
- Legal EJ-9, EJ-10, EJ-11, EJ-13, EJ-15, LG-2, LG-7, LG-10, LG-14 (Collecting & preserving and Working safely chapters; the Protocol already covers them).
- Mnemonic M2, M4, M5, M7, M9, M14, M15, M17, M18, M19, M22, M24, M27, M28 (Collecting & preserving and Verification chapters; M4, M5, M12 and M13 appear as steps in the Al-Hamidiya case instead).
- Quiztime C2, C3, C7 and the remaining solutions (existing geolocation techniques; one flight case was enough).
- Wellbeing D5, D6, D7, D9, D11, D13, M5, M6, M7, M8, M11, M12, M13 (Reduce the impact of graphic material; Make resilience a team practice; List everyone your work could put at risk).

### Dated tool
- Caulfield D4, D5 (index-date trick, Google cache, Politwoops); VH1 B3 and VH2 tool lists (Topsy, Google+, old YouTube clues); VH3 tool lists (CrowdTangle, TweetDeck, ad libraries as they were in 2020); Kit C3, D3 and vendor lists; Mnemonic M11, M25, M29 (in-house tools; 2023 Twitter changes).

### Out of scope
- Interview technique and physical or courtroom procedure: VH1 B1, Kit interview chapter beyond right of reply, Kit A5, A6, H1, H2, EJ-3, EJ-5, EJ-6, EJ-7, EJ-12, EJ-14, LG-5, LG-6, LG-8, LG-12, LG-13, VH3 D6, D7, E3, Wellbeing M9, M10.

### Too weak
- Kit B6, C1, C4, C8, F4, F5; VH3 D3, F1, F2, F3; VH2 X3; Mnemonic M6, M8 (one example each, or advice too general to act on).

### Uncertain location or attribution
- Kit geolocation chapter (undated in the allowlist; its Tobruk example was not used).
- Mnemonic C3 (Al-Jinah mosque strike): left out, as DECISIONS.md says.
- Nixintel post with the place name spelt "Portrou": spelling could not be confirmed.
- VH3 ch. 10 gives the El Paso posting time as "10:15 a.m. Central Time", but El Paso is on Mountain Time. Our text says only "minutes before the shooting began".
- The Bellingcat Toolkit was not cited, as DECISIONS.md says.

## Decisions for the user
1. **Undated source.** Syrian Archive's "Methods and Tools" page shows no date. Two items cite it as "undated". Accept that form, or drop the two items (Verify with people who did not supply the material; the outside-timestamp sentence)?
2. **The 38% sentence.** The existing line in "If you manage a team, make asking for help normal." misdescribes who was surveyed. The Eyewitness Media Hub report (p. 7) says human rights and humanitarian professionals. An extension cannot change existing words, so this needs a hand edit of `lessons.md`.
3. **Child sexual abuse material.** The new technique is an exception to "Save a copy before the page disappears." It sits in Working safely & ethically with a link to that technique. Should the preservation chapter and the checklist also state the exception?
4. **Bulk collection.** "Archive whole sources, and decide what matters later." now carries a caveat for sexual-violence material. The Protocol (para. 31) prefers itemised collection in general. Should the technique be rewritten more broadly?
5. **Years for Kit chapters.** Citations use the year of the last update shown on each page (2019 to 2023). The Kit example of customs data is from 2019 and says so.
6. **Witnesses.** The Verification Handbook's questions for testing a witness (VH1 B1) were left out, because the Eurojust/ICC guidelines advise against taking detailed accounts where a criminal case may follow. Confirm, or add them for journalism-only work.
7. **Nixintel.** Six Nixintel posts are cited, all paraphrased and linked. DECISIONS.md allows this; the inventory asks the user to confirm that players' blogs count as Quiztime solutions.
8. **Named people.** The cases name Kenneth C. Griffin (confirmed by his company, per the Kit) and Major General Nayouf (named by Syria's Ministry of Interior). They do not name the deed signatory or the operator of the second West Papua network, though the sources do.
9. **robots.txt.** The Kit's advice to read robots.txt for unlisted files (C1) was left out as too weak and close to probing a subject's site. Say if you want it.
10. **Case chapters.** Two cases went to Geolocation & maps and two to People, organizations & specialized collections. Collecting & preserving still has no case of its own.
