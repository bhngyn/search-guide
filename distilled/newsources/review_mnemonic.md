=== FIX | techniques_mnemonic.txt
OLD: The second list might hold local journalists, rights defenders and aid workers. Syrian Archive works this way, and never uses a source to verify its own material.
NEW: The second list might hold citizen journalists, human rights defenders and humanitarian workers. Syrian Archive works this way: the sources it collects material from are not on its list of verifiers.
WHY: Page section 2 says verifiers are "citizen journalists ... based in Syria and abroad" (not "local"), and only that collection sources "do not comprise part of the database for verification"; "never" is too strong, because the same page says the team contacts sources directly, when possible, to confirm locations.

=== FIX | techniques_mnemonic.txt
OLD: Sudanese Archive said it could not assess claims that the strike happened at 6 a.m.
NEW: Some posts claimed that the strike happened at about 6 a.m. Sudanese Archive said it could not assess this without more information.
WHY: Source ("Date and time of incident"): "Some posts claimed the event occurred at about 6 am, however Sudanese Archive was not able to assess this without further information"; the draft dropped "some", "about" and the condition.

=== FIX | techniques_mnemonic.txt
OLD: The record shows how much evidence now survives only in your archive.
NEW: The record shows how much of the material you saved has since been removed from the platforms.
WHY: The May 2023 report says only that records are "no longer available online" and that tracking shows the scope of removals; it does not say the archive holds the only surviving copy.

=== FIX | techniques_mnemonic.txt
OLD: Supporters' accounts often congratulate officers on new posts and name their units.
NEW: Supporters' accounts may congratulate officers on new posts and name their units.
WHY: "often" is not in the source; the report shows such posts for these officers but makes no claim about frequency.

=== FIX | techniques_mnemonic.txt
OLD: The posts put him at the 102nd Regiment in Aleppo through 2016 and at the 147th Regiment by January 2017.
NEW: Posts from July to November 2016 named him as commander of the 102nd Regiment in Aleppo, and he was appointed to the 147th Regiment by January 2017.
WHY: Source ("102nd Regiment") cites 2016 posts for July, August, October and November, not the whole year; "through 2016" overstates.

=== FIX | techniques_mnemonic.txt
OLD: Syrian Archive concluded that the official date appears to be wrong.
NEW: Syrian Archive said these posts contradict the ministry's date, and indicate he was not appointed until late in 2017.
WHY: Source says the posts "contradict" the MoI's claim and that documentation "indicates that he was not appointed to this position until late in 2017"; it does not call the date wrong.

=== FIX | techniques_mnemonic.txt
OLD: An outside timestamp can cover part of that gap. Syrian Archive records two hashes for each file, MD5 and SHA-256. It also has its files timestamped by Enigio Time, an outside company.
NEW: Syrian Archive records two hashes for each file, MD5 and SHA-256. It also has its files timestamped by Enigio Time, an outside partner. It says it does both to prove that files have not been changed since they were archived.
WHY: Page ("Preservation") gives one purpose for hashing and timestamping, data integrity; it does not say a timestamp shows when or by whom a file was collected (an inference carried over from inventory line 239), and it calls Enigio Time "a third party collaborator", not a company. This FIX applies to the NEW: line of the EXTENSION only.

=== FIX | cases_alhamidiya.md
OLD: On 27 April 2026, groups in Sudan reported a strike on Al-Hamidiya
NEW: On 27 April 2026, NGOs and news outlets reported a strike on Al-Hamidiya
WHY: The source names the Emergency Lawyers Group, Committee for Justice and news organisations; it does not say they are in Sudan.

=== FIX | cases_alhamidiya.md
OLD: The obvious approach is to rely on the statements of local groups and news outlets, which named the camp, the time and the attacker. Sudanese Archive collected these statements but did not rely on them. The statements disagreed on details, and none gave an exact location.
NEW: The obvious approach is to rely on the statements of NGOs and news outlets, some of which named the camp, a time and an attacker. Sudanese Archive found many such text statements, but they made claims without showing the incident. It could not assess some of the claims, such as a strike time of about 6 a.m.
WHY: "Methodology" says the text content "made claims or statements but did not depict the incident itself"; the source does not say the statements disagreed or that none gave an exact location (at least eight posts named block 4), and it does not call the groups local.

=== FIX | cases_alhamidiya.md
OLD: Six of them held photos or video that could be examined.
NEW: In the end, six posts held photos or video that could be examined.
WHY: Source says "Ultimately six posts were identified containing visually-examinable content"; it does not say the six are a subset of the 30 records.

