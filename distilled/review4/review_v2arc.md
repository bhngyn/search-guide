# Review `v2arc` (second pass): "Archives & the past" and "Collecting & preserving" (lessons.md lines 801–1026)

Reviewer key `v2arc`, 2026-12-06. Checked against the local source copies named in `distilled/review3/BRIEF.md` and the six Bellingcat articles saved in `distilled/review3/raw/arc/`. Nothing was fetched and no tool was tested on the live web. Decisions in `distilled/review3/COORD.md` are not re-proposed.

=== FIX | lessons.md
OLD: Add a word such as directory, yearbook, logbook, plat, gazetteer, menu or finding aid.
NEW: Add a word such as directory, yearbook, album, archive or museum.
WHY: [CITATION] "logbook", "plat", "gazetteer" and "menu" are not offered as query words in any of the four cited sources (grep of the three posts: no "logbook", "menu" or "gazetteer"; "plat" appears only as a document Russell found). The cited posts do give "directory", "yearbook" and "album" (Thorpe, 2012) and "archive", "museum", "collection" (collections post, 2020) — evidence: data/text/4662572663358643831.txt line 105 ("consider adding in a descriptive term (e.g., "directory" or "yearbook" or "album")"); data/text/6316611341225235153.txt lines 69–79, 103 ("I use list of, collection, museum, and archive the most").

=== FIX | lessons.md
OLD: City directories give occupations and addresses. A directory may not list everyone.
NEW: City directories give occupations and addresses, and land-grant plats, which are maps of land parcels, give ownership. A directory may not list everyone.
WHY: [CLARITY] The sentence about plats sat after the Chinatown example, where it read as a stray remark. Moved next to the sentence about directories (see the next block, which removes it from its old place). No fact changed.

=== FIX | lessons.md
OLD:  Land-grant plats, which are maps of land parcels, give ownership. Adding the word can also fail
NEW:  Adding the word can also fail
WHY: [CLARITY] Second half of the move in the block above.

=== FIX | lessons.md
OLD: Look at the ads and legal notices as well as the articles, because they record prices, addresses and land sales.
NEW: Look at the legal notices as well as the articles, because they record land sales and mortgages, and so show who owned what and when.
WHY: [CITATION] None of the three cited posts mentions advertisements, prices or addresses (grep for "ad", "advertis", "classified": no hits). The Carquinez post supports legal notices that record sales, a mortgage and ownership — evidence: data/text/902343631829475584.txt ("the record of many sales published in the local press", "some of these notices also tell us who owned what, and when, and how much they owned", "George McNear mortgaged 3866 acres"). The first pass noted this and left it.

