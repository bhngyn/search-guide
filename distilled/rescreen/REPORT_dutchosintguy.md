# Dutch OSINT Guy blog: screening report (2026-12-04)

Saved by the main session from the agent's reply (the agent could not write files). Fetched corpus (39 posts, HTML and text, sitemap): /private/tmp/claude-501/s/060668695881/scratchpad/dog/ — reuse it rather than fetching again. Not an approved source: adding any of this needs the user's OK and a sources file like `data/bellingcat_sources.json`.

## Summary

- 39 posts, 2022-02-07 to 2026-11-25 (index: `blog-posts-sitemap.xml`; use each page's `datePublished`, not sitemap lastmod).
- Author: Nico Dekens, ~20 years as a Dutch law-enforcement intelligence analyst; SANS instructor (SEC497, SEC587 lead author); OSINTCurio.us co-founder. Works for ShadowDragon (commercial OSINT vendor): disclosed once, but 10 posts link ShadowDragon without saying so. Consulting/training pitch on the home page.
- Four 2023-09-28 posts are reposts: opsec (orig. 2019-04-18, OSINTCurio.us), vicarious trauma (2020-06-08), RESET (2021-02-09), "State of Mind" (2018-01-14, Medium). Date advice from the original.
- ~15 method posts, ~20 opinion essays (mostly AI eroding critical thinking), ~4 SEO filler.
- 2026 posts are the strongest: careful about what evidence supports; cite OWASP, NIST, ICD 203, NCSC, CISA. Older posts are tool lists, several stale.
- Framed for threat intelligence and law enforcement; methods transfer to human-rights work.
- **Citable** as a practitioner source for the 2026 method posts and the trauma/opsec basics. Not for unpublished test claims, or pre-2024 tool advice unless re-checked.
- **Fills:** graphic-content wellbeing; opsec basics (with caveats); AI-assisted OSINT (strongly); hashing (partly: comparing copies); AI-generated images (one heuristic). **Still open:** custody log, deepfake video/audio tools, Telegram/TikTok methods.

## Ranked candidates (url | title | published)

1. **Prompt injection: treat source files as data; inspect hidden content before any AI reads them** (Searching with AI). Off-screen HTML, aria-labels, PDF annotations/layers/metadata, hidden sheets/cells; clean comparison copy; extraction-only prompts with source locations; no send/change permissions. Not in the guide. Durable; Apache Tika, ExifTool, LibreOffice respond. Don't link the post's Dropbox lab files. High.
   https://www.dutchosintguy.com/post/when-the-source-attacks-back-prompt-injection-is-coming-for-osint | When the Source Attacks Back: Prompt Injection Is Coming for OSINT | 2026-08-31
2. **Decide which AI uses are bounded, cautious or off-limits at each stage** (Searching with AI or Working safely). No non-public case material (incl. investigative intent) to hosted AI; keep originals beside AI transforms; "unverified" labels survive export; model never assigns confidence; "no connection was established from the sources examined"; trace every conclusion an error touched. Supersedes the author's 2023 extraction post. High.
   https://www.dutchosintguy.com/post/ai-risks-in-osint | AI Risks in OSINT: When You Should Not Use AI | 2026-11-25
3. **Reduce the impact of graphic material** (Images or Working safely). Mute, no headphones; greyscale; smaller screen; short breaks; watch with a colleague; boundaries; trauma-specialist check-ups; early warning signs. Orig. 2020; author not a clinician. High.
   https://www.dutchosintguy.com/post/vicarious-trauma-osint-a-practical-guide | Vicarious trauma & OSINT - A practical guide | 2023-09-28 (orig. 2020-06-08)
4. **Start opsec from a threat model; separate work from personal identity** (Sensemaking or Working safely). Silent-to-loud tools; no personal/office networks; blend language, time zone, hours; avoid correlation fingerprinting; check your device fingerprint. Stale tools (HTTPS Everywhere retired; others unchecked; deviceinfo.me responds; whoer.net 403). Exclude its recon-target list (SSNs, passwords); sock puppets only with the Protocol's ToS caveat. High for the durable half.
   https://www.dutchosintguy.com/post/basic-opsec-tips-tricks-for-osint-researchers | Basic OPSEC tips & Tricks for OSINt researchers | 2023-09-28 (orig. 2019-04-18)
5. **A fake place has atmosphere but no paperwork: test images for hard anchors** (Images; part of the deepfake gap). AI street scenes lack house numbers, doorbells, plaques, utility covers; "no visible inconsistencies" ≠ real; AI annotation can re-render and invent evidence — annotate on a separate layer. One model, mid-2026. High; also a case.
   https://www.dutchosintguy.com/post/the-amsterdam-street-that-never-existed | The Amsterdam Street That Never Existed | 2026-06-08
6. **Map how sources relate; verify the claimant, not only the claim** (Verification). Source chain; claimant exists outside self-made profiles; polish ≠ credibility; archive captures lend false permanence; real footage in false context passes AI checks; "appear to trace back to a single origin". Medium-high.
   https://www.dutchosintguy.com/post/evidence-poisoning-the-osint-crisis-nobody-is-ready-for | Evidence Poisoning: The OSINT Crisis Nobody Is Ready For | 2026-05-09
7. **Before a tool joins the workflow, ask who built it and what it sees** (Searching with AI or Sensemaking; extends "Test a tool on your topic"). Trending repo ≠ security review; pasted keywords/watchlists reveal your case; tools can drop data silently; NCSC/CISA supply-chain guidance. Medium-high.
   https://www.dutchosintguy.com/post/vibe-coding-is-becoming-an-osint-risk | Vibe Coding Is Becoming an OSINT Risk | 2026-04-28
8. **Check copies of a file by hash** (Archives / preservation). SHA-2 (example is SHA-512) in CyberChef or shell; identical hash = identical content. Comparing copies only, not hashing at capture or custody logs. Cite the method only (example mentions a breach dataset). CyberChef responds. Medium.
   https://www.dutchosintguy.com/post/cryptography-osint-the-fundamentals | Cryptography & OSINT - The fundamentals | 2022-11-15
9. **Mine a video's audio for clues** (Images). Listen for names, dialect, bells, transport, birds, broadcasts; extract audio; identify language; live-translate; reference libraries (xeno-canto, Macaulay Library, translatedlabs, Nature Sound Map, Sound Cities, Omniglot, Localingual respond; sounds.bl.uk didn't). Medium-high.
   https://www.dutchosintguy.com/post/audio-osint | Audio OSINT | 2022-10-11
