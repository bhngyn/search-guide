<!-- Saved from a read-only Fable-model review, 2026-12-04. Spot-checked by the main session:
     confirmed 0 links to technique ids, all 243 techniques carry data-kind="durable", and the AI-output
     near-duplicate (lines 1016 and 1161), and the stale "in eight chapters" text in the manual's count script
     (template.html line 732; a first grep missed it). Treat other line numbers as approximate. -->

# Review: organization and design at 243 techniques (2026-12-04, second pass)

Read-only. Measured the built page at 1280px and 375px, and read `distilled/lessons.md`, `site/src/build.py`, `site/src/template.html`, `scripts/apply_additions.py` and the earlier review.

## Verdict

Keep the subject chapters. They match how an investigator thinks mid-task ("I have a video", "I need the owner of this company"), and a phase-based reorganization would not divide the material well (tally below). The visual identity needs no change.

What has broken at this scale is everything around the chapters:

1. Nothing cross-links, so the only ways in are a 30-item title list or a search that returns walls of text.
2. The cases take 71% of the page and sit between the manual and the two reference parts.
3. Three chapters have outgrown their names (Archives, People, Working safely), and about a dozen techniques repeat each other across chapters.
4. Techniques have become mini-essays, which defeats the "titles" view.

The recommendation is a tidy-up plus two index layers, not a restructure.

## 1. Diagnosis

### Size and order

| | 1280px | 375px |
|---|---|---|
| Whole page | 139,101px | 250,266px |
| Field manual | 30,826px | 52,636px |
| Cases (all 45 rendered in full) | 98,389px (71%) | 178,429px (71%) |
| Checklist starts at | 131,069px | n/a |
| Operators starts at | 132,768px | n/a |

The earlier review measured 75,000px at 1280px; the page has nearly doubled. Order is Habits, Manual, Cases, Checklist, Operators. The hero's "in the middle of an investigation" door points to the manual and the checklist, which are 98,000px apart. The operators reference, the most lookup-like part, is last.

### Cross-links: still none

- 0 links to any technique id (`href="#t-` count is 0). Ids are still positional (`t-verification-1`).
- 0 links in the 15 checklist steps and 0 in the 12 habits.
- Each case links only to its chapter, not to the techniques it shows.
- The operators part has one inbound link (top nav) and one outbound (`#ch-query`). The Query chapter does not link to it.
- `lessons.md` has 0 internal links.

### Search

- Covers techniques and tool notes only. Cases (about 28,000 words), habits, checklist and operators are not searched. "reverse image" appears in 8 cases, "archive" in 9; none are shown.
- Every match opens in full. "archive" returns 28 techniques and 12 tool notes over 19,513px; "metadata" 16 techniques over 13,923px; "hash" 11 over 10,896px. No highlighting.
- Matching is by substring, so "hash" very likely picks up "hashtag" and "ship" picks up "ownership" (15 techniques in 6 chapters).
- The "Durable techniques / Tool-specific notes" switch carries no information: all 243 techniques have `data-kind="durable"`. It is really "techniques / tool notes".

### Technique length and granularity

Excluding citation links: 30,272 words, median 110, maximum 329. 101 techniques exceed 120 words and 34 exceed 200. Working safely has a median of 209 (with links) and 9 of its 23 over 250. Titles average 53 characters; 72 exceed 60.

Longest (words with links, line in `lessons.md`): "Capture everything you would need to prove what you saw" (371, line 618); "Find the first uploader, not the aggregator" (354, line 74); "Plan your opsec from a threat model…" (353, line 1280); "Know the warning signs of vicarious trauma…" (339, line 1260).

Granularity is uneven. Geolocation has four shadow techniques (lines 420, 444, 446, 448), two of them under 75 words. Line 1280 holds a threat model, identity separation and more in one item.

Order inside a chapter is the order of insertion, not a logical one. The shadow techniques are split by 11 unrelated items. No chapter has sub-headings (earlier review L5, now urgent: 35, 34 and 31 items in flat lists).

### Chapter boundaries