=== FIX | lessons.md
OLD: answer-searching-for-place-where-things.html); [Parrotfish and sand production (part 2), 2013](https://searchresearch1.blogspot.com/2013/09/parrotfish-and-sand-production-part-2.html)
NEW: answer-searching-for-place-where-things.html); [Parrotfish and sand production (part 2), 2013](https://searchresearch1.blogspot.com/2013/09/parrotfish-and-sand-production-part-2.html); [The Greek Islands: Birth and Graffiti?, 2016](https://searchresearch1.blogspot.com/2016/11/answer-greek-islands-birth-and-graffiti.html)
WHY: [CITATION] "Find material that has not been digitised." tells the reader to use finding guides, but none of its three cited posts mentions one (they support WorldCat, database coverage, interlibrary loan and archivists' mailing lists). The 2016 Greek Islands post does: Russell found the logbook entry in a finding guide, "an index to archives and manuscripts in other places", and the logbook was not online. Adding that post as a source supports the sentence — evidence: data/text/4299282948751819815.txt ("This book is called a finding guide and is an index to archives and manuscripts in other places"; lesson 2, "Sometimes you have to go offline"). URL is in data/posts.json.

=== FIX | lessons.md
OLD: County historical societies, city libraries, park histories, and municipal planning or cleanup PDFs hold photos, maps and site histories. These sources rarely rank in search results, so call or email the archivist. Log your request even if they cannot help.
NEW: County historical societies, local libraries, local history websites and a city's cleanup reports hold photos, maps and site histories. Some of what they hold is not online. In 2024 Russell found a reference to a 1937 map of shellmounds in the archives of the San Mateo County Historical Association. The map was not online, and could be seen only by visiting the archive.
WHY: [CITATION] "park histories", "municipal planning", "rarely rank in search results", "call or email the archivist" and "Log your request even if they cannot help" are in none of the three cited posts. The posts support a county historical society and libraries (wreck post, 2014), a city cleanup PDF and a local history site (steel post, 2019), and an offline map that had to be seen in person (shellmounds post, 2024) — evidence: data/text/1357673878461352931.txt ("Local historical societies and libraries often have great local historical information"); data/text/3566353695399479366.txt ("a link to a PDF from about the city's efforts to clean up the beach"; goletahistory.com); data/text/2110896440283106614.txt ("map of shellmounds made by ... Jerome Hamilton in 1937 ... in the San Mateo County Historical Association archives ... it wasn't online, but if you just could stop by and visit the archive, you could see the map in person"). The advice to contact an archivist is already given, with sources, in "Find old aerial photographs through the collection that holds them." and "Call or write to the person who knows".

=== FIX | lessons.md
OLD: use filetype:pdf in your query or open
NEW: use `filetype:pdf` in your query or open
WHY: [CLARITY] The operator is written as inline code everywhere else in the guide (for example in "Name the document type in the query."); here it was plain text.

=== FIX | lessons.md
OLD: If one scan is illegible or has missing pages, compare copies in Google Books, HathiTrust and the Internet Archive.
NEW: If one scan is hard to read, look for other scans of the same book in HathiTrust and the Internet Archive. In 2021 Russell found a Google Books scan of a 1486 book difficult to read, and found better scans in both.
WHY: [CITATION] None of the four cited sources mentions HathiTrust, missing pages or comparing scans (grep "hathi", "missing", "illegible": no hits; the Thorpe post only links one archive.org copy). A post that does support the advice is the 2021 update on the Boke of Saint Albans; "missing pages" is in neither, so it is dropped — evidence: data/text/8669203764099122691.txt ("printed at Saint Albans ... in 1486 ... Alas, that scan is difficult to read ... But by searching for [ Boke of Saint Albans ] in the Hathi Trust and in the Internet Archive, I managed to find a couple more high-quality scans of facsimiles"). The next block adds that post to the citations.

=== FIX | lessons.md
OLD: answer-can-you-find-original-source-of.html); [Web Literacy for Student Fact-Checkers, 2017, pp. 211–214]
NEW: answer-can-you-find-original-source-of.html); [Update: What's that group of animals called?, 2021](https://searchresearch1.blogspot.com/2021/12/update-whats-that-group-of-animals.html); [Web Literacy for Student Fact-Checkers, 2017, pp. 211–214]
WHY: [CITATION] Source for the corrected HathiTrust sentence in the block above. The URL is in data/posts.json (id 8669203764099122691, published 2021-12-03).

=== FIX | lessons.md
OLD: Marketplace listings on sites such as eBay and Etsy often show a photo of a whole dated page.
NEW: Listings on eBay and other for-sale sites can show a photo of a whole dated page.
WHY: [CITATION] Etsy is not in the cited post, and "often show a photo of a whole dated page" generalises one find. Russell names eBay and "other for-sale sites" and describes one listing of a single newspaper page — evidence: data/text/8149744774399851788.txt ("The seller is counting on someone wanting a single page of an archival newspaper"; lesson 3, "Don't underestimate the value of eBay and other for-sale sites").

=== FIX | lessons.md
OLD: to the Indian towns to invite them to make peace.
NEW: to the Indian towns with an invitation to make peace.
WHY: [CLARITY] "them" had no clear referent (the towns, or the two envoys just named). No fact changed.

=== FIX | lessons.md
OLD: It found little in the newspaper archive or in Google Books. He then searched the newspaper archive again, one height at a time, going down by one hand each time.
NEW: It found nothing about tall horses in the newspaper archives, and he noted that the number-range operator did not seem to work there. So he searched the Google newspaper archive one height at a time, going down by one hand each time.
WHY: [ERROR] The post does not say he searched Google Books for the horse, and it gives the reason for the one-height-at-a-time searches, which the case left out — evidence: data/text (Horses answer, 2014): "I couldn't believe that all those archival newspapers didn't have ANYTHING about tall horses, so I revised my strategy to search the Google Newspaper Archives for ..."; "Why did I do it this way? Because the number range operator doesn't seem to be working in newspaper archives". This also agrees with the tool note "Number-range operator ... was already failing inside newspaper archives in 2014".

=== FIX | lessons.md
OLD: The Wayback Machine captures video and dynamic content, but inconsistently, and it does not archive pages that need a login and password.
NEW: The Wayback Machine can save video and dynamic content, but not consistently, and it cannot save pages that sit behind a login and password.
WHY: [COPY] The sentence followed the source's wording for about fifteen words — evidence: WITNESS, Archiving Video for Human Rights, 2026, p. 77 ("Wayback Machine captures videos and dynamic content, but inconsistently, and does not archive webpages that require a login and password"). Reworded; facts unchanged.

=== FIX | lessons.md
OLD: A date range makes the export faster.
NEW: A date range makes the export faster. In 2022 Bellingcat said the export was not available on macOS. In 2023 WITNESS said Mac users had it only in the version of Telegram Desktop from Telegram's website, not the App Store version.
WHY: [HEDGE] Both cited sources put a condition on the export step, and the technique dropped it (only the tool note has it) — evidence: distilled/review3/raw/arc/...2022-03-08-how-to-archive-telegram-content...txt ("However, this feature is unavailable on Mac OS"); distilled/rescreen2/raw/witness/telegram.pdf p. 2 ("Mac users: Export Chat History is only available on the version of Telegram Desktop available on the website, NOT in the version available through the Apple App Store").

=== FIX | lessons.md
OLD: On Signal, zip the video before sending, which has a 100 MB limit.
NEW: On Signal, zip the video before sending; Signal has a 100 MB file size limit.
WHY: [CLARITY] "which" had no clear referent. Source wording for the fact: WITNESS 2026 p. 63 ("although there is a 100MB file size limit").

=== FIX | lessons.md
OLD: Courts have discounted images that were edited.
NEW: A court has discounted photographs partly because they were edited.
WHY: [HEDGE] The item gives one case (Mladić), and in it the editing was one of two reasons, as the item itself goes on to say; "Courts have" generalises it — evidence: distilled/newsources/raw/legal/leiden.pdf, guideline B.3, pp. 22–23 ("Firstly, the Chamber found that the photographs did not in fact depict the same crater ... Secondly, editing software was used").

=== FIX | lessons.md
OLD: WITNESS's 2026 archiving guide adds four points.
NEW: WITNESS's 2026 archiving guide adds several points.
WHY: [CLARITY] The sentences that follow give six points, not four (camera file names; folder structures; when to rename; synced folders; RAID; a copy with another organisation). All six are in the guide (pp. 55, 87–88, 105, 109–110).

=== FIX | lessons.md
OLD: calls this step crucial, although the details are added after an item is preserved.
NEW: calls this step crucial, although the metadata itself is added after an item is preserved.
WHY: [CLARITY] "the details" was unclear — evidence for the meaning: distilled/newsources/raw/mnemonic/sa_about_full.txt ("Adding metadata happens after content is preserved but it is crucial to define a metadata scheme before collecting and processing content").

=== FIX | lessons.md
OLD: by the next day you may have forgotten the source, and then the work is lost.
NEW: by the next day you may have forgotten the source, and then you have to start again.
WHY: [HEDGE] Overstated. Russell lost track of where his datasets came from and had to restart; the work was not lost — evidence: data/text (The next day... How many students?, 2014): "I closed all of my open tabs and spreadsheets and started from scratch ... Overnight, though, all that temporary knowledge was lost"; lesson 3, "I wouldn't have had to shut everything down and restarted".

=== FIX | lessons.md
OLD: Ask a second person to check the data.
NEW: Check that the data is what you think it is. In 2022 Russell imported a table in which a column of numbers had come in as text, and he noticed only because sorting put 7,681 before 706.
WHY: [CITATION] None of the four cited posts says to ask a second person (grep for "second", "someone else", "colleague", "check": no such advice). What the 2022 post does say is to check the data yourself, with this example — evidence: data/text/93086915218615685.txt ("column J ... it's a text field, not a number ... sorting text like this gives you a sort where 7,681 precedes 706"; lesson 2, "ALWAYS check that your data is what you think it is").

=== NOTE
1. Reasoning added by the guide in the case "The names carved on a statue base". Step 5 says "A commodore's travels are better recorded than those of the officers under him.", and the lesson says the companion should be someone who "is better documented". The post does not say this. Russell's lesson is only to search for someone who "must also be closely related" to the person (data/text/4299282948751819815.txt, lesson 3). The sentence is not attributed to Russell and is reasonable, so under the COORD decision on the globe case ("keep: guide's reasoning, logically sound") I left it. If the rule is that nothing may be added, cut the step-5 sentence and "and is better documented" in the lesson.

=== NOTE
2. Small list items that are not in the item's cited sources, left unchanged because they are general advice and not facts about what someone did. (a) "Date a physical change with dated imagery and maps.": "Street View's time travel feature" is in none of the four cited posts (2013–2015; grep "street view": 0 hits); the tool note has it with the date 2014. (b) "Read sources in other languages, including the local one.": "municipal records" is not in either cited post (the Eiffel Tower post covers French Wikipedia and French newspaper archives; the 2012 post covers a book title in Catalan). (c) "Save a copy before the page disappears.": "government reports" in the first sentence is not in the five cited posts; the Digital Witness pages cited for the .gov link-rot study may cover it. (d) "To collect at scale, find a tool and test it on a sample.": "Check the site's terms of service, collect only what you need, and keep the raw output unchanged." has no counterpart in the five cited posts; it matches the Protocol's data-minimisation principle (p. 13), which this item does not cite. (e) "Use local and offline sources." and "Find old aerial photographs...": after the FIX above, the first item no longer tells the reader to contact the archivist; if that advice should stay there, add " See: [[Call or write to the person who knows]]." before its citations.

=== NOTE
3. Not verifiable here. (a) Digital Witness is still not in this container. The list in the first-pass NOTE 2 stands unchanged (parts of 11 techniques and 2 tool notes). One more sentence that probably rests on it: "In 2017 YouTube's automated filters removed thousands of videos that documented atrocities in Syria." in "Archive a post when you first see it." is in none of the item's sources I could open (Bellingcat 2018 mentions deletion of Syria videos under YouTube's policies but gives no year or number; Bellingcat 2023, Protocol p. 58, the Kit chapter and WITNESS 2026 pp. 77–78 do not have it). (b) "Since reports in 2026 that archive.today altered some captures" (same item) and the archive.today tool note carry no citation; this is the user's decision of 2026-12-06 and is not re-opened. (c) The 2014 WITNESS chart ("Transferring Human Rights Video Online", p. 2) is still not saved locally; the sentence matches the quotation in `distilled/witness_library/inventory_B.md`. (d) Uncited tool notes with [unverified] chips, and the self-test statements (hash commands on 4 December 2026, yt-dlp option list on 5 December 2026, "The code repository was still being updated in November 2026"), cannot be checked without live testing.

