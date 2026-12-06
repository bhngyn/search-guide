# Re-screen: OSINTme and Dutch OSINT Guy (key `osint`, 2026-12-06)

Corpus: all 134 OSINTme posts (2019-10-01 to 2026-11-04) and all 39 Dutch OSINT Guy (DOG) posts (2022-02-07 to 2026-11-25), listed from each site's sitemap and saved in `raw/osint/` (`osintme/`, `dog/`: `urls.txt`, `pages/` HTML, `text/`). Fetched one page at a time, about 3 s apart. OSINTme's WordPress JSON feed answered 401 and was not used. The 20 URLs already in the two allowlists were not re-screened.

Drafts are in `techniques_osint.txt` (3 new techniques, 9 extensions, 9 tool notes); the 19 new URLs are in `allowlist_osint.json`. No cases proposed.

## ADD

- OSINTme 2020-04-05, fake Polish ID cards: identity number encodes birth date, sex and check digit; postcode vs town; flat number vs building — ADD: NEW TECHNIQUE "Check an identity document against its own details." (Verification). Left out: its advice to search breach databases for the number.
- OSINTme 2021-09-30, Tricky Thursday #8: change the size in an image address to get a larger copy — ADD: NEW TECHNIQUE "Edit the image address to get a larger copy." (Images & video). 2021 method, written as "sometimes works". Left out: parameter tampering, ID enumeration, connecting by IP and port, subdomain enumeration.
- DOG 2023-02-27, emoji: emoji used in place of words; type emoji into platform search; Emojipedia — ADD: NEW TECHNIQUE "Search for the emoji a group uses in place of words." (Query craft). Most of the post's examples are hypothetical, and the draft says so. Left out: finding a named person's contact details by emoji.
- DOG 2026-01-02, cities with hundreds of names: slang, area code, airport code, other scripts, community languages — ADD: EXTENSION of "Search every name a place, person or thing has had". The guide named "colloquial" names but gave none of these kinds. The post's own 136-term list is not reproduced (several terms look invented), and its ShadowDragon mentions are left out.
- DOG 2025-11-17, report writing: state scope and limits; say what each tool did; say what could not be answered — ADD: EXTENSION of "Write the report for its readers". Its "three independent sources" rule is not adopted.
- DOG 2026-03-13, AI may break analysts: what a summary strips out; five questions before trusting one — ADD: EXTENSION of "Treat AI output as leads, never as findings" (three sentences; the rest overlaps).
- OSINTme 2021-11-30, search engines and browsers: private mode still shows IP address, fingerprint, user agent — ADD: EXTENSION of "Hide your connection, and know what that does not hide". The guide recommended a private window only for unpersonalised results and nowhere said what it does not hide.
- OSINTme 2021-06-30, Chrome extensions: sites can detect installed extensions; use a clean browser for sensitive work — ADD: EXTENSION of "Plan opsec from a threat model; keep identities apart". The 30-tool list itself is not used.
- OSINTme 2020-07-18, Bank of Ireland phishing: a faked sender number puts the text in the genuine thread — ADD: EXTENSION of "Check a suspicious pop-up or message before acting on it".
- OSINTme 2020-09-13, Europol Trace an Object: one synonym changes the ranking; follow related images from a near match — ADD: EXTENSION of "When image matching fails, describe the image in words". Left out: AI sharpening (the guide already warns about invented detail).
- OSINTme 2020-10-05, Charles White interview: start with the chain that has the fewest branches — ADD: EXTENSION of "Collect all readable text, then search the rarest in quotes"; and NEW TOOL NOTE Overpass Turbo (2020). His call for psychological support as a prerequisite: COVERED BY: If you manage a team, make asking for help normal.
- OSINTme 2022-03-22, Rae Baker interview: baseline an area; look for uneconomical behaviour; search IMO number with ship name; use and credit others' published tracks — ADD: EXTENSION of "Identify a ship by its IMO number, then follow its track".
- DOG 2026-09-10, wardriving: WiGLE as support for a location already found, with its limits — ADD: NEW TOOL NOTE (Geolocation). Desk lookup only. Left out: field collection with hardware, Bluetooth collection, following a hotspot between cities.
- DOG 2024-11-15, crowd-sourced mapping tools: Mapillary and KartaView — ADD: NEW TOOL NOTE (Geolocation). The post gives no tested example; the note says so. Wikimapia: COVERED BY: Identify unlabelled sites with crowd-sourced maps and signs. WiGLE device tracking: REJECT: tracking a person's device.
- OSINTme 2020-12-10, hidden content on YouTube: thumbnail addresses; Wayback copy of a removed video's page — ADD: NEW TOOL NOTE (Images & video, 2020). Left out: finding unlisted videos (not meant to be found). Search-filter URL codes: REJECT: stale tool detail.
- OSINTme 2025-07-18, Reddit: Google searches without an account; Reveddit and account-summary tools — ADD: NEW TOOL NOTE (People, 2025). Left out: searches for leaked data, emails, phone numbers and "my ex".
- OSINTme 2022-10-18, Telegram guide: Lyzem, TGStat, Telegago — ADD: NEW TOOL NOTE (People, 2022). Desktop export: COVERED BY: Save Telegram media as files, and export whole channels. Privacy settings and "People Nearby": REJECT: stale app settings. GitHub scraper list: REJECT: untested list.
- OSINTme 2021-03-10, OCCRP Aleph — ADD: NEW TOOL NOTE (People, 2021). Coordinator: the 2026-12-04 screen thought access may have been restricted since 2025; the note tells readers to check.
- OSINTme 2026-09-30, browsers: Hunchly, Forensic OSINT, Paliscope, OSIRT — ADD: NEW TOOL NOTE (Collecting & preserving). Isolation and managed-attribution products, and the warning that on-premises isolation does not hide your network — ADD: NEW TOOL NOTE (Working safely). Commercial products; no vendor is linked.

