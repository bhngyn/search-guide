# Review: People, organizations & specialized collections (key `ppl`, lessons.md lines 1027–1303)

Reviewed 2026-12-06 against `distilled/review3/lessons.md`. Seventeen Bellingcat articles cited in this slice had no local copy; they were fetched once each from bellingcat.com (the citation URLs) into `distilled/review3/raw/ppl/` and read there.

=== FIX | lessons.md
OLD: says not to aim these weapons at the head, neck, spine or groin.
NEW: says not to aim these weapons at the head, neck, spine or groin unless deadly force is reasonable.
WHY: [HEDGE] The policy as Bellingcat quotes it carries an exception that the guide dropped — evidence: distilled/review3/raw/ppl/less-lethal-weapons-guide.txt line 57, "unless the use of deadly force is reasonable".

=== FIX | lessons.md
OLD: For pepper-ball guns it sets a minimum distance of 3 feet and bars use on small children and people driving.
NEW: It bars the use of compressed-air launchers, which include pepper-ball guns, on small children and people driving. For pepper-ball guns it sets a minimum distance of 3 feet, unless deadly force is reasonable and necessary.
WHY: [HEDGE] The 3-foot rule has a deadly-force exception, and the ban on use against children and drivers covers all compressed-air launchers, not only pepper-ball guns — evidence: distilled/review3/raw/ppl/less-lethal-weapons-guide.txt line 56, "should not be used within 3 feet “unless the use of deadly force is reasonable and necessary”".

=== FIX | lessons.md
OLD: in French, Spanish and Italian
NEW: in French and Spanish
WHY: [ERROR] The post reports extra hits in the French and Spanish Wikipedias only; Italian is not mentioned — evidence: data/text/746191926951628473.txt line 33, "both the French and Spanish Wikipedias (es.wikipedia.org)".