=== NOTE
4. Checked and found correct (points the first pass checked by search, or did not mention). Dimitrova's four pieces of advice and her background (Kit, navigating-libraries, lines 283–311; "Published November 2021"). The CIA Torture Unredacted passage (Kit, signs-symbols, lines 720–765; "Published March 2020"). HISTINT figures (over 1,200 entries, a bit under 800, filed five times, OSSIAN unredacted in four). The 1918 influenza example (no hits / over 100; 7 October and 18 December 1918; no "The End" article). English Camp (1964 book, about 1885, DeGolyer Library). Caulfield pp. 159–161 and 211–214. van Ess (Lana Clarkson page, 10 March 2004) and Zadrozny (archive.is prefix search). The whole of the aerial-photograph technique. All five cases step by step against the answer posts (Delos, Truman, horses, globe) and the OSINTme post. Protocol pp. 7, 13–14, 23, 25, 45, 47, 49, 58, 59, 61, 62, 78, 86. Eurojust/ICC pp. 32, 37, 38. Leiden A.1, B.3, F.1. Murad guide pp. 14, 52–53. WITNESS 2026 pp. 41–44, 55, 63, 70, 72–75, 77–81, 87–94, 105, 109–111, 119, 122; WITNESS Telegram p. 2; WITNESS immigration pp. 49–50. Syrian Archive May 2023 figures and the methods page (hashes, Enigio Time, near-duplicates, metadata fields). Dutch OSINT Guy 2022 and 2026. OSINTme 2026 browsers post. Bellingcat 2014, 2018, 2022 (two), 2023, 2025.