## Covered

- OSINTme 2019-11-27, nixintel interview: plan first, list what the image holds, eliminate by rule; flight data as a location clue — COVERED BY: Define the question before you search; Rule a place out with a clue that cannot exist there; Work out a moving observer's position from track data.
- OSINTme 2021-09-30 and 2022-04-07, unshortening links ("+", wheregoes) — COVERED BY: case "The fake Revenue text message" (step 3).
- OSINTme 2022-04-07, SANS talk resources: IP reputation, DNS history, reverse IP, look-alike domains — COVERED BY: Find copies of a fake site by shared technical fingerprints; Check a domain's ownership history, not just its old pages. Open-directory searches: REJECT: leads into unsecured file stores.
- OSINTme 2020-07-18, 2021-07-25, 2023-01-24, bank and HSE phishing sites: shared IP address, certificates, similar source code — COVERED BY: Find copies of a fake site by shared technical fingerprints. The 2023 post's use of generated card numbers on a live phishing page: REJECT: enters data into the lure.
- OSINTme 2023-04-30, malware resources: do not upload sensitive files to sandboxes — COVERED BY: Know what your tools reveal, and use material lawfully. The list: REJECT: untested list, off scope.
- OSINTme 2020-04-26, LinkedIn: your view can alert the subject; use `site:linkedin.com/in` — COVERED BY: Don't let your research alert the subject; tool note "Finding public LinkedIn profiles". Custom profile URL surviving a name change, URL search parameters, `/detail/photo/`: REJECT: unverified 2020 platform details.
- OSINTme 2020-01-05, verifying conflict news: keywords, geolocate the footage, non-official sources — COVERED BY: Test claims against physical context; A correct location does not prove the event. Its operators (`cache:`, `inposttitle:`): REJECT: retired or wrong.
- OSINTme 2022-01-31, OSINT Dojo puzzles: local Google version, readable sign fragment — COVERED BY: Search in the place's language and on its country domain; Collect all readable text, then search the rarest in quotes. Webcam IP puzzle: REJECT: identifies a private camera's address (also excluded on 2026-12-04).
- OSINTme 2019-10-17, what a website collects; 2020-06-21, why a VPN; 2019-10-06, Tor myths — COVERED BY: Plan opsec from a threat model; keep identities apart; Hide your connection, and know what that does not hide.
- OSINTme 2022-02-24, Ukraine sources: old footage reposted; do not share troop positions — COVERED BY: Trace a reused image, map or film to its original version; List everyone your work could put at risk. Account list: REJECT: dated list.
- OSINTme 2021-11-21, Sector035 interview: breach dumps are unverifiable and often wrong — COVERED BY: Handle leaked and breached data with extra care.
- OSINTme 2019-11-04, Cat@Net: company register, archived site, shareholders — COVERED BY: Read company filings, not just the summary; Save a copy before the page disappears. Not a case: names private shareholders (as on 2026-12-04).
- OSINTme 2020-01-23, Bitcoin tips: block explorers, wallet grouping — COVERED BY: Follow crypto donations to the exchange that handled them; tool note WalletExplorer.
- DOG 2026-02-11, Critical Thinking Collapse 2.0: trace to the underlying document, never cite the model, expect synthetic content — COVERED BY: Treat AI output as leads, never as findings; Open every citation and check it supports the claim; Judge each cited source, and watch for circular sourcing.
- DOG 2025-09-05, gang graffiti: compare street-level imagery over time; geolocate a mural from shop signs — COVERED BY: Use dated imagery to find when something changed; Collect all readable text, then search the rarest in quotes; Read a symbol in context before labelling it. Named accounts: not used.
- DOG 2026-10-09, TikTok to the streets: separate observation from inference; co-occurrence is not coordination; record disconfirming evidence; treat screenshots as leads — COVERED BY: Attribute an operation only as far as the evidence goes; Search for evidence against the claim; Look at which hashtags appear together. Its scoring framework: REJECT: forecasting model, untested.
- DOG 2026-10-07, Google is automation too: manual searching also exposes the searcher; log what was searched and why — COVERED BY: Know what your tools reveal, and use material lawfully; Log how you searched, and rerun the decisive queries. The rest: REJECT: organisational and legal argument.
- DOG 2023-09-28, RESET (orig. 2021): journal ideas and feelings, step away from screens — COVERED BY: Keep a running research log and save finds at once; Know the warning signs of vicarious trauma, and act on them.
- DOG 2023-09-28, OSINT is a state of mind; 2026-02-03, still a thinking game; 2025-12-22; 2025-08-22; 2025-04-02 — COVERED BY: Treat AI output as leads, never as findings; Define the question before you search (essays, no further instruction).

