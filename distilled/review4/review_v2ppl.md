# Second-pass review: People, organizations & specialized collections (key `v2ppl`, lessons.md lines 1027–1303)

Reviewed 2026-12-06 against `distilled/review4/lessons.md`. Nothing was fetched: every source read was a local copy (`data/text/`, `distilled/newsources/raw/`, `distilled/rescreen2/raw/`, `distilled/review3/raw/ppl/`). The SearchReSearch-only techniques that the first pass checked by keyword were read in full this time.

=== FIX | lessons.md
OLD: such as [earthquake data] or [<state> oil gas well map].
NEW: such as [earthquake data] or [oil drilling in the Poconos].
WHY: [MINOR] The second bracketed query is in neither cited post; the 2022 post's query that led to the state well map was this one — evidence: data/text/3010805186479730718.txt line 25, "[ oil drilling in the Poconos ]".

=== FIX | lessons.md
OLD: skip articles that list only the "biggest" cases, because they leave out the rest.
NEW: skip articles that list only the most destructive or deadliest cases, because they leave out the rest.
WHY: [MINOR] "biggest" is in quotation marks but is not the post's word; the post names articles on the "Most Destructive" and "Deadliest" fires — evidence: data/text/5453532570432184882.txt, "California's Most Destructive Wildfires" or "The Deadliest Fires in California's History." We don't want those, we want ALL".

=== FIX | lessons.md
OLD: Formal records use full legal names. A biography may be filed under an alias. Patent and newspaper indexes misread initials, often because of OCR (software that turns scanned pages into text).
NEW: A person may have used an alias: Edgar Allan Poe enlisted in the army as Edgar A. Perry. A patent index can misread an initial because of OCR (software that turns scanned pages into text): Google's patent search listed Henry C. Finkler as "Henry G. Finkler". Old newspapers also spelled one person's name in different ways.
WHY: [ERROR] Three claims the cited posts do not make. (1) No cited post says formal records use full legal names. (2) The alias in the 2012 post is the name Poe enlisted under, not how a biography is filed. (3) Only a patent index misread an initial (one case); for newspapers the 2012 post says the opposite, that the variants are in the originals and are not OCR errors — evidence: data/text/7916741976590973808.txt, "Using the name Edgar A. Perry … Poe enlisted in the U.S. Army"; data/text/1439925836525823402.txt, "mistranscribed as "Henry G. Finkler." An obvious OCR error"; data/text/4229668747563590863.txt, "This isn't just OCR transcription errors, it's actually that way in the original texts".

=== FIX | lessons.md
OLD: Keep a dated notes file that records which source used which form.
NEW: Keep notes that record which source used which form, with a link to each source.
WHY: [MINOR] The cited 2011 post describes notes that keep each claim with the link to its source; it does not describe a dated notes file — evidence: data/text/7002343182491057287.txt, "I'd ALWAYS include the link to the source document".

=== FIX | lessons.md
OLD: Open the assessor's parcel viewer or the county's GIS (online mapping) parcel viewer.
NEW: Open the assessor's property lookup or the city's or county's online property map.
WHY: [MINOR] No cited post uses a county GIS viewer. The three posts use county assessors' sites (Alameda, San Francisco) and New York City's map application. "GIS" is jargon the sources here do not use — evidence: data/text/2396365311708862413.txt, "The underlying Master Map, which has all kind of options to search and view information about properties"; data/text/3206744020641017488.txt line 27, "SF county assessor's web site".

