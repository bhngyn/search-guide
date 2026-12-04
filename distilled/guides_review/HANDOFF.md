# Handoff: integrating Digital Witness and the Al Jazeera handbook

Last updated 2026-12-04. Read `BRIEF.md` in this folder first.

## Done

- Both documents identified, kept out of git (`guides/` in `.gitignore`), and set up as approved, citable sources (allowlists in `data/`, checker support, page labels). Not yet committed; `site/index.html` was rebuilt with the new label styles only.
- Text extracted to the scratchpad (see `BRIEF.md`; regenerate with `pdftotext -layout` if it has been cleared).
- `distilled/lessons.md` and the live site are unchanged by this work (225 techniques, 139 tool notes, 43 cases).

## In progress

Five review agents ran for about 10 minutes each (2026-12-04) and returned partial drafts plus notes. Their output is saved here as:

- `notes_dw_06-07.md` — Digital Witness ch. 6–7 (discovery, preservation)
- `notes_dw_08-10.md` — ch. 8–10 (Syrian Archive, verification, satellite imagery)
- `notes_dw_11-13.md` — ch. 11–13 (ethics, trauma, digital threats)
- `notes_dw_parts_I_IV.md` — intro, ch. 1–5, 14–15 (history, law, evidence)
- `notes_aljazeera.md` — the Al Jazeera handbook

All five reported; their full replies are saved verbatim below each file's header note.

## Decisions needed / known issues

