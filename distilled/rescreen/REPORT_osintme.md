# osintme.com: screening report (2026-12-04)

Saved by the main session from the agent's reply (the agent could not write files). Scratch: /private/tmp/claude-501/s/060668695881/scratchpad/osintme/ (`index.json` = all 134 posts with titles and dates; `pages/` = the 40 articles read). Not an approved source: adding any of this needs the user's OK and a sources file.

## Summary

- 134 posts, 2019-10-01 to 2026-11-04 (2019: 15, 2020: 38, 2021: 33, 2022: 21, 2023: 14, 2024: 5, 2025: 4, 2026: 4). Mix: interviews, "Tricky Thursday" tips, link lists, career posts, ~12 dark-web/forum posts, ~12 phishing/scam/ransomware (mostly Irish). 40 read, 2–2.5 s apart.
- Author: Maciej Makowski; says ~13 years with An Garda Síochána (Security & Intelligence; National Cyber Crime Bureau), private-sector infosec since 2019. Not independently checked.
- Best posts: first-hand walkthroughs with screenshots and stated reasoning. Many others are untested tool lists. No affiliate or sponsored content found; mild self-promotion.
- Often stale or wrong in details: `cache:` (retired 2024), `inposttitle:`; Telegram "People Nearby" (probably removed 2024); QR payload called Base64 (EU certificate is Base45); "southern hemisphere" for Accra (~5°N); one 2025 post links an arXiv paper via chatgpt.com.
- Ethics mixed: strong on opsec and legal limits, but some posts sample leaked personal data, enter unsecured portals, or advise evading fake-account detection.
- **Verdict:** citable as practitioner testimony for first-hand walkthroughs and the opsec/legality/harm posts. Not for tool status without re-checking, law outside Ireland, or leaked-data posts. Focus is cybercrime and fraud; helps mainly with website/infrastructure attribution, working safely, and some platform notes.
- **Doesn't fill:** deepfake detection, TikTok, hashing and custody logs (only names capture tools that hash). Wellbeing: one paragraph in an interview.
- **Checked:** GitHub `username.keys` / `pull/N.patch` and YouTube `img.youtube.com/vi/ID/0–3.jpg` work. Respond only: crt.sh, urlscan.io, Reveddit, Lyzem, OCCRP Aleph, kmsec favicon-hash, dnstwister, CyberChef, wheregoes, overpass-turbo, Hunchly, OSIRT, Europol Trace an Object, bit.ly "+" (no destination without JS). Not checked: Shodan favicon search (account), LinkedIn tricks.

## Ranked candidates (url — title — date)

1. **Opsec failures seen in real cases** (Working safely, or Sensemaking). Private phone screenshots became evidence; case-phone contacts synced to Google; work email or reused passwords link research accounts via breaches; tired mis-click re-shared a subject's post; accidental call to a subject (disable outgoing calls); VPN without kill switch; "people you may know". Protocol pp. 33, 39, 41. High.
   https://osintme.com/index.php/2022/01/17/examples-of-opsec-and-privacy-fails-when-doing-osint/ — Examples of opsec and privacy fails when doing OSINT — 2022-01-17
2. **Your tools leak your inquiry, and "public" doesn't always mean lawful** (Working safely). VirusTotal uploads downloadable by subscribers; tools log queries; PI licensing varies; injunctions can make downloading a public breach dump illegal; GDPR; crowd investigations become doxxing. Legal examples Irish, 2024. Protocol pp. 12–14, 27–28. High.
   https://osintme.com/index.php/2024/01/31/the-osint-mindset-obstacles-considerations/ — The OSINT mindset: obstacles & considerations — 2024-01-31
3. **Stay passive: probing a system isn't open-source research** (Working safely). Port scanning as preparatory offence; R v Cuthbert (UK, 2005). Medium.
   https://osintme.com/index.php/2023/08/31/resources-for-port-scanning-and-could-doing-it-land-you-in-prison/ — Resources for port scanning – and could doing it land you in prison — 2023-08-31
4. **Find sister sites of an impersonation site through shared fingerprints** (Verification or People & orgs; plus dated tool note). Favicon hash on Shodan/Censys; TLS certificate on crt.sh/Censys; HTML hash on urlscan (fails on dynamic pages); dnstwist look-alikes; IP reputation. Guide has only WHOIS. High.
   https://osintme.com/index.php/2025/01/20/the-importance-of-favicons-in-website-osint-research/ — The importance of favicons in website OSINT research — 2025-01-20
   https://osintme.com/index.php/2021/12/06/how-to-investigate-a-massive-phishing-campaign/ — How to investigate a massive phishing campaign — 2021-12-06