=== FIX | lessons.md
OLD: [Who was Major Truman?, 2013](https://searchresearch1.blogspot.com/2013/10/answer-who-was-major-truman.html); [Most beautiful woman in California shot dead, 2012]
NEW: [Who was Major Truman?, 2013](https://searchresearch1.blogspot.com/2013/10/answer-who-was-major-truman.html); [Making sense of the first oil well problem, 2011](https://searchresearch1.blogspot.com/2011/01/making-sense-of-first-oil-well-problem.html); [Most beautiful woman in California shot dead, 2012]
WHY: [CITATION] The Mattole/Mattolle example in this technique comes from a post that none of the seven citations covers; the post is in data/posts.json — evidence: data/text/7002343182491057287.txt line 19, "my first reference had the name of the company misspelled as "Union Mattolle"" (no cited post contains "Mattol").

=== FIX | lessons.md
OLD: who says he is not associated with any political party
NEW: who says he has no ties to any political party
WHY: [COPY] Nine-word run taken almost verbatim from a paraphrase-only source — evidence: vh3 ...9-investigating-ads-on-social-networks.txt line 257, "who says he’s not associated with any political party".

=== FIX | lessons.md
OLD: OpenCorporates gathers registries from about 145 jurisdictions and searches them at once.
NEW: OpenCorporates gathers registries from many jurisdictions (145 in June 2023) and searches them at once.
WHY: [DATED] The source dates the figure, and the toolkit snapshot now gives a different one — evidence: distilled/review3/raw/ppl/following-the-money-a-beginners-guide-to-using-the-opencorporates-api.txt line 26, "145 as at 16 June 2023"; distilled/newsources/toolnotes_status.md note 100, "170+ jurisdictions".

=== FIX | lessons.md
OLD: In one case, this list found four more copies of a fake tax login page
NEW: In one case, this list showed that a fake tax login page had been copied at least four more times
WHY: [HEDGE] The source says "at least", and urlscan listed 5 similar pages; the worked case in the same chapter already says "at least 4" — evidence: distilled/rescreen2/raw/osint/osintme/text/2020_05_10_a-guide-to-investigating-scam-text-messages-and-websites-fake-revenue-online-page.txt lines 94–95, "cloned the malicious website at least 4 more times".

=== FIX | lessons.md
OLD: In June 2020 the page deleted most of its lists.
NEW: After June 2020 the page stopped publishing new lists, and it deleted most of its recent ones.
WHY: [ERROR] The handbook does not date the deletion to June 2020 or say most of all lists went; it says recent lists were deleted and none were published after June 2020 — evidence: handbook.pdf PDF p. 38, "the page deleted most of their recent lists and stopped publishing new ones after June 2020".

=== NOTE
Digital Witness items, unverifiable here (book not in this container). Checked for internal consistency only; no contradictions found. Items and the claims that rest on the book: (1) "Separate a person from other people with the same name." — the closing sentences on collecting details that fit only one person (ch. 6, PDF pp. 230, 232, 235); (2) "Record an account's numeric ID, not only its username." — numeric IDs on Facebook and X surviving a rename (ch. 6, PDF pp. 239–240); (3) "Find people through their groups and companions." — the sentences on people with no social media appearing in relatives' posts (ch. 6, PDF p. 235); (4) "Look for what links leaders to the events." — everything before the WITNESS field-guide part, including the Al-Werfalli warrant sentence (ch. 2 p. 78; ch. 3 pp. 113–114, 121–122); (5) "Look for the lawsuit." — the last two sentences on FOI litigation and the ICC Afghanistan request (ch. 3, PDF p. 117); (6) "Call or write to the person who knows." — the specialist sentence (pathologist, ballistics expert, metallurgist; ch. 5, PDF p. 193); (7) tool note "email-format.com and hunter.io for work email patterns" (ch. 6, PDF p. 239), whole note.

=== NOTE
"Test footage of force against the rules that applied." — the last sentence ("leave legal conclusions to lawyers") is not in the cited Bellingcat guide, which only models the wording "appeared to violate". The advice matches the Eurojust/ICC guidelines, p. 7 (PDF p. 9: do not apply legal assessments when gathering factual information). Suggest adding that citation, in the form `[Eurojust and ICC, Guidelines for civil society organisations, 2022, p. 7](https://www.eurojust.europa.eu/sites/default/files/assets/files/eurojust-icc-csos-guidelines.pdf#page=9)`, or dropping the clause. Coordinator's call. Also: "Shape, colour and printed model numbers identify most of them" — "most" is the guide's word; the source gives no proportion.

=== NOTE
"Trace suspicious infrastructure, and never use the lure." — the source (Dekens, line 98) says to save the material "as PDFs or WARC captures where possible, not only screenshots". The guide says WARC, with PDFs for working notes only. That follows the Berkeley Protocol rule in CLAUDE.md and is not attributed to Dekens in the sentence, so no fix; flagged so the difference from the source is a known decision. The item's facts check out (domain registered 16 September 2026, post dated 5 October 2026, wildcard certificate, no vendor detections).

=== NOTE
Tool notes whose text or chip rests on no cited source or toolkit page (no live testing done, per the brief; coordinator to decide whether to hedge or re-check):
- "**Patent search by inventor** (2010): [still works]" — the cited 2010 post supports inventor search in Google Patents and the USPTO advanced search. "The old USPTO full-text search is gone. Use USPTO Patent Public Search…" is not in any cited source; the toolkit snapshot does not cover it.
- "**Finding public LinkedIn profiles** (2014): [unverified]" — the 2014 post shows the `linkedin.com/pub/dir/` pattern; "Profiles now sit under `linkedin.com/in/`" has no cited source. (The Kit's osint-ocean chapter, 2021, does show a `linkedin.com/in/` profile URL, which is partial support.)
- "**Ship and flight trackers named in the handbook** (2023)" — the list matches handbook PDF pp. 24 and 26–29. "Several have since changed hands or may be closed" has no source; the toolkit snapshot confirms six as working and is silent on the other ten.
- "[still works]" chips on FCC Antenna Structure Registration (2017), Wikipedia Authority Control (2022), Wikidata sitelinks and SPARQL (2022), and ICANN RDRS (2024): toolnotes_status.md records all but RDRS as "not in toolkit" and RDRS is not in the per-note record at all. The chips rest on earlier checks I cannot see. The RDRS note's own text ("page … was live on 6 December 2026. Whether research requests succeed was not tested") reads more like [unverified] than [still works].
- The chips for Companies House/OpenCorporates, EDGAR, ADS-B Exchange and urlscan.io match toolnotes_status.md (notes 100, 101, 103, 106).

=== NOTE
Minor points left unchanged, for information:
- "Use web search to find the portal, then search inside it." — the example query [<state> oil gas well map] is illustrative; the post's actual query was [oil drilling in the Poconos] (data/text/3010805186479730718.txt line 25).
- "Map the actors before you draw conclusions." — "county court archives can show how it ended": the 2011 post found the outcome in a filing in the Superior Court of Cook County but reached the story through newspaper archives; loosely supported.
- "Before searching a name, list all its variants." — "Keep a dated notes file that records which source used which form" and "Formal records use full legal names" were not found in the cited posts by keyword search; they read as the guide's synthesis.
- "Read patents for assignees and players, not just inventors." — "It does not tell you when the idea was adopted" is the guide's inference; the 2022 post supports the inventor/assignee distinction (line 51).
- Citation title check: the Bellingcat page for `less-lethal-weapons-guide` has the browser title "Guide: The ‘Less-Lethal’ Weapons Used by the DHS" but its on-page headline is "Identifying ‘Less-Lethal’ Weapons Used By DHS Agents in US Immigration Raids and Protests", which is what the guide uses. No change.
- All Berkeley Protocol, Eurojust/ICC, Al Jazeera handbook and WITNESS field-guide page numbers in the slice were opened with pdftotext and hold the cited claims (Protocol pp. 64, 66, 67; Eurojust pp. 5, 7, 14–15; handbook PDF pp. 24–29, 36–39; field guide pp. 36–37, 119–121).

## Coverage

- Items in slice: 99 (chapter intro; 66 techniques; 7 worked cases; 25 dated tool notes).
- Checked against the cited source text: 98 in whole or in part. One tool note (email-format.com / hunter.io) rests only on Digital Witness and could not be checked. Six techniques rest partly on Digital Witness; their other citations were checked and the book-only claims are listed in the first NOTE.
- Fully supported as written: 80. Fixed: 7 techniques (8 fixes). Noted without a fix: 11 (4 techniques and 7 tool notes with a clause, sentence or chip that no cited source supports; see the NOTE blocks). All 7 worked cases are fully supported.
- Fixes by tag: ERROR 2, HEDGE 3, CITATION 1, DATED 1, COPY 1.
- Depth: the 7 cases and every item citing Bellingcat, the Verification Handbooks, Exposing the Invisible, OSINTme, Dutch OSINT Guy, Mnemonic, Eurojust/ICC, the Protocol, the Al Jazeera handbook or WITNESS were checked for names, dates, numbers and sequence by reading the cited passages. SearchReSearch-only techniques were checked by reading the passage behind each named example and figure; their general advice sentences were checked by keyword search only, and are noted above where no match was found.
- Could not verify: all Digital Witness citations (book not available in this container). Tool-note chips were compared with `distilled/newsources/toolnotes_status.md` only; no tool was tested on the live web.