=== FIX | cases_alhamidiya.md
OLD: Free satellite imagery from Copernicus, at 10 metres per pixel, suggested a change near that spot, but was too coarse to confirm it. The team obtained high-resolution imagery. It showed a crater-shaped feature that matched the videos.
NEW: Satellite imagery from Copernicus, at 10 metres per pixel, suggested there may have been a change near that spot, but was too coarse to confirm it. The team bought high-resolution imagery. It showed what appears to be a crater-shaped feature, in a place that matched the videos.
WHY: "Free" is not in the source; source hedges with "may have been a change" and "what appears to be a crater-shaped feature"; "Methodology" says the high-resolution imagery "was purchased".

=== FIX | cases_alhamidiya.md
OLD: The crater looked 3 to 5 metres wide in the footage
NEW: The crater looked about 3 to 5 metres wide in the footage
WHY: Source: "appears to be approximately 3-5 meters in diameter".

=== FIX | cases_alhamidiya.md
OLD: Use this when footage has no landmark.
NEW: Use this when the posts name a place that the map does not label under the same name.
WHY: The footage did have features: the team matched buildings in it to the satellite image. What was missing was a map label for "block 4".

=== NOTE
"Methods and Tools" date (https://syrianarchive.org/en/about/methods-and-tools/), checked in raw/mnemonic/syrianarchive__mt.html: "undated" is correct. The rendered page shows the title "Methods and Tools", a table of contents and the site footer, and no date, year or copyright line. In the embedded page data the page's "Date" field is null. The only dates are content-management fields that readers do not see: createdAt 2024-09-12 and updatedAt 2025-09-11 (English and Arabic versions alike). The only years in the body text are "late 2011-early 2012" (when sources began publishing). Inventory S4 adds that the model has been in place since 2014; that year is not on this page (it is on the takedown report). If the coordinator wants a date, "undated (page data last edited September 2025)" is the most that the download supports.

=== NOTE
The body of "Methods and Tools" is not in the downloaded page's visible HTML; it is only in the embedded page data (props.pageProps.page.Content), which is what I checked. I did not load the live page.

=== NOTE
Locations confirmed: source-separation item = section "2) Establish database of credible sources for verification"; hashes and Enigio Time = "Preservation" paragraph; takedown counts = May 2023 report (printed date June 6, 2023; "As of 05/06/2023" read as 5 June 2023, which fits a May report published on 6 June; in that sentence "At least" attaches to the tweet count, and the draft's wording keeps that); Nayouf = sections "102nd Regiment", "147th Regiment", "105th Brigade"; Al-Hamidiya = "Methodology and Content Identified", "Co-location", "Geolocation", "Date and time of incident", "Crater or munition remnants", "Casualties", "Conclusion". All numbers, names, coordinates and dates not listed in a FIX match. Citation years match allowlist_mnemonic.json (2023, 2026, 2026). scripts/check_citations.py passes on both draft files.

=== NOTE
No copied wording found: no run of more than 8 identical words apart from titles and names. No conflict with the Berkeley Protocol found (BP.txt has no passage on outside timestamps; the Protocol-based hash advice in the OLD line is untouched). The extension's OLD line matches lessons.md line 836 exactly, and the draft only inserts whole sentences and appends one citation. All seven `[[...]]` and `after:` titles exist in lessons.md. The case has five fields plus Techniques used, six steps and one Key step.

=== NOTE
Editorial sentences that the sources do not state but which I left, as reasoning that follows from the text: "If the person who sent you a video also confirms it, you have one source, not two" and "It also tells you which items you cannot collect again" (true only for items whose every copy has gone). Cut them if strict sourcing is wanted. The technique "Verify with people who did not supply the material" also sits close to the existing "Confirm a fact through independent routes" and "Count independent origins, not matching pages"; the coordinator may prefer it as an extension. Syrian Archive's practice of contacting sources to confirm locations should not be added without the guide's existing warning that contact can put a person at risk (inventory line 132).

=== NOTE
ARES Crater Analysis Tool note: accurate to the source (inputs: crater radius and surface type; output roughly 118 kg TNT equivalent; "only a very rough assessment"). The source links the tool to armamentresearch.com, which is not an approved source and is rightly not cited. Status [unverified] is right; no check was recorded.

SUMMARY: 7 items checked, 13 fixes, 0 drops