## Rejected

- OSINTme 2019-11-17, research accounts that do not get shut down — REJECT: evades platform detection; conflicts with the Protocol (rejected 2026-12-04).
- OSINTme 2021-04-18 breach-data resources; 2021-04-05 Facebook data dump; 2023-12-05 crime-forum actor; 2023-05-15 Molfar interview — REJECT: leaked personal data (rejected 2026-12-04).
- OSINTme 2021-01-16 Shodan queries; 2023-02-28 IoT and webcam search engines; 2020-12-23 Iranian IP space; 2020-10-01 Shodan course — REJECT: finds unsecured systems (rejected 2026-12-04).
- OSINTme 2022-06-09 GitHub; 2020-06-25 person search; 2021-08-31 sex-offender registers; 2023-09-30 face search; 2022-08-31 person workflow; 2019-11-01 tools for finding people; 2020-11-07 Google Account Finder — REJECT: profiling private people (most rejected 2026-12-04).
- OSINTme 2021-10-31, fake covid certificates: decoding a QR code — REJECT: gets the encoding wrong and shows a named person's certificate data.
- OSINTme 2020-09-28, Google custom search engines — REJECT: 2020 tool advice, 100-result limit, shared engines include people-search sites.
- OSINTme 2026-03-22, Handala websites — REJECT: indicator list with Shodan queries, no method.
- OSINTme 2019-12-03 MW-OSINT interview; 2020-02-07 The Beacon interview — REJECT: built on a hacked forum's data, or opinion with no method.
- OSINTme 2020-08-11 NSA location advice; 2019-12-12 keyloggers; 2020-04-16 malware signs; 2019-12-07 hidden cameras; 2020-08-26 smart devices; 2024-02-29 attacks on my website; 2023-11-30 uBlock — REJECT: general device security, not research method.
- OSINTme 2020-01-15, APT1 opsec failures — REJECT: historical account; its lessons are already in the opsec techniques.
- OSINTme 2020-05-05 Nostradamus; 2020-02-16 coronavirus disinformation; 2020-02-23 CAB bitcoin; 2020-01-26 and 2020-03-16 coronavirus resources — REJECT: commentary or dated lists.
- OSINTme 2021-11-14, Trace Labs CTF guide — REJECT: competition tips; collects on real missing people at speed.
- OSINTme 2019-10-24 Tricky Thursday #1; 2022-07-31 domain and IP list; 2025-10-31 Linux apps; 2024-05-17 newsletters; 2021-09-12 blogs; 2022-09-30 layoffs; 2020-10-25 ClipDrop — REJECT: untested tool lists.
- OSINTme interviews 2019-11-09 (Stella), 2020-01-31, 2021-03-15, 2021-07-17, 2021-10-21, 2022-06-19, 2022-08-07, 2023-01-12 — REJECT: career or opinion, no instruction.
- OSINTme, about 12 dark-web and crime-forum posts (2019-11-24, 2020-03-26, 2020-06-12, 2020-11-21, 2021-02-20, 2021-03-27, 2021-06-15, 2022-02-12, 2022-07-14, 2022-11-10, 2023-06-30, 2025-03-31) — REJECT: link lists to criminal markets (judged by title and the 2026-12-04 report; not re-read).
- OSINTme, off-scope posts judged by title, not read: setup parts 1–2 (2019), admin/admin parts 1–3 (2020), Autopsy training, cyber kill chain, EncroChat, Irish intelligence agency, policing Ireland's cyberspace, Hack The Box, podcast and radio notes, book lists (2021, 2022, 2023, 2026), exam tips (CySA+, PenTest+, CISSP, cloud), ransomware posts (2021–2024, incl. Conti manuals and Ransomwhere), vishing (2021-06-24, skimmed), job and training posts, 3-year summary, SANS talk notice, refrigerator attack (2026) — REJECT: off scope.
- DOG 2025-11-04, black swans: "silence test", word-frequency drift, speed of spread — REJECT: asserted without evidence; not concrete enough to act on.
- DOG 2023-09-13 AI extraction of personal data; 2025-12-01 and 2025-12-08 (false-minor accounts); 2024-09-26 emotions — REJECT: Protocol or do-no-harm conflict (rejected 2026-12-04).
- DOG 2026-03-23 proxy violence; 2025-11-23 HUMINT; 2025-09-29 beyond dashboards; 2022-02-07 feelings — REJECT: opinion, no method.
- DOG 2025-11-17 raw data; 2025-11-19 jobs; 2025-12-11 law-enforcement training; 2026-01-07 next five years — REJECT: filler.