10. **Before trusting an AI summary, ask five questions** (Searching with AI): sources? what was flattened? fact/inference/speculation separate? what would disprove it? have I read enough raw material? Medium.
    https://www.dutchosintguy.com/post/ai-may-not-replace-analysts-it-may-break-them-first | AI May Not Replace Analysts. It May Break Them First. | 2026-03-13
11. **Pivot on suspicious infrastructure passively; never touch the lure** (People & orgs; extends RDAP note). RDAP, certificate transparency, historical DNS, nameserver pairs, favicon/JS hashes, form actions; blue check = subscription; verify journalists via the outlet's staff pages; report each link to its provider. Don't reproduce the ~99 handles; prefer WARC over PDF. Medium; also a case.
    https://www.dutchosintguy.com/post/phishing-campaign-identified-how-osint-exposed-a-real-calendly-link-in-a-fake-bloomberg-interview-i | Phishing Campaign Identified: How OSINT Exposed a Real Calendly Link in a Fake Bloomberg Interview invite trough a x.com DM | 2026-10-05
12. **Tool note: check a Wi-Fi name seen in a photo against WiGLE, as support only** (Geolocation). SSID vs BSSID; crowd-estimated positions; no result ≠ negative. Desk check only: exclude field wardriving and device tracking. WiGLE responds. Medium-low.
    https://www.dutchosintguy.com/post/wardriving-for-osint-reading-the-wireless-layer-without-crossing-the-line | Wardriving for OSINT: Reading the Wireless Layer Without Crossing the Line | 2026-09-10
13. **Add slang, area codes and nicknames to place-name searches** (Query craft; extends "Search every name"). Alias list before alerts. Cite the alias idea only. Medium-low.
    https://www.dutchosintguy.com/post/how-osint-investigators-miss-clues-hidden-in-plain-sight-cities-with-hundreds-of-names | OSINT - Cities with hundreds of names | How OSINT investigators miss hidden clues | 2026-01-02
14. **Emoji as code** (Images or Query craft). Emojipedia, FastEmoji (respond); emoji keyboard shortcuts. Low-medium.
    https://www.dutchosintguy.com/post/cryptography-osint-can-you-read-emoji | Cryptography & OSINT - Can you read Emoji? 🕵️‍♂️📖❓ | 2023-02-27
15. **Report structure** (Sensemaking): bottom line first, scope and limits, methods that say what each tool did, named framework (ACH). Don't adopt its "three independent sources" rule. Low.
    https://www.dutchosintguy.com/post/osint-analysis-intelligence-report-writing | OSINT Analysis Intelligence Report Writing | 2025-11-17
16. **AI hygiene checks** (Searching with AI; mostly overlaps). Low.
    https://www.dutchosintguy.com/post/critical-thinking-collapse-2-0-ai-s-impact-on-osint | Critical Thinking Collapse 2.0: AI's Impact on OSINT | 2026-02-11
17. **Watch behaviour, not volume; verify a clip before counting it** (Sensemaking). Low.
    https://www.dutchosintguy.com/post/from-tiktok-to-the-streets-why-17-october-could-matter-for-france | From TikTok to the Streets? Why 17 October Could Matter for France | 2026-10-09

## Case candidates

1. **The Amsterdam street that never existed** (2026-06-08) — strongest. Key step: listing hard anchors and finding none. Label it as a designed experiment with one model, mid-2026.
2. **The fake Bloomberg interview** (2026-10-05). Key step: passive pivot to a callback host on a new domain serving a fake login. Credit the OAuth finding to the other public investigation; leave out targeted handles.
3. TikTok to the streets (2026-10-09) — weak; not recommended.

## Excluded

- AI extraction of usernames/emails/phones from datasets (2023-09-13): pastes personal data into hosted chatbots; Bard gone.
- Algorithmic anxiety (2025-12-01) and The Kids Aren't Alright (2025-12-08): false-minor accounts (ToS) and unpublished data; anecdotal.
- OSINT emotions (2024-09-26): drawing out disclosures from heated threads — do-no-harm concern.
- Crowd-sourced mapping tools (2024-11-15): overlaps; WiGLE device tracking. Mapillary and KartaView respond if wanted as tool notes.
- Gang graffiti (2025-09-05): overlaps; value is a list of named accounts.
- Proxy violence (2026-03-23): opinion; unsourced role map.
- Google Is Automation Too? (2026-10-07): organisational/legal argument.
- SEO filler: raw data (2025-11-17), OSINT jobs (2025-11-19), LE training (2025-12-11), next five years (2026-01-07).
- Essays with no new method: 2022-02-07, 2023-09-28 State of Mind, RESET (some wellbeing value), 2025-04-02, 2025-08-22, 2025-09-29, 2025-11-04, 2025-11-23, 2025-12-22, 2026-02-03.