- **Archives & the past is two chapters.** Lines 614–634 are collection and preservation (hashing, chain of custody, untouched originals, Telegram export, archiving tools): 11 of 25 techniques but 2,120 of the chapter's 3,421 words. A reader looking for "how do I preserve this" would look in Working safely, which has none of it. "Estimate deaths from the records they leave" (line 638) is analysis, not archives.
- **People, organizations & specialized collections (35) is five subjects:** people and accounts; companies, property and filings; websites and infrastructure (lines 782–794); aircraft and ships (806–810); asking people (776–780).
- **Synthetic media has no home.** It is split across Verification (line 46), Images (249, 253, 257, 259) and AI (1052, 1054).
- **Query craft vs. operators reference:** the split is right (how to think vs. syntax), but they are 100,000px apart and barely linked.
- **Verification vs. Images:** "Check an image fully, including its metadata" (42) overlaps "Check the file's details before searching the image" (207) and "Treat EXIF GPS as a lead to check" (404).

### Near-duplicates (title, line)

- "Treat AI output as leads, never as findings" (1016) and "Use AI output as leads, not findings" (1161), plus "Check AI output line by line" (60) and habit 9.
- "Log where and how you searched…" (937) and "Keep a running research log and save finds at once" (1145), plus "Grade your confidence and keep records" (68).
- "When numbers disagree, find out why" (40) and "When reputable sources disagree, find out why" (1125).
- "Count independent origins…" (30) and "Confirm a fact through independent routes" (1139).
- "Treat manipulation detectors as weak evidence" (253) and "Treat an AI-image detector as weak on compressed images" (1052).
- "Use historical and dated imagery to find when something changed" (426) and "Date a physical change with dated imagery and maps" (604); related: 227, 261, 460.
- "Save a copy before the page disappears" (614) and "Archive a post when you first see it" (634).
- "Find the term of art…" (911), "Learn the industry's or agency's term of art…" (766), "Use AI to find vocabulary…" (1034).
- "Expect spelling variants for every name" (592) and "Before searching a name, list its variants…" (758).
- "Call or write to the person who knows" (778) and "Turn to people and paper records when web search fails" (1143).

Some repetition across chapters is useful, but it should be a link, not a second copy.

### Mobile

Unchanged from the earlier review's H5. At 375px the chapter rail is `position:static`, a 1,492px strip in a 339px box, and scrolls away. The top nav is 460px in 307px, hiding Operators and Sources. The case list alone is 1,799px.

### Earlier review: status

- **Done:** M1 (habits open), M7 (topic gaps).
- **Still open, worse at scale:** H1 (84 of 149 tool notes wholly unverified, 9 mixed; was 49 of 105), H3 (cross-links), H4 (search), H5 (mobile nav), M3 (checklist position), L5 (sub-headings).
- **Still open:** M5 (`.tag` still .64rem), M8 (smooth scroll, line 20), L1 (chapter title "Searching with AI — and checking it", rail label "AI, checked"), L4 (technique permalinks).
- **Not rechecked:** H2, H6, M2, M4, M6, M9, L2, L3, L6–L8.

## 2. Alternative organizations

### A. Phase-first, following the Berkeley Protocol

Replace the nine chapters with the Protocol's structure: preparation and security; online inquiries; preliminary assessment; collection; preservation; verification; investigative analysis; reporting.

Hand sort of the 243 titles (approximate):

| Phase | Techniques |
|---|---|
| Preparation, security, ethics | ~28 |
| Online inquiries | ~85 |
| Preliminary assessment | ~3 |
| Collection | ~8 |
| Preservation | ~7 |
| Verification (incl. geolocation, dating) | ~92 |
| Investigative analysis | ~22 |
| Reporting | ~6 |

Two bins hold about 73% of the material and would each need the current subject chapters inside them anyway. Three bins are nearly empty. Cost is also the highest: every technique moves, `CHAPTERS`, nine emblems in `art.py`, `by_cat/`, case-to-chapter assignments and the `>= 3 cases` assert all change. **Not recommended as the primary axis.** The phase view is worth having as an index, and the 15-step checklist is already in phase order.

### B. Subject chapters, tidied, with task and phase indexes on top (recommended)

Keep the chapters. Fix the three boundary problems, add sub-headings, merge duplicates, shorten long techniques. Add two entry layers that link to techniques:

- **"Start by task"**: 12 to 15 situations ("I have a photo and need to know where it was taken"; "I need to preserve a post before it is deleted"; "I need to find who is behind a website"; "I am about to view graphic footage"), each listing 5 to 8 techniques in the order you would use them, across chapters, plus one or two cases.
- **The checklist as the phase map**: each of the 15 steps links to 2 to 4 techniques. Add one sentence naming the Protocol's six stages. This delivers alternative A's benefit for a fraction of the cost.

Collapse the cases to one-line cards and move the reference parts together. Cost: medium. No technique changes chapter except the Archives split and about ten merges.

### C. Core and reference tiers

