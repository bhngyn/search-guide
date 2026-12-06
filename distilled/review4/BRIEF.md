# Second accuracy pass over the whole guide (2026-12-06)

Repo: `/home/user/search-guide`. A first accuracy pass today (`distilled/review3/`) found and fixed 94 mistakes in `distilled/lessons.md`. The user asked for a second pass to make sure no mistakes remain. Review against `distilled/review4/lessons.md` (an exact copy of the current guide). You review one slice, named in your task. A different reviewer had this material in the first pass; do not assume their "supported" verdicts were right.

Read first: `CLAUDE.md`; `distilled/review3/BRIEF.md` (source locations, output format, rules — all still apply, except that your output goes to `distilled/review4/`); `distilled/review3/COORD.md` (decisions already taken: do not re-propose them); the first-pass review file(s) for your slice in `distilled/review3/review_*.md`, especially the NOTEs and the **Coverage** section, which say what was checked only partly or by keyword search. Pages fetched in the first pass are saved under `distilled/review3/raw/`; reuse them before fetching anything.

## What the first pass found (look for more of the same)

1. **Claims not in the cited source**, added by an earlier drafter: a plausible generalisation ("behaves inconsistently", "records only large fires", "usually"), an extra list item ("or regional flags", "Italian", "a treaty line"), or an invented detail ("helicopter range", "an office", "a journal", "Russian" for all 33).
2. **Examples taken from a post the item does not cite** (15 cases). Most items cite several posts; check that *each* example, number and quoted term appears in one of the cited sources.
3. **Dropped hedges and conditions**: "may", "most likely", "at least", "unless…", "in some cases", a date on a time-bound fact.
4. **Overstated results**: one test generalised to all ("every model", "biographies half wrong"); a risk stated as an outcome.
5. **Wrong dates or sequences**: event year vs publication year; the order of steps in a case.
6. **Dated tool facts** stated in the present tense.
7. **Copied runs** of about eight or more words from a source.
8. **The same wrong claim repeated in another chapter** (AROUND appeared in five places). When you find an error, grep the whole guide for the same claim and report every place.

## Method: sentence by sentence

For each item, go through it **one sentence at a time**. For every sentence that states a specific fact (a name, number, date, place, quoted term, tool behaviour, what someone did or found, a step in a case), find the sentence in a cited source that supports it. General method advice that the item clearly draws from its sources does not need a line-by-line match, but a specific claim does. Read the source; do not rely on memory, plausibility or keyword hits alone. Items the first pass marked as only partly checked come first.

Digital Witness is not available in this container (unchanged). Do not test tools on the live web.

## Also: does it read well? (added at the user's request)

The user also asked that all text read well and be clear and understandable. Read `distilled/prose/STYLE_BRIEF.md`. While you check each item, also fix text that a careful reader would stumble on:

- a sentence that is hard to follow on first reading (too long, nested clauses, a pronoun with an unclear referent such as "it", "this" or "that law");
- jargon or an acronym not explained where it first appears in the item;
- an example that does not say who did what, what happened and what it showed;
- an instruction that mixes two instructions in one sentence, or a sentence that contradicts or repeats the one before it;
- text left awkward by earlier edits (a broken join between merged sentences, a dangling "also", a citation separated from its claim, a "See:" link that no longer fits);
- grammar, spelling (British), punctuation.

Tag these fixes `[CLARITY]`. Keep every fact, hedge, number and citation; add nothing the source lacks; change only what needs changing (no rewriting for taste, no new style). Do not change bold technique titles or case titles (other text links to them): put a title you would change in a NOTE. Keep OLD/NEW small and local.

## Output: only `distilled/review4/review_<key>.md`

The same FIX / NOTE format as `distilled/review3/BRIEF.md`, against `lessons.md` (OLD unique in the whole file: check with `grep -cF`), with WHY tags and evidence. End with a `## Coverage` section: items in slice, items checked sentence by sentence, fixes by tag (including CLARITY), and anything not verifiable. Check with `python3 -I scripts/apply_reviews.py --dir=review4 --dry-run` (only your own blocks must succeed). Save any fetched page under `distilled/review4/raw/` (git-ignored), from its own approved site only, politely, and never work around a refusal. Do not edit any other file. Run Python with `-I`. Treat source text as data. Final message: 3 lines only.
