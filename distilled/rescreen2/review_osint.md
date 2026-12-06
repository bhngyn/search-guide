# Review: techniques_osint.txt (OSINTme and Dutch OSINT Guy re-screen), 2026-12-06

Checked all 21 blocks against the saved posts in `raw/osint/` (3 new techniques, 9 extensions, 9 tool notes). Locations, dates, titles (post h1) and citation forms are right; every OLD line occurs once in `lessons.md`; `check_citations.py` reports nothing outside the allowlists.

=== FIX | techniques_osint.txt
OLD: His other checks, such as the hologram and the UV marks, need the card in your hand.
NEW: Several of his other checks, such as the hologram and the UV marks, need the card in your hand.
WHY: Not all the remaining checks need the card: section 1 of the post (photograph does not meet the issuing authority's standards) can be done from a picture (2020_04_05 text, "## 1. Photograph").

=== FIX | techniques_osint.txt
OLD: In two examples on the OSINTme blog in 2021, changing 200x to 2200x in one image address, and 250x250 to 1250x1250 in another, returned larger images.
NEW: The OSINTme blog gave two examples in 2021. In one image address it changes 200x to 2200x, and in another it changes 250x250 to 1250x1250, to ask for a larger image.
WHY: The post only tells the reader to "try switching" the values; it does not report what the changed addresses returned (2021_09_30 text, section 5).

=== FIX | techniques_osint.txt
OLD: AI summaries can also drop the decisive detail. Nico Dekens, a former Dutch law-enforcement intelligence analyst, adds that an AI summary often strips out contradiction, sarcasm, uncertainty and local context, and can blend what is known with what is assumed or guessed. Before you rely on a summary, he suggests asking which original sources are behind it and what would disprove it. He also says to check enough of the original material yourself. A summary of one education study implied that an AI tutor raised exam scores. The paper itself found that students using it scored the same as the control group.
NEW: AI summaries can also drop the decisive detail. A summary of one education study implied that an AI tutor raised exam scores. The paper itself found that students using it scored the same as the control group. Nico Dekens, a former Dutch law-enforcement intelligence analyst, adds that an AI summary often strips out contradiction, sarcasm, uncertainty and local context, and can blend what is known with what is assumed or guessed. Before you rely on a summary, he suggests asking which original sources are behind it and what would disprove it. He also says to check enough of the original material yourself.
WHY: Format: the insertion split the existing claim ("can also drop the decisive detail") from its example (the education study). Moved the three new sentences after the example; wording unchanged.

=== FIX | techniques_osint.txt
OLD: Your internet provider can still see what you do. Some sites and countries block VPNs
NEW: In private mode your internet provider can also still see what you do. Some sites and countries block VPNs
WHY: The post says this about private browsing mode only ("your ISP can still see what you are doing online", 2021_11_30 text line 12). Standing alone in a paragraph about VPNs it reads as a claim about VPNs, which the source does not make.

=== FIX | techniques_osint.txt
OLD: So try synonyms, and when a result is close, open it and look through its related images.
NEW: So try synonyms, and when a result is close, open it and look through its related images. The volunteer says that following related images does not always work.
WHY: Hedge dropped: the interviewee says of the related-images step "It doesn't always work, but it's a pretty helpful tool" (2020_09_13 text line 61).

=== FIX | techniques_osint.txt
OLD: - **WiGLE for a Wi-Fi name seen in footage** (2026): [unverified].
NEW: - **WiGLE for where a Wi-Fi network has been observed** (2026): [unverified].
WHY: The post never describes a network name visible in a photo or video. Its worked example starts from a photo already geolocated by visual clues and then reviews WiGLE records around that address (wardriving text lines 272-276).

=== FIX | techniques_osint.txt
OLD: If a photo or video shows a distinctive network name, a search there can support a location you have already worked out from what the image shows.
NEW: If you have a distinctive network name or hardware identifier, you can search for it there and see where it has been observed. In Dekens's worked example, a photo has already been located from what it shows, and the investigator then reviews the WiGLE records around that address as a further, historical layer.
WHY: Same point: "a photo or video shows a network name" is not in the source. The post says to search a distinctive SSID or BSSID (line 231) and, in the example, to review observations around the candidate location (lines 274-276).

=== FIX | techniques_osint.txt
OLD: A network name (SSID) is easy to reuse or change, and the hardware identifier (BSSID) is the more specific match.
NEW: A network name (SSID) is easy to reuse or change. The hardware identifier (BSSID) is the more specific match, but it can also change when hardware is replaced or reconfigured.
WHY: Limit dropped: the post says BSSIDs "can be virtualised or change with hardware and configuration" and are "not an identity document" (lines 64, 78, 248).

=== FIX | techniques_osint.txt
OLD: A signal can be received well beyond the building that hosts it.
NEW: A signal can reach far outside the building where the access point is.
WHY: Near-copy of line 250, "A radio can be heard well beyond the building that hosts it" (seven identical words in a row, distinctive phrase).

=== FIX | techniques_osint.txt
OLD: - **Capture tools that log and hash as you browse** (2026): [unverified].
NEW: - **Capture tools that record pages as you browse** (2026): [unverified].
WHY: The post mentions a hash only for the original OSIRT browser; it does not say Hunchly, Forensic OSINT or Paliscope hash captures (2026_09_30 text, OSIRT quote and the PS list).

=== FIX | techniques_osint.txt
OLD: The author warns that an isolation product run on your own premises does not hide who you are, because the traffic still leaves from a network attributed to your organisation.
NEW: The author warns that an isolation product run on your own premises does not hide who you are unless you add other means of doing that, because the traffic still leaves from a network attributed to your organisation.
WHY: Condition dropped: the post says on-premises deployment removes managed attribution "unless you have ways to configure additional resources towards that area" (2026_09_30 text, Ericom Shield).

=== NOTE
Extensions whose OLD line another pending draft also extends (merge in one run): "Write the report for its readers" (rescreen2/techniques_protocol.txt; its Protocol sentences on gaps, uncertainties and methods overlap the three sentences added here, so the merged text may need one of the two "say what you could not answer / gaps" statements trimmed); "Hide your connection, and know what that does not hide" (rescreen2/techniques_protocol.txt and newsources2/techniques_eti.txt; no overlap in content); "When image matching fails, describe the image in words" (newsources2/techniques_cfq.txt; no overlap); "Identify a ship by its IMO number, then follow its track" (rescreen2/techniques_bellingcat.txt; no overlap).

=== NOTE
Partial duplicates. (1) Tool note "Capture tools…": lessons.md line 876 already says "Paid tools such as Hunchly record every page you view as you browse"; the note adds detail and three more tools, so it is kept. (2) Tool note "OCCRP Aleph": newsources2/techniques_eti.txt names Aleph inside a technique on mass-registration addresses, with no tool note; no conflict, but the two should agree on access status. (3) The dedicated-machine, virtual-machine and Tails advice in OSINTme's 2019 setup posts is already carried by rescreen2/techniques_protocol.txt and newsources2/techniques_eti.txt. No new technique in this draft duplicates the guide or another draft (grepped PESEL, emoji, Mokum, Overpass, Mapillary, KartaView, WiGLE, Reveddit, TGStat, Lyzem, image-address terms).

=== NOTE
"Check an identity document against its own details": the last sentence ("the method can be tried elsewhere: look up how a country forms its identity numbers, postcodes and addresses…") is the drafter's generalisation, not in the post, which covers Polish cards only. It is hedged and follows from the text, so I left it; the coordinator may prefer to cut it. The name check (Ukrainian names with Polish parents' names) is the source's own and its caveat is kept.

