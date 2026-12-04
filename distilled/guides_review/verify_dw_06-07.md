# Verification: Digital Witness ch. 6 (Myers) and ch. 7 (Ng), 2026-12-04

Pages checked with `pdftotext -f N -l N -layout "guides/Digital Witness.pdf"`, one page at a time.

## Pages cited in the existing drafts (`techniques_dw_06-07.txt`)

| Draft | PDF page | Claim | Result |
|---|---|---|---|
| Archive a post when you first see it | 258 | 2017 ICC warrant for al-Werfalli based largely on social-media videos; first video deleted from Facebook within three months; survives only because it was downloaded | OK |
| Archive a post when you first see it | 259 | 2017: YouTube's machine-learning filter removed thousands of videos documenting atrocities in Syria | OK |
| Keep one untouched original | 274 | Check hashes whenever data moves between storage media; errors can occur in transfer | OK |
| Keep one untouched original | 277 | Read a storage provider's termination policy: return of materials, costs, timeline | OK |
| Keep one untouched original | 287 | Prefer open, well-documented, widely adopted formats to resist obsolescence | OK |
| Keep one untouched original | (front matter, line 660) | Ng is an archivist at WITNESS | OK (contributor list: Senior Archivist, WITNESS) |
| Save a copy before the page disappears | 260 | 2013 Harvard Law study: 50% of URLs in US Supreme Court opinions since 1996 dead; Chesapeake group: 55% .gov, 56% .org, 67% .edu links dead within six years | OK |
| Describe each saved item (new technique) | 263 | Users need to know where an object came from, why it was made, how it relates to others, plus supplementary information such as a dictionary or instructions to open the file | OK |
| Describe each saved item | 272 | Unique ID linked to a spreadsheet metadata record; do not keep key information only in folder names, which can be lost in migration | OK |
| Describe each saved item | 280 | Controlled vocabularies with a definition for each violation; HURIDOCS micro-thesauri; when cataloguing falls behind, use a simpler schema with a handful of required fields | OK |

No WRONG or UNSURE pages.

## New drafts (`techniques_dw_06-07_new.txt`)

All pages confirmed the same way: 267–268 (Bemba screenshots, WARC/API/context note), 269 (significant properties: content, context, rendering, structure, behaviour; screenshot loses clickable links), 270 (local archive with direct contact), 271–272 (ingest workflow), 284 (YouTube makes no preservation commitment), 287–288 (deepfakes raise authenticity demands; NDSA levels, Level 1 contents), 202–204 (definite keywords; medical/legal/local terms), 230, 232, 235 (identifier sets; relatives on friend lists; tags in associates' posts), 239–240 (email patterns; usernames; numeric IDs), 241 (phone number formats with quotes and OR).

Counts: 1 new technique, 9 extensions, 3 tool notes, 0 cases.

Notes for the merger:
- "Capture everything you would need to prove what you saw" is also extended by `techniques_dw_08-10.txt`; `apply_additions.py` merges them. Check the merged line reads well; it gets long.
- "Save a copy before the page disappears" is extended by both my existing draft (link rot) and the new file (YouTube is not an archive). The two additions are separate points.
- The email-pattern tool note tells readers to check whether a platform still allows search by email address (Myers used Facebook's search box in 2019–20).
- While checking the format I ran `python3 -I scripts/apply_additions.py --help`. The script has no help option, so it ran on its default folder (`distilled/additions`) and stopped at an assertion ("OLD not unique/found" for "Date a photo from things that change") before writing anything. It did not change `lessons.md` or `lessons.preview.md`. The one-line change to `lessons.md` in `git diff` (the intro paragraph) was already there and is not mine. That assertion may mean a stale draft sits in `distilled/additions`.

## Candidates skipped, and why

- Ch. 6, p. 228, Wayback Machine misses videos, live streams, logged-in pages: duplicate of "Match the archiving tool to the job" and "Archive a post when you first see it".
- Ch. 6, p. 256, OpenCorporates and Investigative Dashboard database list: OpenCorporates is already in "Read company filings" and its tool note; the Al Jazeera draft already adds Investigative Dashboard to that technique. Domain-ownership sites (DomainTools, Whoisology, DomainBigData) are covered by "Check a domain's ownership history" and the DNS/WHOIS tool note; DomainBigData's status is doubtful.
- Ch. 6, pp. 228–229, search-engine caches (Lubitz example): obsolete (Google removed `cache:` in 2024).
- Ch. 6, p. 240, TwitterId.com, TweetBeaver, lookup-id.com, findmyfbid.com: dead or unreliable; the numeric-ID technique names no tool.
- Ch. 6, p. 233, name variants (Alex/Sasha, transliteration, married names, middle names): duplicate of "Before searching a name, list its variants".
- Ch. 7, p. 259, platform shutdowns (Bambuser 2018 two-month download window): minor; the takedown risk is already covered by "Archive a post when you first see it".
- Ch. 7, p. 274, Backblaze drive-failure figures: 2013/2019 data, dated; the advice (replace media before failure) is already in "Keep one untouched original".
- Ch. 7, p. 288, ISO 16363 / Trustworthy Digital Repositories audit: institutional standard, too heavy for the guide's audience.
- Ch. 7, pp. 288–289, conclusion (decentralised archiving): general argument, no technique.
- Ch. 7, pp. 289–293, endnotes: tool URLs only (md5deep, Siegfried, MDQC, MediaConch, FFmpeg, MediaInfo, BagIt, METS, Tesseract, ExifTool, CollectiveAccess, ResourceSpace, AtoM, Dublin Core/PREMIS/PBCore/MODS). The intake tools are in the new tool note; the rest are archive-system detail beyond scope.