- **Digital Witness page numbers: decided.** The PDF has no printed page numbers, so the user chose (2026-12-04) to cite it as `Digital Witness, ch. N (Author), 2020, PDF p. N`. Draft citations in the notes have been converted; check any new ones.
- **Al-Werfalli worked case.** Digital Witness covers its legal significance but not a search process. A real case would need Bellingcat's "How a Werfalli Execution Site Was Geolocated" (2017), which must be fetched, dated (the book gives two dates) and added to `data/bellingcat_sources.json` first.
- **Al Jazeera page offset.** `osih.txt` page counts run 2 lower than the PDF; cite PDF pages.
- **Overlapping extensions.** Several drafts extend the same existing technique (e.g. "Capture everything you would need to prove what you saw", "Archive a post when you first see it", "Save a copy before the page disappears"). `apply_additions.py` merges new sentences from several drafts of one line, but check the result reads well.
- **Out-of-date material to keep out:** Google `cache:` (gone 2024), Facebook Graph Search, Terraserver, websta.me, TwitterId, Tweepsect, `link:`, Orkut, Amnesty's YouTube DataViewer (believed gone), youtube-dl (now yt-dlp), DigitalGlobe naming; Digital Witness ch. 14's deepfake section (superseded by the guide's AI material).

## Draft counts in the notes

| Notes file | Drafted | Candidates left | Unread |
|---|---|---|---|
| notes_dw_06-07.md | 1 new technique, 3 extensions | ~13 | end of ch. 7 (after PDF p. 288) |
| notes_dw_08-10.md | 3 new techniques, 5 extensions | ~9, incl. MH17 launcher case | ch. 9 after PDF p. 383; all of ch. 10 |
| notes_dw_parts_I_IV.md | 2 new techniques, 2 extensions | ~7 | intro, ch. 1, most of ch. 2–3, ch. 4–5, end of ch. 15 |
| notes_aljazeera.md | 2 new techniques, 2 extensions, 1 tool note | ~6 | PDF pp. 1, 4–13, 17–23, 30–35, 40–51 |
| notes_dw_11-13.md | 1 new technique, 4 extensions | ~9 | ch. 12 PDF ~466–477 and ~486–498; ch. 13 sections 2.2–2.3, 3, 4.2, 5.2 |

## Next steps for a fresh session

1. Read each `notes_*.md`. Finish the items listed under "candidates not drafted" and read the sections listed as unread.
2. Move finished drafts into `techniques_*.txt` / `cases_*.md` in this folder (the merge script reads only those names; `notes_*.md` are ignored).
3. Review drafts for duplicates against `lessons.md`, then merge, build, check citations, check the page, commit and push (commands in `BRIEF.md`).
4. Update the footer credits in `site/src/template.html` and line 3 of `lessons.md` to name Digital Witness and the Al Jazeera handbook, and update `CLAUDE.md` (approved sources) and memory.

## Session 2 (2026-12-04, paused by the user)

- Drafts pulled out of the notes by script into `techniques_<slug>.txt` (26 blocks). Every OLD line matches `lessons.md` exactly, and a dry run applies them all.
- `lessons.md` was backed up to `distilled/backups/lessons.md.bak-20261204-pre-guides`. NOTHING has been merged yet.
- Already done: credits added to `site/src/template.html` (footer paragraph and meta description) and to line 3 of `lessons.md`; `CLAUDE.md` approved-sources note; memory note. The site was built once with these and passes.
- Seven finishing agents ran under `AGENT_BRIEF.md`. Each wrote `techniques_<slug>_new.txt` and `verify_<slug>.md`:
  - Finished: dw_06-07, dw_10, dw_11-13, dw_I_IV_a, dw_I_IV_b.
  - **Stopped before finishing:** dw_08-09 wrote only `verify_dw_08-09.md` (no drafts), so ch. 8–9 candidates and the rest of ch. 9 are still to do. The Al Jazeera agent was cut off mid-way; its partial output is `PARTIAL_aljazeera_new.txt` (renamed so the merge skips it — check it and finish it).
- Fixes to make at merge (from the verify files):
  - `techniques_dw_parts_I_IV.txt`: in "Look for the competing explanation", change PDF p. 568 to p. 569. In "Treat online material as one piece", add pp. 556, 546 and 114. In "Ask what never gets posted", add pp. 572–573.
  - `techniques_dw_11-13.txt`: add PDF pp. 478, 483, 438 and 508 where `verify_dw_11-13.md` says.
  - dw_11-13 new technique "Prepare for attacks on you and your team": two sentences are inferred, not from the book. Cut or reword them.
- Lines extended by several drafts. Check the merged text reads well and trim it:
  - "Capture everything…" and "Save a copy…"
  - "Grade your confidence", "Write the report…" and "Show only what the finding needs"
  - "Test whether what you publish…" and "Treat 'not found'…"
  - "Look for more than true colour" and "Date a physical change", which the Al Jazeera satellite pages may also extend
- For the user to decide later: a possible Cameroon torture-video worked case (ch. 1, PDF pp. 58–60). For the Al-Werfalli case, the Bellingcat article's date is unclear (10 March vs 3 October 2017 in the URL).

## Session 2, continued: MERGED (2026-12-04)

- All seven slices finished (`techniques_*_new.txt`, `cases_dw_08-09_new.md`, `verify_*.md`). The page fixes from the verify files were applied to the drafts, and two inferred sentences were cut. Author labels were standardised (comma-separated).
- Merged into `lessons.md`: 18 new techniques, 10 tool notes, 55 extended lines, 1 case (MH17 launcher, Geolocation & maps). The guide now has 243 techniques, 149 tool notes and 44 cases.
- After the merge, five of the longest lines were trimmed (Capture everything, Plan your opsec, Keep your own phone, Reduce the impact, Know the warning signs) (cut sentences listed in this session; backup `distilled/backups/lessons.md.bak-20261204-post-merge` is the untrimmed merge). Digital Witness links on one line from the same chapter were combined into one link (`PDF pp. 353–360`).
- Build and citation check pass; the page was checked in the preview.
- Not done: commit and push (waiting for the user). The Cameroon torture-video case and the Al-Werfalli case are still parked for the user.
- **Do not re-run `apply_additions.py --dir=guides_review`**: the drafts are already merged and a second run would fail (the OLD lines no longer exist).

## Cross-check and final fixes (2026-12-04)

- Three fresh agents checked 378 added claims against the cited PDF pages (inputs and saved findings in `crosscheck/`). They found 25 problems: 9 missing or wrong pages, and 16 sentences that overstated or went beyond the book. All were fixed in `lessons.md` (backup before the fixes: `distilled/backups/lessons.md.bak-20261204-pre-crosscheck`). An inferred sentence in "Keep your own phone" was also replaced and its unsupported p. 534 link removed.
- `lessons.md` is now the canonical text. The `techniques_*` draft files hold the pre-fix wording; do not merge them again.
- Cases intro and footer in `template.html` now mention Digital Witness.

## Follow-ups (2026-12-04, later)

- **Cameroon case: merged.** "The torture video from Cameroon's Far North" (Verification & provenance) is built from Digital Witness ch. 1, PDF pp. 58–60. Its "obvious approach" uses the claim the book says was circulating on social media (that the video showed the crackdown in the English-speaking regions). The draft is in `cameroon/`; do not merge it again. The guide now has 45 cases.
- **Al-Werfalli article date: settled.** Bellingcat, "How a Werfalli Execution Site Was Geolocated", Bellingcat Investigation Team, published 3 October 2017 (URL path /news/mena/2017/10/03/how-an-execution-site-was-geolocated/). The book's "10 March 2017" is the URL date read day-first. The case is still not drafted: the article sits in Bellingcat's Investigations section (/news/), not /resources/, so adding it to the allowlist is the user's call. It names TerraServer imagery and carries a correction that the uploader did not film the video.