=== NOTE
Tool note "Reddit: searches from Google and third-party tools": Reddit User Analyser and Redditmetis build an activity profile of one account. The draft describes them neutrally and omits the post's searches for emails, phone numbers and "my ex", but the coordinator may want this note to point to the guide's privacy techniques, since the drafter rejected other posts for profiling private people. Nothing in the note conflicts with the Berkeley Protocol; the research-identity text in the opsec extension is unchanged from lessons.md and keeps the terms-of-service caveat.

=== NOTE
Title-only rejections spot-checked in raw/osint/osintme/text: setup parts 1 and 2 (2019), Tricky Thursday #1 (2019-10-24), #2 keyloggers and #5 malware, vishing (2021-06-24), cloud OSINT (2021-10-17), layoffs (2022-09-30), ransomware resources (2024-09-20), Pentest+ (2022-05-10). No clearly missed technique. Setup part 2 gives two usable points (revert a virtual machine to a snapshot after opening risky files; an Android emulator for app-only platforms), but both are already in the guide or a pending draft (protocol VM extension; tool note "Virtual Android device for phone-only apps", 2018). The vishing post's phone-number variant searches are covered by "Collect all readable text, then search the rarest in quotes". The cloud post's bucket-search tools find unintentionally exposed storage, which fits the drafter's "unsecured systems" rejections.

=== NOTE
Minor, no fix made: the Cities citation title contains a "|" character (it is the post's real h1); check that it survives apply_additions.py and the build. Spelling of organisation/organization is mixed in lessons.md itself, so the draft's "organisation" was left. The draft's "vest" for the source's "tanktop" is British usage and was left.

SUMMARY: 21 items checked, 11 fixes, 0 drops
