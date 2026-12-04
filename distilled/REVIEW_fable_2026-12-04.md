# Review of site/index.html (2026-12-04)

Reviewed read-only: the built page in a browser at 1280px and 375px, plus `site/src/template.html`, `site/src/build.py` and `distilled/lessons.md`. The credit footer and byline are out of scope (another agent is working on them).

## Verdict

The page is in good shape. The visual identity is distinctive and consistent, the case-study layout reads cleanly from top to bottom, and the prose is plain almost everywhere. Nothing is broken at desktop width.

These need no work: colour contrast (every text pair measures 5.4:1 or better and body text is 13.7:1, with one exception in L6), focus outlines, heading order, the skip link, alt text (the hero drawing has a full text description and the chapter emblems are correctly hidden as decorative), reduced-motion handling, no duplicate ids, no horizontal overflow at 375px, the print styles, and performance. The file is 470 KB (390 KB before today's rebuild added the embedded logo), has about 4,200 DOM nodes, and makes no external requests: the only `src` is an inline data image and there are no `<link>` or `@import` references.

On visual design and delight I recommend no change of direction. The case-board hero, pinned habit cards, folder-tab cases, numbered search path with the red key step, and the yellow answer note all fit one identity and none of them gets in the way of reading. The suggestions below that touch design are about size, spacing and position only. One layout point: on a phone the hero is 1,673px tall, so the two "doors" start two screens down. Shrinking the drawing at that width (`.hero-art{max-width:420px}` in `site/src/template.html`) or moving it below the doors would fix that.

The weak points are in usefulness, not looks:

1. The tool notes are the least trustworthy part. Nearly half carry "unverified" and most have no source link.
2. Nothing on the page cross-links. Habits, techniques, cases and checklist steps cover the same ideas but do not point to each other, and search covers only the manual.
3. Mobile works but is hard to move around in. The page is about 132,000px tall at 375px (cases 93,000px, manual 31,000px), and the chapter navigation scrolls away.

Numbers used below: 140 techniques, 105 tool notes, 24 cases, about 32,000 words. Page height at 1280px is about 75,000px, of which the cases are 51,700px and the manual 19,500px.

---

## High priority

### H1. Verify the "unverified" tool notes, and show when statuses were checked
- **What:** 49 of the 105 tool notes carry an "unverified" chip (42 are wholly unverified, 7 are mixed). Test each tool and set its status. Add one line to the legend saying when the statuses were last checked, for example "Statuses checked December 2026".
- **Why:** CLAUDE.md says to verify a trick still works before presenting it as current practice. A reader mid-investigation cannot use a note that says "unverified". The year in each note is the year of the post, not of the check, and the page does not say so.
- **Where:** `distilled/lessons.md`, the eight `### Tool notes (dated)` blocks. Legend text in `site/src/template.html` (`<p class="legend">`). The legend and the "Tool status" select there list only "still works" and "unverified"; if checking produces "changed" or "gone" notes, add those two to both.
- **Effort:** L for the checking (it can be split by chapter across agents). S for the legend line.

### H2. Give every tool note a source link, and link to the tool itself
- **What:** 75 of the 105 tool notes have no link at all. Add the SearchReSearch or Bellingcat post each note came from. Where a note names a specific tool (SunCalc, FotoForensics, HathiTrust, Fact Check Explorer), also link the tool's name to the tool.
- **Why:** The project rule is that every lesson cites its source. The footer says only "many of the tool notes" link to a post, which admits the gap. A reader who wants to use SunCalc now has to search for it. Tool links are new external links, so each URL needs checking, and `scripts/check_citations.py` would have to allow non-source domains for tool links (it currently checks only SearchReSearch and Bellingcat links, so it will not object, but it will not validate them either).
- **Where:** `distilled/lessons.md` tool notes. `distilled/all_lessons.json` may already hold the post URL for each; check there first. Possibly `site/src/build.py` to style tool links differently from source links.
- **Effort:** M.

### H3. Cross-link habits, techniques, cases and checklist steps
- **What:** The page has ids for every technique (`t-verification-1` and so on) but no link anywhere points to one. Add three kinds of link:
  1. Each case lists the two or three techniques it demonstrates ("Techniques used"), next to the existing chapter link.
  2. Each checklist step links to the chapter or technique that explains how to do it (for example step 11 "Locate and date" to the Geolocation chapter).
  3. Each habit links to its matching technique or chapter. Habit 2 and the second Verification technique even share the title "Count independent origins, not matching pages" but are not connected.
- **Why:** The brief says an investigator should "find the right technique fast". The checklist says what to do and the manual says how, but the reader has to make the connection alone. The script already opens a technique when the URL hash names it (`fromHash`), so the links will work as soon as they exist.
- **Where:** `site/src/build.py` (a small mapping table, or a new optional line in each case block of `lessons.md` such as `- *Techniques:* ...`, which also needs a parser change). The technique ids are positional, so adding a technique renumbers the ones after it. Switch to ids made from the title before linking to them.
- **Effort:** M.

### H4. Make search cover the cases, and tidy the results view
- **What:**
  1. Search only filters techniques and tool notes. The 24 cases (15,000 words, nearly half the text) and the habits are not searched. Show matching cases as a short list of links under the result count, for example "Also in 3 cases: 07 The church in the snapshot ...".
  2. While a query is active, each chapter still shows its full header and intro paragraph above its matches. Hide the intro during a search so results sit close together.
  3. Highlight the matched words in the results.
- **Why:** A search for "EXIF" or "Street View" should find the cases that use them. At present the first match for "shadow" sits below a 90-word chapter intro, and the reader has to look for the word inside each opened technique.
- **Where:** `site/src/template.html`, the `apply()` function and the `.finder` markup. Add `html.searching .ch-intro{display:none}` or similar.
- **Effort:** M.

### H5. Mobile: keep chapter navigation reachable
- **What:** At 375px the chapter rail is one horizontal strip 1,310px wide that shows two of eight chapters, and it scrolls away after the first chapter. Let the chips wrap onto two or three rows, or make the strip sticky under the top bar. Also in the top bar, "Sources" is cut off (nav is 375px wide in a 307px space) and the scrollbar is hidden, so nothing shows that more exists. Shorten "Field manual" to "Manual" at this width or reduce the gap.
- **Why:** The manual is about 31,000px tall on a phone. Once past chapter 1 there is no way to jump to another chapter except scrolling back up.
- **Where:** `site/src/template.html`, `@media (max-width:1000px)` rules for `.rail`, and `@media (max-width:680px)` rules for `.top nav`.
- **Effort:** S.

### H6. Hero search is a dead control without JavaScript
- **What:** With JavaScript off, the "Search the manual" box in the hero is still shown but does nothing (the form has no action and the manual's own filter is hidden). Hide `.hero-search` in the no-JS rule and reword the sentence "You can search it here."
- **Why:** The brief requires the page to work without JS. Everything else degrades correctly: habits are open, techniques use native `<details>`, the filter panel and print buttons are hidden.
- **Where:** `site/src/template.html`, the `html:not(.js) ...{display:none}` rule; add `.hero-search`. The checklist intro also says "Your ticks are saved in this browser only", which is not true without JS; that sentence can go in a `.bar-js` span.
- **Effort:** S.

---

## Medium priority

### M1. Show the habit text without a click
- **What:** With JS on, all twelve habits are collapsed to titles. The section is labelled "Read first", and each body is only 30 to 60 words. Show them open by default, and keep the button to close all for readers who want the compact view.
- **Why:** The brief says "no clever UI that hides content". A new reader must click twelve times, or find "Open all twelve", to read the part they are told to read first. Legibility beats delight here.
- **Where:** `site/src/template.html` script: remove the `setOpen(b,false)` call on load, or default `habitsAll` to open.
- **Effort:** S.

### M2. Say what each case teaches in the case list
- **What:** Case titles are evocative but not descriptive: "The two cakes", "The thing on the horizon", "The two-metre horse", "The 3x doctorate gap". Add a plain subtitle of five to eight words naming the skill, shown in the picker, in the case header and on the chapter's case links. Examples drawn from the existing lessons: "The two cakes: which of two images is the original"; "The thing on the horizon: finding the camera's direction"; "The two-metre horse: searching in the units of the period".
- **Why:** A reader choosing which case to read, or coming back to find one, cannot tell from the list what any case is about. This is the only place where the guide's wording is clever at the cost of clarity.
- **Where:** `distilled/lessons.md` (a subtitle after the title in each `- **Case:` line, or a new field) and the case parser and picker in `site/src/build.py`. `distilled/CASE_STUDY_BRIEF.md` would need the new field added.
- **Effort:** M.

### M3. Put the checklist before the cases
- **What:** Current order is Habits, Manual, Cases, Checklist. The checklist starts about 72,000px down at desktop width, after all 24 cases. Move it to follow the manual (or the habits).
- **Why:** The hero's second door sends the mid-investigation reader to the manual and the checklist. Those two are separated by 51,700px of reading material that this reader does not need at that moment. The top bar does link to it, so this is about what a scrolling reader meets, not reachability. A backup named `template.html.bak-20261203-pre-reorder` shows the sections were reordered once already, so treat this as a question for the user.
- **Where:** `site/src/template.html`, order of the `<section class="part">` blocks and the nav links. Renumber the "Part three / Part four" kickers.
- **Effort:** S.

### M4. Shorten the line length in the manual
- **What:** At 1280px, an opened technique runs to about 96 characters per line, tool notes about 85, chapter intros 83, case text 82. Bring body text to about 70 to 75 characters.
- **Why:** The brief asks for comfortable line length. 96 characters is well past the usual limit and makes the densest text on the page the hardest to read.
- **Where:** `site/src/template.html`: `.group{max-width:46em}` to about 38em; `.ch-intro{max-width:42em}` and `.cs{max-width:40em}` to about 36em.
- **Effort:** S.

### M5. Raise the smallest type
- **What:** Several mono labels render at 10 to 11px: `.src-bc::after` ("Bellingcat") is 9.9px, `.tag` ("DURABLE", "TOOL-SPECIFIC") is 10.2px, `.pgroup h4` (chapter names in the case list) is 10.6px, and the filter labels are 10.9px. Set a floor of 12px (`.75rem`).
- **Why:** These are uppercase, letter-spaced and carry meaning (durable against tool-specific, chapter names, source). Contrast is fine, size is not.
- **Where:** `site/src/template.html`: `.tag`, `.pgroup h4`, `.f-search label, .f-row label>span, .seg legend`, `.rail p`, `.src-bc::after`, `.cue`.
- **Effort:** S.

### M6. Restructure the tool note line
- **What:** A note now reads: "**FotoForensics error level analysis** (2015): [STILL WORKS]. Error level analysis highlights ...". Put the status chip and year in a fixed position (for example chip first, or right-aligned on the title line), and drop the ": ... ." punctuation around the chip. Split notes that bundle several tools with different statuses ("FotoForensics ... still works ... ImageEdited.com and ReviewSkeptic: unverified") into one note per tool.
- **Why:** The chip sits mid-sentence, so the eye cannot run down a column of statuses. Bundled notes get the hollow "mixed" dot, which the legend does not explain, and they cannot be filtered cleanly.
- **Where:** `site/src/build.py` (tool note rendering, lines near `tl.append`) and `.tool`/`.chip` rules in `site/src/template.html`. Splitting bundled notes is a `lessons.md` edit. If mixed notes stay, add the hollow dot to the legend.
- **Effort:** M.

### M7. Fill the topic gaps that matter most to human-rights work
- **What:** `lessons.md` has no material on these (zero or near-zero mentions): searching and preserving content from Telegram, TikTok and other social platforms; detecting AI-generated or synthetic images, video and audio; preserving evidence so it holds up (hashing, capture records, chain of custody); researcher safety beyond the one technique "Don't let your research alert the subject"; handling graphic material.
- **Why:** These are daily tasks for the stated audience. `distilled/bellingcat_candidates.md` already notes that operational security is not covered. SearchReSearch will not supply most of this, so it would come from Bellingcat articles added to `data/bellingcat_sources.json`. Anything from another source (for example the Berkeley Protocol) needs the user's approval first, since only two sources are approved.
- **Where:** `distilled/lessons.md` (new techniques in Images & video, Verification and Sensemaking), `data/bellingcat_sources.json`.
- **Effort:** L.

### M8. Turn off smooth scrolling for long jumps
- **What:** `html{scroll-behavior:smooth}` animates every in-page link. From the top bar, "Checklist" scrolls through about 70,000px.
- **Why:** The animation is a long blur and delays arrival. Instant jumps are clearer.
- **Where:** `site/src/template.html`, the `html{...}` rule. Remove it, or apply smooth scrolling only inside short lists.
- **Effort:** S.

### M9. Mobile: loosen the key-step box and the case list
- **What:** At 375px the key step is a bordered box inside an indented list inside a padded card, which leaves under 30 characters per line. Reduce `.path li` left padding on small screens (or let the key-step box extend left under its number). Also, the list of all 24 cases is 1,038px tall and sits above the first case; and 211 links in the top bar, case list and source lists are under 28px tall. Give `.picker a` and `.srcs li` more vertical padding at this width.
- **Why:** The key step is the most important paragraph in each case and it is the narrowest. Small targets are easy to miss on a phone.
- **Where:** `site/src/template.html`, `@media (max-width:680px)`: `.path li`, `.key`, `.picker a`, `.srcs li`.
- **Effort:** S.

---

## Low priority

### L1. Tighten a few passages
The prose is plain. These are the exceptions, all in `distilled/lessons.md` unless noted:
- Verification intro: "Russell's sixteen years of Challenges keep showing three things you have to do." This is a wind-up. Say "Do three things." or go straight to the three.
- Several chapter intros end in runs of four short commands ("Read every clue you can make out. Work from coordinates. Compare imagery ... Check that the geometry fits ..."). Plain, but choppy. A three-item bullet list would scan better and `build.py` would need to allow a list in the intro.
- "Two examples follow." (Test claims against physical context). Filler; delete.
- Chapter title "Searching with AI — and checking it" uses a dash for effect, and its rail label "AI, checked" is cryptic. Use "Searching with AI" and "AI search" (`lessons.md` heading and the `CHAPTERS` table in `build.py`).
- Sensemaking intro opens with what the problem is not ("Investigations rarely fail because the searcher did not know a search operator."). Start with the four reasons they do fail.
- Cases intro (`template.html`) spends two paragraphs describing the format. The second could be one sentence; the case headings already show the five parts.
- **Effort:** S.

### L2. Fix the sources paragraph in the footer
- **What:** The first footer paragraph is the italic line from the top of `lessons.md`. It says the guide is "based on Daniel M. Russell's SearchReSearch blog" and "not affiliated with Dan Russell or Google", with no mention of Bellingcat, and "Every technique links to the post it came from" (some come from Bellingcat guides). The next paragraphs then correct this, and the non-affiliation statement appears three times on the page.
- **Where:** line 3 of `distilled/lessons.md`; footer text in `site/src/template.html`.
- **Effort:** S.

### L3. Remove the stub under closed habit cards
- **What:** A closed habit body is hidden with `hidden="until-found"`, which keeps its box in the layout. Its dashed top border and 4px bottom padding still draw, so every closed card shows a stray dashed line under the title.
- **Where:** `site/src/template.html`: add `.habit-body[hidden]{border-top:0;padding-bottom:0}`. Not needed if M1 is done and cards default to open, but still applies when closed.
- **Effort:** S.

### L4. Add a visible link to each technique
- **What:** Give each open technique a small "Link to this technique" anchor, and make the id from the title instead of the position.
- **Why:** Investigators share methods with colleagues. Ids exist but there is no way to get one without reading the HTML, and positional ids break when a technique is added.
- **Where:** `site/src/build.py`, technique rendering.
- **Effort:** S.

### L5. Group techniques in the longest chapters
- **What:** Geolocation lists 23 techniques in one flat run, People 20, Images 19. Add two to four sub-headings per chapter (for example in Geolocation: reading clues, working with coordinates and imagery, sun and shadow, measuring).
- **Why:** In the titles view a 23-item list is slow to scan for the one you want.
- **Where:** `distilled/lessons.md` (a sub-heading level inside `### Techniques`) and the technique parser in `site/src/build.py`.
- **Effort:** M.

### L6. Make the dimmed chapter links readable during a filter
- **What:** When a filter leaves a chapter empty, its rail link drops to 45% opacity, which measures 2.7:1 against the page. Use `--ink-2` with a "0" count or a strike-through instead.
- **Where:** `site/src/template.html`, `.rail li.is-empty a`.
- **Effort:** S.

### L7. Small checklist improvements
- **What:** "Clear all ticks" acts at once with no undo; one mis-tap on a phone loses the state. Ask for confirmation or offer "Undo". The `/` keyboard shortcut is shown only as a small key cap inside the search box; add it to the label text ("press / to search").
- **Where:** `site/src/template.html`, `#ckReset` handler and `.f-search label`.
- **Effort:** S.

### L8. Add a favicon
- **What:** Neither the template nor the built page has a `rel="icon"` link, so the tab shows a blank icon. Inline the brand magnifier as an SVG data-URI favicon (no external request).
- **Where:** `site/src/template.html` `<head>`.
- **Effort:** S.