## Coverage

- Items in the slice: 79 (two chapter introductions not counted). Archives & the past: 20 techniques, 5 worked cases, 21 tool notes. Collecting & preserving: 21 techniques, no worked cases, 12 tool notes.
- Checked sentence by sentence against the opened source: all 41 techniques, all 5 cases (every step, plus the question fields against the challenge posts for three of them), and the 14 tool notes that carry a citation. For SearchReSearch-cited techniques I read the passages that hold each specific fact; for items with only general advice I searched each cited post for every named thing in the item. The 19 uncited tool notes were read for clarity and internal consistency only.
- Fixes: 20 blocks covering 13 items. CITATION 8 (claim or list item not in the cited sources; two of these add a supporting SearchReSearch post), ERROR 1, HEDGE 3, COPY 1, CLARITY 7. No DATED or CONFLICT fixes; no conflict with the Berkeley Protocol or with DECISIONS.md found.
- Same claim elsewhere in the guide: I searched the whole file for each corrected claim ("Etsy", "second person", "work is lost", "finding guides", "Log your request", "Courts have discounted", the document-type word list); none occurs outside this slice.
- Not verifiable: the Digital Witness parts of 11 techniques and 2 tool notes, and probably the 2017 YouTube sentence (NOTE 3a); the 2014 WITNESS chart beyond its quoted sentence; uncited tool-note statements and status chips that would need live testing.