Mark about 40 techniques as "core" and show only those by default; the other 200 appear on "show all" or in search. Possibly split into two pages (guide and reference).

Trade-offs: the default view becomes readable in one sitting, but someone must choose and defend the 40, and the 12 habits already play that role. A hidden tier conflicts with the brief's "no clever UI that hides content", and two pages break the single-file rule. **Not recommended now.** If wanted later, B's tags make it cheap (one more tag).

## 3. Recommendation: do B, in this order

### Quick wins (template and build only; no content decisions)

1. **Fix the empty control.** Replace the "Durable / Tool-specific" switch with "Techniques / Tool notes" and drop the `durable` tag from every group heading.
2. **Collapse the cases.** Render each case as a closed `<details>` whose summary is number, title and a one-line "what it teaches" (earlier M2); open it from the hash, as techniques already do. Removes roughly 95,000px at 1280px, and works without JS.
3. **Reorder the parts:** Habits, Start by task (new), Checklist, Field manual, Operators, Cases, Sources.
4. **Search results as a list.** While a query is active, show matches closed, with the title and a one-line snippet around the matched word, highlighted; open on click. Match on word starts, not substrings. Add case, operator and checklist matches as short link lists under the count. Hide chapter intros during a search.
5. **Mobile navigation:** make the chapter strip sticky under the top bar, or replace it with a "Chapters" select; shorten the top nav labels so all six fit. Remove `scroll-behavior:smooth` (line 20).
6. **Link Query craft and Operators both ways**, and link operator names in technique text to the operator table rows.

### Linking infrastructure (build.py, then content)

7. **Stable ids.** Make technique ids from the title slug. Assert uniqueness. Add a visible "link" anchor in each open technique (earlier L4).
8. **One link syntax.** Allow `[[Technique title]]` anywhere in `lessons.md`. `build.py` resolves it before `inline()` and fails the build if a title does not resolve.
9. **Use it in four places:** a new `## Start by task` section; the 15 checklist steps; the 12 habits; an optional sixth case line, `*Techniques:*`, rendered as "Techniques used" (update `CASE_STUDY_BRIEF.md` and the `FIELDS` check). Also render "Used in case NN" on each technique by inverting the case links.

### Structure (lessons.md and build.py)

10. **Sub-headings inside chapters.** Allow `#### Name` lines within `### Techniques`. Suggested groups:
    - Geolocation: reading clues; narrowing candidates; imagery and maps; sun and shadow; measuring and 3D.
    - People: people and accounts; companies, property and filings; websites and infrastructure; aircraft and ships; asking people.
    - Images: before you search; reverse image search; reading what is in the frame; video and audio; synthetic and manipulated media; weapons and insignia.
    - Working safely: ethics and privacy; opsec; wellbeing.
    Reorder techniques within each group so related ones are adjacent.
11. **Split Archives.** Keep "Archives & the past". Create "Collecting & preserving" from lines 614–634, plus "To collect at scale…" (1129), "Record provenance inside the data itself" (1121), "Record an account's numeric ID…" (762) and "Gather every video of an event…" (263). Needs a tenth `CHAPTERS` row, one emblem in `art.py`, and three cases for the new chapter (or a relaxed assert). Move line 638 to Sensemaking.
12. **Gather synthetic media** into the Images sub-group: lines 46, 249, 253, 257, 259, 1052. Leave a link from the AI chapter.
13. **Merge the duplicate pairs** above into one technique each, keeping all citations, and link from the other chapter. Expect 243 to fall to about 232.

### Content pass (agents propose, script applies)

14. **Shorten the 34 techniques over 200 words.** One action per technique; first sentence is the instruction; then the reason, one example, the limit. Target 150 words or fewer. Split where one item holds two actions (lines 618, 1280, 1270, 74).
15. **Shorten titles over 60 characters** (72 of them) so the titles view scans.
16. **Tool notes (earlier H1, H2, M6)** remain the least trustworthy part: 56% wholly unverified. Not an organization issue, but the largest usefulness gap.

### What not to change

The nine subject chapters as the primary axis, the case-study format, the habits, the checklist's 15 steps, the single self-contained file, and the visual identity.

### Suggested sequence

Items 1–6 in one template session. Items 7–9 next. Then 10–13 (structure), then 14–15 (content pass, split by chapter across agents, one output file each, applied by script). Run `build.py` and `check_citations.py` after each step.

Caveats: the phase tally is a hand sort of titles and is approximate. The substring false matches are inferred from the matching code, not inspected item by item.