5. **A site can change owner while its pages look the same: check domain history** (Archives or Verification). perl.com hijack: historical WHOIS and DNS showed it; Wayback and urlscan didn't. Medium-high.
   https://osintme.com/index.php/2021/02/09/the-curious-case-of-the-perl-com-domain-hijack/ — The curious case of the perl.com domain hijack — 2021-02-09
6. **Read a suspicious site's source code and scripts** (Verification). Country-redirect table exposed four sibling sites; reviews generated from randomuser.me. Medium-high.
   https://osintme.com/index.php/2020/05/22/new-spam-phishing-campaign-on-whatsapp-investigating-fake-dominos-pizza-websites/ — New spam / phishing campaign on Whatsapp – investigating fake Dominos pizza websites — 2020-05-22
7. **Find clones and co-hosted sites** (Verification; could merge into 4). urlscan "structurally similar"; reverse IP; PublicWWW; report to host abuse contact. Medium.
   https://osintme.com/index.php/2020/05/10/a-guide-to-investigating-scam-text-messages-and-websites-fake-revenue-online-page/ — A guide to investigating scam text messages and websites – fake Revenue Online page — 2020-05-10
   https://osintme.com/index.php/2020/03/05/osint-me-tricky-thursday-4/ — Osint Me Tricky Thursday #4 – Website OSINT — 2020-03-05
8. **Estimate deaths from paper trails** (Archives or Geolocation). Posthumous medal serial numbers vs official figures (needs baseline and sequential numbering); cemetery growth in satellite imagery (needs local confirmation); body-bag tenders. Relays InformNapalm, Reuters, Molfar. Obituary `site:` searches need a privacy caution. Medium-high.
   https://osintme.com/index.php/2023/10/31/halloween-osint-death-records-obituaries-graveyard-mapping-and-more/ — Halloween OSINT: death records, obituaries, graveyard mapping and more — 2023-10-31
9. **Identify an object by describing it, then search** (Images). Europol Trace an Object volunteer: infer type/era/audience; one synonym changes ranking ("retro" vs "vintage"); walk related images; warp to camera angle; AI sharpening invents detail. Use only Europol's published crops. Medium.
   https://osintme.com/index.php/2020/09/13/osint-visual-photo-id-and-saving-children-from-online-abuse/ — OSINT, visual photo ID and saving children from online abuse — 2020-09-13
10. **Check a document's internal consistency** (Verification). ID number encodes birth date and check digit; postcode vs city; flat number vs building size. Exclude the breach-database advice. Medium.
    https://osintme.com/index.php/2020/04/05/how-to-osint-fake-polish-id-cards/ — How to OSINT fake Polish ID cards — 2020-04-05
11. **Get the full-size image by editing the image link** (Images); unshorten links. Exclude parameter tampering and ID enumeration. Medium.
    https://osintme.com/index.php/2021/09/30/osint-me-tricky-thursday-8-url-manipulation/ — Osint Me Tricky Thursday #8 – URL manipulation — 2021-09-30
12. **YouTube thumbnails and deleted videos** (Images or Archives). Thumbnails tested; Wayback keeps comments and uploader. Flag unlisted-video hunting. Medium.
    https://osintme.com/index.php/2020/12/10/osint-and-hidden-content-on-youtube/ — Osint Me Tricky Thursday #7 – Hidden content on YouTube — 2020-12-10