=== FIX | lessons.md
OLD: [Answer: What are those light patches on the ground?, 2017](https://searchresearch1.blogspot.com/2017/12/answer-what-are-those-light-patches-on.html); [Using Maps to See Beyond the Obvious
NEW: [Answer: What are those light patches on the ground?, 2017](https://searchresearch1.blogspot.com/2017/12/answer-what-are-those-light-patches-on.html); [Answer: Can you find the shellmounds?, 2024](https://searchresearch1.blogspot.com/2024/08/answer-can-you-find-shellmounds.html); [Using Maps to See Beyond the Obvious
WHY: [CITATION] "cultural-resource assessments" in this technique comes from a post that none of its four citations covers. The post is in data/posts.json and is already cited elsewhere in the chapter — evidence: data/text/1510865268583658422.txt, "The "Cooley Landing" report is an cultural resource assessment and inventory that's done before any major construction project" (no cited source of this item contains "cultural resource").

=== FIX | lessons.md
OLD: It does not tell you when the idea was adopted.
NEW: Russell notes that patents do not define a market, but that their dates are a fair guide to when a market began.
WHY: [ERROR] The sentence is not in either cited post, and it leans against what the 2022 post says about patents and markets — evidence: data/text/1713416427551279105.txt lines 5–7, "Patents don't define a market... ... but they're a decent proxy for when a market comes into being".

=== FIX | lessons.md
OLD: ask who wrote its content, why, and who hosts it.
NEW: ask who wrote its content, why, and what reputation the publishing site has.
WHY: [ERROR] Russell's third question is about the reputation of the site that published the piece, not about hosting, which means something different for a website — evidence: data/text/2410845368034287991.txt, "(a) WHO wrote it? (b) WHY did he write it? (c) WHAT is the reputation of the website where it was published?".

=== FIX | lessons.md
OLD: Each worked for some sites and not for others.
NEW: In Russell's test of two sites, SimilarSites worked for one and not the other. SimilarWeb returned sites for his own blog, but they were not quite on its topic.
WHY: [ERROR] Overgeneralised: only SimilarSites failed for a site; SimilarWeb was tried on one site and returned off-topic results — evidence: data/text/5350265172411310660.txt, "SimilarSites.com - doesn't work for our SearchResearch1.blogspot.com site (but … it DOES work for 3blue1brown" and "SimilarWeb.com - DOES work for SRS, but the similar sites are mostly math or education sites … not quite on topic".

=== FIX | lessons.md
OLD: Librarians can scan microfilm (old records stored on film) within a day.
NEW: University library staff can scan an old article from microfiche (pages stored on sheets of film). In one 2020 search, three university libraries each supplied a scan within 24 hours.
WHY: [HEDGE] One case stated as a general fact, and the source says microfiche, not microfilm — evidence: data/text/7098623101989300097.txt line 117, "all three of my friends were able to come up with the scan in 24 hours (often by having a library worker pull out the appropriate microfiche and then convert that image to PDF--that's a service many university libraries provide)".

=== FIX | lessons.md
OLD: Large libraries can also give you access to costly databases. The Kit says
NEW: The Kit says
WHY: [CLARITY] The sentence says the same thing as the one that follows it; nothing is lost by removing it.

=== FIX | lessons.md
OLD: It adds that in many countries such libraries might often let the public use these databases on site.
NEW: It adds that in many countries such libraries often have subscriptions and may let the public use these databases on site.
WHY: [CLARITY] "might often let" is hard to parse. The source has two separate statements, which the new wording keeps with their hedges — evidence: distilled/newsources/raw/eti/navigating-libraries.txt lines 562–564, "in many countries might often have subscriptions and can allow the public to access such information in their venue".

=== FIX | lessons.md
OLD: Librarians know about holdings that are not in the catalog.
NEW: Archivists know about holdings that are not yet in the catalog.
WHY: [MINOR] The cited 2024 post says this of archivists and of material not yet catalogued — evidence: data/text/4128053955815636396.txt line 102, "The number of times an archivist has said to me "this isn't cataloged yet, but I think you'll find it interesting"".

=== FIX | lessons.md
OLD: One result was a forum page where someone asked about the cameras.
NEW: One result was an article that asked what the cameras on the streetlights were.
WHY: [MINOR] The post calls the result an article, and says the useful part was its reader comments; it does not call it a forum page — evidence: data/text/103060820435464921.txt, "Found this article which asks "So what are those camera atop the streetlights on Arastradero?" … The article actually doesn't say much. BUT the online reader comments DO!".

=== FIX | lessons.md
OLD: Before reading the article, he looked at the site around it.
NEW: He looked at the site around the article.
WHY: [MINOR] The post does not say he had not yet read the article; it says what he noticed when he first opened it — evidence: data/text/2410845368034287991.txt, "This article caught my eye with extraordinary fishiness when I first opened it up … the first thing I noticed was how nice the site looked".

=== FIX | lessons.md
OLD: It led to ESA's press release page on the lander, and from there
NEW: It led to ESA's Rosetta press release page, and from there
WHY: [MINOR] The post says the page was the Rosetta press release page; it does not say the page was about the lander — evidence: data/text/7750700777639172013.txt, "which took me to the Rosetta press release page at ESA.in t which in turn took me to the MUPUS web page".

=== FIX | lessons.md
OLD: The Kit's author tried this. The New York State company register returned nothing for NYCP LLC.
NEW: The Kit's author tried this, though only after reading the deed. The New York State company register returned nothing for NYCP LLC.
WHY: [ERROR] Sequence. In the Kit the property-records search and the deed come first, and the state register and OpenCorporates searches come after them; the case reads as if the register searches came first — evidence: distilled/newsources/raw/eti/osint-ocean.txt lines 202–232: property records (203), deed page five (221), then "A search of the New York State Division of Corporations has no results for NYCP LLC or KP Holdings L.L.C." (228).

=== FIX | lessons.md
OLD: Footage that shows no crime can help prove it.
NEW: Footage that shows no crime can help prove these three things.
WHY: [CLARITY] "it" has no clear referent: the sentence before is about effective command, and the one before that lists three things a prosecutor must show.

=== FIX | lessons.md
OLD: One was a tweet by the editor-in-chief of the Global Times
NEW: One of the tweets the team examined was by the editor-in-chief of the Global Times
WHY: [CLARITY] "One" refers to the tweets two sentences back; the sentence about the search operators in between breaks the link — evidence for the fact itself: vh3 3a-case-study (Hong Kong) body line 15, "there was this tweet from verified user Hu Xijin, editor-in-chief of the Chinese and English editions of the Global Times".

=== FIX | lessons.md
OLD: In 2023 the handbook described Icarus Flights
NEW: In 2023 Al Jazeera's Open Source Investigation Handbook described Icarus Flights
WHY: [CLARITY] "the handbook" is not named anywhere earlier in this item, so a reader who lands on this technique cannot tell which handbook is meant. The next sentence's "The handbook" then has a referent.

=== FIX | lessons.md
OLD: It was a single copy of the ROS login page, hosted on
NEW: The whole site was one fake login page that imitated the ROS login page, hosted on
WHY: [CLARITY] "a single copy" reads oddly next to the later steps about several copies of the site; the source's point is that the site consisted of one page — evidence: distilled/rescreen2/raw/osint/osintme/text/2020_05_10_a-guide-to-investigating-scam-text-messages-and-websites-fake-revenue-online-page.txt, "The whole website is just one single fake login page, designed to impersonate the real Revenue Online Services website".

=== FIX | lessons.md
OLD: The guide does not recommend entering data into such pages.
NEW: Do not enter any data into a page like this.
WHY: [CLARITY] "The guide" is ambiguous: Makowski's post is itself titled "A guide to…", and it gives no such advice. The sentence is this guide's own caution (compare "Trace suspicious infrastructure, and never use the lure"), so say it directly.

=== NOTE
"Before searching a name, list all its variants." — the fix above removes "Formal records use full legal names", which no cited post supports. If the coordinator would rather keep the idea, the 2010 post "Answer: Larry's first patent" (already cited in this chapter by "Read patents for assignees and players, not just inventors") supports a narrower version: search a patent by the inventor's full name, because "people typically use the full form of their name, rather than the diminutive" (data/text/4873594110257864384.txt). That would mean adding the sentence "Patents usually give the full form of a name, so search for Lawrence, not Larry." and the citation `[Answer: Larry's first patent, 2010](https://searchresearch1.blogspot.com/2010/05/answer-larrys-first-patent.html)` to this technique.

=== NOTE
Read in full and left unchanged, but loosely supported (guide's own synthesis or caution; coordinator may want to know):
- "Find people through their groups and companions." — "If the person left little trace, follow a companion who is better documented." The 2014 post finds Ghirardelli by following the search on his friend James Lick, but states no such rule. "A person's CV lists the societies, lodges and conferences…": the 2015 post's CV lists groups and projects; the lodges come from the 2014 post's Google Books search, not from a CV.
- "Trace property through the assessor, then the owner's owner." — "Then look up the company that owns the LLC, then that company's owner, and so on." The LLC example (Corner Piece Astoria, 2014) stops at press releases; the owner-of-the-owner chain is the 2011 Morton Salt example (Morton is owned by K+S, which nobody owns), which is not an LLC. The two examples are merged into one instruction.
- "Find sites similar to a known one." and "Find a community that knows the topic; read before posting." — the closing cautions (pasting a target site's content into an AI tool sends it to a third party; a public question can alert the subject) are the guide's own and are not in the cited posts. They agree with the Working safely chapter. Russell did paste eight posts into Gemini to get his description.
- "Separate a person from other people with the same name." — in the 2012 hotel example the post's "Final analysis" sentence says Ducasse "is guy doing the work at Athénée", which sits oddly with its own preceding sentences (Ducasse covers about a dozen places; Marc is listed as the hotel's executive chef). The guide follows the preceding sentences, which is the reasonable reading.
- "The antenna on the approach path", step 2 — the post gives the 7.9-mile figure in one sentence and says in the next that the "Measure distance" feature showed the antenna is on the flight path. The guide attributes the distance to the tool; probable but not explicit.
- "Test footage of force against the rules that applied." — the CBP policy as Bellingcat quotes it in a second place lists "head, neck, groin, spine, or female breast"; the guide's four-item list follows the other quotation (less-lethal-weapons-guide.txt lines 57 and 70). Not an error.

=== NOTE
Titles not changed (other text links to them), for information only: "Search ad libraries for who pays and whom ads target." — the body covers who pays and when ads ran, but nothing in it is about whom ads target. A closer title would be "Search ad libraries for who pays and when ads ran". Coordinator's call; every `[[...]]` naming it would need updating.

=== NOTE
Not verifiable here, unchanged from the first pass: all Digital Witness claims (same seven items as listed in distilled/review3/review_ppl.md, first NOTE). I found no internal contradictions in them.

## Coverage

- Items in slice: 99 (chapter intro; 66 techniques; 7 worked cases; 25 dated tool notes).
- Read sentence by sentence against the full text of the cited source: 46. These are all 10 SearchReSearch-only techniques (the first pass's keyword-only items: portal, office of record, term of art, structured database vs text search, review writer, property/assessor, component maker, patents, similar sites, community); the SearchReSearch parts of the 10 mixed techniques (printed identifiers, name variants, same-name people, groups and companions, actor mapping, required paperwork, lawsuit, who backs a site, library cards, person who knows); all 7 worked cases; and 19 techniques resting on the Verification Handbooks, the Kit, Mnemonic/Syrian Archive, the Protocol, Eurojust/ICC or Bellingcat whose sources I read through (registry script, election regulator, numeric ID, obscure follows, commander's career, ad libraries, bots, batches, boosts, first follows, attribution, cadastre, filings addresses, hidden owner, declarations, trade statistics/isopropanol, site stock text, site address on platforms, page source, shared server, witness contact, never pay, public verification).
- Checked by targeted reading of the passages behind each name, number and date (not every sentence): 28 techniques and the tool notes that cite OSINTme, the Al Jazeera handbook or Bellingcat (among them less-lethal weapons, hashtags, signature, records, China, company filings, visible wealth, company reports, supply chain ×3, crypto, tracking IDs, reverse WHOIS, document metadata, favicons, payments, BGP, aircraft, ships, port).
- Not re-read this pass (first-pass verdict relied on): "Trace suspicious infrastructure, and never use the lure" (Dutch OSINT Guy), and tool-note status chips, which rest on COORD.md decisions.
- Fixes: 22. By tag: ERROR 5, HEDGE 1, CITATION 1, MINOR 9, CLARITY 6. No COPY, DATED or CONFLICT findings. No error found was repeated in another chapter (grepped for microfilm, SimilarSites, "who hosts", "cultural-resource", "full legal names").
- Not verifiable: Digital Witness (book not in this container). No pages were fetched and no tool was tested on the live web.
