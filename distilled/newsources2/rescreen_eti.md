# Re-screen: Tactical Tech, *Exposing the Invisible: The Kit* (key `eti`), 2026-12-06

Method: every inventory item not accepted in the first pass was checked against the full text of the nearest technique in `lessons.md`, then against the Kit's own text in `distilled/newsources/raw/eti/*.txt`. Result in `techniques_eti.txt`: 14 new techniques, 10 extensions, 2 tool notes. Dry run and `check_citations.py` pass (0 not in allowlist); every `[[...]]` resolves; `lessons.preview.md` deleted.

## ADD

- A1 + A4 (addresses, phone and fax numbers, relatives): ADD, new technique **Search every address and phone number in a company's filings.** First pass said overlap with "Read company filings, not just the summary", which says nothing about addresses, registered agents or phone numbers.
- A2 (aggregator lag, co-officers, gazettes): ADD as EXTENSION of **Read company filings, not just the summary.** The existing line has the officer search but not the lag, the official-registry re-check or gazettes.
- A5 (wealth declarations): ADD, new technique **Read officials' declarations of assets and interests.** First pass called it out of scope; it is a record type, and nothing in the guide covers it.
- A7 (regulators that force owner disclosure) and A9 (a shell company is not proof): ADD as EXTENSION of **Find the hidden owner in papers a person had to sign.** (same Kit page already cited there; no new citation). The UK PSC register part of A7 is left out: Companies House is already in "Read company filings".
- A8 (Decagon Holdings): ADD as EXTENSION of **Look for the lawsuit.** The existing line does not say that court papers can name a company's owner.
- A10 (analyst reports, staff forums, archived job adverts, report photos): ADD, new technique **Learn what a company does from its reports, its investors and its staff.** The PODER/Almaden example is left out (the Kit's wording, "lying to their investors", is an accusation we cannot check).
- B2 (industry structure, UN Comtrade, transport maps): ADD, new technique **Use the industry's structure and trade statistics to narrow down the buyer.** The text says the Kit's example uses invented company names and dates it 2019. Comtrade's current address was not re-checked.
- B5 (mixing and traceability): ADD, new technique **Find where the material is mixed before you link a brand to it.** First pass said overlap with "Trace a component down to the firm that made it", which is about engineering parts.
- B6 (legal risk, SLAPPs): ADD, new technique **Get legal advice before you publish findings about a company.** First pass called it too weak; the guide has nothing on libel risk, and the Kit's advice is concrete. The Protocol has no conflicting passage.
- C2 (reverse and historical WHOIS, Carbanak): ADD, new technique **Search for other domains registered with the same email or phone.** "Check a domain's ownership history" covers registrar, name-server and IP history, not a reverse lookup by registrant contact details.
- C3 (ICANN RDRS): ADD as TOOL NOTE, `[still works]`. I fetched icann.org/rdrs-en on 2026-12-06: the page is live and says the service continued after the pilot ended in November 2025. Whether research requests succeed is untested, and the note says so.
- C4 (author field in a site's documents): ADD, new technique **Read the author field of the documents a site hosts.** Only the offline route is given; the Kit's Google Drive suggestion (conflict G13) is not repeated. The Kit calls the writer a "Slate writer" but links to Salon, so our text names neither outlet.
- D1 (archive copies can be removed; archiving can alert the site): ADD as EXTENSION of **Archive a post when you first see it.** Dated 2019 in the text. The journalist is not named.
- D2 (capture time in the Wayback address): ADD as EXTENSION of **Check a page's date against its archived copies.** The `*` address shortcuts and calendar dot colours: ADD as TOOL NOTE in Archives & the past, `[unverified]` (web.archive.org could not be reached from this session).
- E1 (building permit applications): ADD as EXTENSION of **Read the paperwork that projects are required to file.**
- E2 (cadastre, mining cadastre, zoning maps): ADD, new technique **Look up land ownership in the cadastre.** The guide's only property technique is the US county assessor.
- F1 (statement against interest; direct versus indirect evidence): ADD, new technique **Give more weight to a statement that goes against the speaker's interest.** "Rate the source and the information separately" does not tie strength to the direction of the statement. One sentence ("In both cases the statement that does not suit the company gets the higher rating") is our reading of the Kit's two tables.
- F4 (do not republish bought data): ADD as EXTENSION of **Find who shipped to whom in customs records.** (two sentences plus the usual check-the-law hedge).
- F5 (crowdsourcing verification protocol): ADD, new technique **Set the checks for crowdsourced reports before you ask for them.**
- G1 (risk is inherited, both ways; low-risk steps first): ADD as EXTENSION of **List everyone your work could put at risk.**
- G3 (rarely visited page): ADD as EXTENSION of **Vary your sources and your search patterns.**
- G5 (WebRTC and DNS leaks behind a VPN; leak-test sites): ADD as EXTENSION of **Hide your connection, and know what that does not hide.** Cites web.html only for the leak facts, not for the Kit's VPN overclaim (G4).
- G7 (PGP leaves metadata visible): ADD, new technique **Remember that encrypted email still shows who wrote to whom.** It keeps the Kit's point that encryption must be legal where you use it.
- G8 (defensive dorking; handling exposed passwords): ADD, new technique **Search for what the web exposes about you and your organisation.** Cross-linked to "Stay passive".
- H1 (election regulator spending data): ADD, new technique **Read what campaigns must report to the election regulator.** Dated 2019; the UK portal was not re-checked.

## Still not added

- A6 (US post office box agent): STILL REJECT: one jurisdiction, as of 2020/2021, unverified now.
- A11 / Case 2 (Manhattan deed): accepted in the first pass as a case.
- B1 (pick one link, follow downstream): STILL REJECT: too general to act on; its definition of a supply chain is used in the B2 technique.
- B3, B4, C5, F2, G9, A3: accepted in the first pass.
- C1 (robots.txt and sitemap.xml): STILL REJECT: SYNTH_REPORT question 9 put this to the user and DECISIONS.md records no answer; opening "Disallow" paths sits close to **Stay passive: probing a system is not open-source research.**
- C6 (reverse IP, shared hosting): STILL OVERLAP: **Find copies of a fake site by shared technical fingerprints.** (its fifth check, with the same caveat).
- C7 (HTML comments in page source): STILL REJECT: too weak; one sentence in the Kit, no example.
- C8 (start from fact-check databases on a "data void"): STILL REJECT: too weak; the tool note "Searching fact-checkers directly" covers the search, and the rest is a list of databases as of 2024.
- D3 (Google Cache, WebCite, Visualping): STILL REJECT: dated tools.
- F3 (private, fully footnoted draft): STILL OVERLAP: **Write a short summary before you conclude.** (draft with dates and sources; unsupported steps show up).
- G2 (likelihood and impact matrix): STILL OVERLAP: **Plan opsec from a threat model; keep identities apart.** (who is watching, what they can do, what it would cost).
- G4, G12, G13, G14: not re-proposed (conflict with the Protocol).
- G6 (phones can always be located; which devices to carry): STILL REJECT: out of scope, field travel and meetings rather than online research.
- G10 (removing a name may not anonymise): STILL OVERLAP: **Treat public data as private when it can be combined.** and **Cover a face completely, and hide every other route to the person.**
- G11 (a trusted source can change): STILL REJECT: out of scope, managing human sources.
- G15 (separate accounts and identities): STILL OVERLAP: **Plan opsec from a threat model; keep identities apart.** and **Keep your own phone and accounts out of the research.**
- H2 (CVs reveal code names; ICWATCH): STILL REJECT: bulk profiling of individuals conflicts with **Collect only what the question needs.**
- H3 (fixed versus movable clues): STILL OVERLAP: **Before geolocating an image, check it has hard anchors.**
- Case 1 (Tobruk geolocation): STILL REJECT: the page prints no date, the Kit's steps are brief, and this pass writes no case files.
- Megaproject power-mapping, corporate-profile checklist: STILL OVERLAP: **Map the actors before you draw conclusions.**
- Chapters the inventory skimmed and rejected (fact-checking, libraries and archives, data acquisition, visual evidence, sensitive stories, ocean datasets and others): not re-screened in depth. Their URLs are not in `data/tacticaltech_sources.json`, so nothing from them can be cited without a new allowlist entry.

## Notes for the coordinator

- Citation years follow the first pass (year of last update): companies 2021, supply-chain 2019, web 2023, evaluate-evidence 2020, safety 2021, web-archive 2019, maps 2023, disinformation 2024, crowdsourcing 2024, google-dorking 2023, elections 2019.
- "Companies, property and money" grows from 9 to 15 techniques and "People, organizations & specialized collections" gains 9 in all; a `#### Supply chains and trade` group may be worth splitting out by hand.
- Two extensions (hidden owner; customs records) add sentences to lines the first pass created from the same Kit pages.
- Named people: the Aramark, Decagon and Campbell Brown examples name only those the Kit names as public figures or firms; the journalist in the 2018 Wayback example and the metadata author are not named.