## Summary

- Posts: 173 listed (134 + 39). 20 already cited and skipped. About 75 read in full or in their instructional parts for this pass (all 29 uncited DOG posts by headings, 12 of them in detail; about 55 OSINTme posts, including the 14 uncited candidates of the 2026-12-04 screen). About 60 OSINTme posts were rejected on title and the earlier report without re-reading; they are named above.
- Candidates examined: about 75 lines above. ADD: 21 blocks from 19 posts (3 new techniques, 9 extensions, 9 tool notes). Covered: 19 lines. Rejected: the rest.
- Why the earlier pass missed these: most ADD items were ranked "medium" or "low" on 2026-12-04 and never drafted (Polish ID, URL editing, YouTube, Telegram, Reddit, Aleph, capture tools, WiGLE, place aliases, emoji, report structure), or sat in posts it had not read (private mode, extensions, sender spoofing).
- Cautions kept: nothing from before 2024 is presented as current tool advice (tool notes are dated and `[unverified]`; the two pre-2024 techniques give the year and are hedged). No statuses were tested, because only the two blogs were fetched. No vendor or tool site is linked. Research-identity advice was not touched.
- Checks: every OLD line occurs exactly once in `lessons.md`; all `[[...]]` targets exist; `check_citations.py` reports only the 19 new URLs (13 OSINTme, 6 DOG).