13. **Telegram: desktop export; channel search engines** (second citation for Bellingcat #1). Lyzem, TGStat, custom search over t.me. Privacy half dated. Medium.
    https://osintme.com/index.php/2022/10/18/the-osint-me-ultimate-guide-to-telegram-osint-and-privacy/ — The Osint Me ultimate guide to Telegram OSINT and privacy — 2022-10-18
14. **Reddit: search by username and community; removed comments** (People or Query craft). Reveddit (may be limited since 2023). Exclude leaked-data and "my ex" searches. Medium.
    https://osintme.com/index.php/2025/07/18/osint-tools-and-techniques-for-research-on-reddit/ — OSINT tools and techniques for research on Reddit — 2025-07-18
15. **Build a custom search engine over a curated list of sites** (Query craft). Re-check current limits. Medium-low.
    https://osintme.com/index.php/2020/09/28/using-the-google-custom-search-engine-for-osint/ — Using the Google custom search engine for OSINT — 2020-09-28
16. **Tool note: capture tools that hash and log automatically** (OSIRT, Hunchly, Forensic OSINT, Paliscope; managed-attribution browsers). Mostly paid. Medium-low.
    https://osintme.com/index.php/2026/09/30/web-browsers-for-osint-investigators/ — Web browsers for OSINT investigators — 2026-09-30
17. **Exact timestamps hidden in page source** (LinkedIn `createdTime`; custom URL survives name changes). Second citation for Bellingcat TikTok #10. Low-medium.
    https://osintme.com/index.php/2020/04/26/how-to-conduct-osint-on-linkedin/ — How to conduct OSINT on Linkedin — 2020-04-26
18. **Decode a QR code and check it against the specification** (CyberChef). Correct the Base64 error; exclude portal visits. Low.
    https://osintme.com/index.php/2021/10/31/investigating-fraudulent-covid-19-certs-passes/ — Investigating fraudulent covid-19 certs & passes — 2021-10-31
19. **Plan first, list facts, eliminate** (nixintel interview; second citation). Low.
    https://osintme.com/index.php/2019/11/27/advanced-osint-flight-tracking-and-geolocation-an-interview-with-nixintel/ — Advanced OSINT, flight tracking and geolocation – an interview with nixintel — 2019-11-27
20. **Rarest visible business; psychological support as a prerequisite** (Charles White interview). Low.
    https://osintme.com/index.php/2020/10/05/visual-photo-identification-with-charles-white/ — Visual photo identification with Charles White — 2020-10-05
21. **Ships: baseline normal behaviour; IMO number plus name** (Wondersmith Rae interview). Low.
    https://osintme.com/index.php/2022/03/22/the-power-of-maritime-osint-interview-with-wondersmith-rae/ — The power of maritime OSINT – interview with Wondersmith Rae — 2022-03-22
22. **Tool note: OCCRP Aleph** (access possibly restricted since 2025; verify). Low.
    https://osintme.com/index.php/2021/03/10/osint-ing-with-occrp-aleph/ — OSINT-ing with OCCRP Aleph — 2021-03-10
23. **Research accounts: what platforms check** — decide or exclude; written as detection evasion; unregistered SIMs may break law and ToS (Protocol p. 28).
    https://osintme.com/index.php/2019/11/17/how-to-create-osint-investigation-accounts-and-not-get-shut-down/ — How to create OSINT investigation accounts and not get shut down — 2019-11-17

## Case candidates

1. **Fake Domino's link on WhatsApp** (#6) — strong. Key step: reading the page's JavaScript (redirect table, randomuser.me reviews).
2. **Fake Revenue text message** (#7) — strong. Key step: urlscan "structurally similar" found four clones; all taken down.
3. **perl.com hijack** (#5) — good. Key step: registrar and DNS history instead of archived pages. Others found it first; author says so.
4. **Irish bank-phishing campaign** (#4) — involves submitting to a live phishing page; attribution is to the kit seller. Use the favicon-hash pivot as the key step if used.
5. **Trace an Object poster** (#9) — good lesson; sensitive context.
6. **Cat@Net troll farm** (2019-11-04) — weak; names private shareholders. https://osintme.com/index.php/2019/11/04/who-is-behind-catnet-my-osint-investigation/

## Excluded

- Leaked/breached data: breach-data resources (2021-04-18); Russian crime-forum leak sampling (2023-12-05); Facebook data dump (2021-04-05); Molfar interview's hacked databases (2023-05-15).
- Unauthorised access or probing: URL parameter tampering; unsecured certificate portals; OSINT Dojo webcam IP (2022-01-31); IoT/webcam search engines (2023-02-28); Shodan queries (2021-01-16); Iran passive recon (2020-12-23).
- Exposing third parties: GitHub email/secret harvesting (2022-06-09); people-search broker list (2020-06-25); sex-offender registers (2021-08-31); face-search tools (2023-09-30); unlisted-video hunting; family-mapping workflow (2022-08-31).
- ~12 dark-web and criminal-forum link lists (2019–2025).
- Weak/speculative: Nostradamus (2020-05-05); Handala indicators (2026-03-22); conflict-news verification (2020-01-05, dated operators).
- Off scope: exams, careers, podcasts, book lists, ransomware news, HTB, uBlock, 2019 setup series, Linux apps (2025), refrigerator attack (2026).
