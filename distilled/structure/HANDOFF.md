# Handoff: structure step (paused 2026-12-04)

Read `CLAUDE.md` first, then `distilled/REVIEW_fable_organization_2026-12-04.md` (the Fable review this work follows; items 10–13 are this step).

## Where things stand

- Live site and `main` are at `15c3363` ("Rewrite the guide's prose for clarity"), pushed and deployed. Working tree is clean apart from this folder.
- Done from the Fable review: step 1 (closed case cards, list search, part order, mobile nav; `f432e82`), step 2 (`[[links]]`, Start by task, checklist/habit/case links; `427e2f3`), and a full prose audit (`15c3363`).
- Guide now: 243 techniques, 149 tool notes, 45 cases, 9 chapters, 15 tasks.
- **Nothing from the structure step has been applied.** `lessons.md`, `build.py`, `template.html` and `art.py` are unchanged.

## The structure step (review items 10–13)

The user approved it. Do it as **two separate changes and commits**: restructure first (no wording changes, provable by script), then merges (wording changes, need reading).

### Change 1: restructure (moves, new chapter, sub-headings)

1. **Plan.** Write `distilled/structure/plan.json`: for each of ten chapters, in order, a list of groups `{name, titles[]}` covering all 243 technique titles exactly once, plus intros. The planner agent was stopped before writing it; its brief is reproduced below. `techniques_now.md` lists every title with its first words.
   - New chapter **"Collecting & preserving"** (id `collecting`, short label "Collecting"), placed after "Archives & the past". It takes the Archives techniques on saving, capturing, hashing, chain of custody, untouched originals, describing saved items, archiving tools, Telegram export, archiving posts and whole sources (currently lines ~656–676), and optionally "To collect at scale…", "Record provenance inside the data itself", "Gather every video of an event…".
   - Archives tool notes to move with them: Wayback extension/Save Page Now, archive.today, CyberChef hashes, Bellingcat Auto Archiver, ArchiveWeb.page, Telegram export, file hashing commands, free video-file tools, NDSA Levels (currently lines ~761, 775, 777–783). The plan should list tool-note moves explicitly.
   - Gather synthetic/manipulated-media techniques (content credentials, deepfakes, AI-image and manipulation detectors) into one group in "Images & video".
   - Move "Estimate deaths from the records they leave when official figures are doubtful." to Sensemaking.
   - Sub-groups: chapters with 20+ techniques get 3–6 groups of 3+ each, short plain names; order techniques in the order a reader would use them.
   - Intros: write one for Collecting & preserving (mention that the Berkeley Protocol treats collection and preservation as their own stages) and revise Archives' intro if it describes material that moved. Follow `distilled/prose/STYLE_BRIEF.md`.
2. **Build support.** `distilled/structure/draft_edit_build.py` is a drafted, **unapplied and untested** edit script for `site/src/build.py`, `art.py` and `template.html`. It adds: the tenth chapter and its emblem (an in-tray with a red arrow); `#### Group` sub-headings inside `### Techniques`; a data-driven "see" line after chapter intros (`CH_SEE`); permission for `collecting` to have no cases of its own (`NO_OWN_CASES`); "Cases that use these techniques" lists derived from each case's *Techniques used*; skipping empty chapter groups in the case picker; a generated chapter count (`<!--@N_CH-->`) for the three hard-coded "nine chapters"; a new cases-intro sentence (the old one promised three cases per chapter); CSS for `.tg` groups; and hiding empty groups during search. Back up the files, run it, then fix what the build reports.
3. **Apply by script.** Write a script that rebuilds each chapter's `### Techniques` (with `#### Name` lines) and `### Tool notes (dated)` from the plan. It must prove:
   - every technique line, tool-note line and case block appears exactly once, byte for byte;
   - case order is unchanged, so `case-NN` numbers hold;
   - the set of technique ids and citation URLs is identical before and after.
   Keep an empty `### Worked cases` heading in the new chapter.
4. **Check.** Count derived cases per chapter first; a widely used technique could make one list very long. Build, run `check_citations.py`, check no broken internal links or duplicate ids, preview desktop and mobile, and check search hides empty groups.
5. Also check `scripts/apply_additions.py` and `scripts/prose_items.py` still parse `lessons.md` with `####` lines.

### Change 2: merge near-duplicates

The review lists ten pairs (its "Near-duplicates" section). Only the AI pair ("Treat AI output as leads, never as findings" / "Use AI output as leads, not findings") has been checked. For each pair: read both bodies; merge only if the instruction is the same, otherwise keep both and cross-link with `[[...]]`. The survivor keeps its title unchanged. Build the merged text from existing sentences (they passed today's meaning review), union the citations by script, run `scripts/apply_prose.py`-style checks against both originals, and read every merged item. A merged item over ~300 words is probably two techniques. Dropping a distinct example is a cut: propose it to the user. Repoint and de-duplicate `[[...]]` links to removed titles (checklist step 10 and case 39 cite both halves of a pair).

### After both changes

- Regenerate `distilled/prose/items.json` (`python3 -I scripts/prose_items.py`). Its ids are line numbers, so **never re-apply the old `distilled/prose/rw_*.txt` files**.
- Update `CLAUDE.md` (chapter count, the new chapter, `####` groups) and `distilled/CHAPTER_BRIEF.md` if relevant.
- Report to the user: pairs merged vs linked, the new chapter's name and position, which technique addresses disappeared, and that the three-cases-per-chapter promise changed. Commit and push only with the user's go-ahead.

## Other open items

- One proposed prose cut, not applied: in "Find the first uploader, not the aggregator", the sentence about comparing film running times (off-topic for that technique). Ask the user.
- Review step 4 (content pass): shorten the ~34 techniques over 200 words and titles over 60 characters. Titles are link keys: renaming one means updating every `[[...]]` that names it.
- Parked from earlier: the Al-Werfalli case (Bellingcat article dated 3 October 2017, in Investigations, not Resources; adding it is the user's call).

## Planner brief (for re-running)

Give an agent: `CLAUDE.md`, the review (sections "Chapter boundaries" and items 10–12), `STYLE_BRIEF.md`, and `techniques_now.md`. Ask it to write `plan.json` in the shape `{"chapters":[{"name","groups":[{"name","titles":[...]}]}], "intros":{...}, "notes":"..."}` under the rules in Change 1, checking by script that all 243 titles appear exactly once. Agents in this project can write files with Write; if refused, they return the content as text.
