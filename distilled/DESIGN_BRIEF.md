# Design brief: the interactive guide page

Build `site/index.html`, a single self-contained HTML file (inline CSS, JS and SVG; no external requests, no CDNs, and no web fonts unless they are embedded). It is a beautiful, illustrated, interactive teaching page that distills Daniel M. Russell's SearchReSearch blog for **investigators and human-rights researchers**.

Content source: `distilled/lessons.md` (read it fully). It holds core habits, technique chapters with cited techniques, worked cases, dated tool notes and a checklist. Use its content faithfully: keep every citation link, paraphrase only, and add no new factual claims about tools.

**The user's four goals, in priority order where they conflict:** the page must be
1. **Beautiful.** Crafted, cohesive and illustrated, with real typographic care.
2. **Delightful.** Small surprises and satisfying reveals, with motion that feels good and is never gimmicky.
3. **Useful.** An investigator should be able to come back to it mid-case and find the right technique fast.
4. **Legible and easily understood.** Comfortable reading size and line length, strong contrast, plain language, a clear hierarchy, and no clever UI that hides content. A first-time visitor should understand within 10 seconds what the page is and how to use it.
Delight must never cost legibility: if an effect makes text harder to read or find, cut it.

What we want:
- **A distinctive visual identity.** Think field notebook meets detective's case board: hand-drawn-feeling inline SVG illustrations (magnifier, map pins, string-and-pin connections, archive drawers, image-with-crosshair), a considered type pairing using system font stacks, and a restrained palette. It must not look like a generic template.
- **An illustrated hero** with the premise: search as investigation.
- **Core habits** as an interactive visual: cards that flip or expand, or a radial or "case board" layout.
- **Technique chapters** as navigable sections (a sticky chapter rail or tabs), each with a small custom SVG emblem.
- **Worked cases as plain case studies** (changed 2026-12-03 at the user's request; the quiz format was hard to follow). Each case reads top to bottom: the question, the obvious approach, how the search went (numbered steps, one marked as the key step), the answer in its own box, the lesson. Nothing is hidden by default. See `distilled/CASE_STUDY_BRIEF.md`.
- **Dated tool notes** with status chips (still works / changed / gone / unverified).
- **An interactive checklist** with checkboxes (state kept in localStorage) and a print-friendly version.
- **A small search** or filter across techniques, plus filters by chapter and by "durable vs tool-specific".
- **Credit and source links:** a clear attribution that this is a study guide distilled from Dan Russell's SearchReSearch blog (https://searchresearch1.blogspot.com), linking back to each cited post. It is not affiliated with him or Google. Do not imitate his blog's branding.
- **Accessible and responsive:** keyboard-operable reveals (buttons with aria-expanded), sufficient contrast, prefers-reduced-motion respected, and good on mobile.

Quality bar: it should feel like an editorial interactive feature from a top newsroom. Check it in a browser if you can, and fix layout and console errors.
Reply with "done" plus a 3-line summary of the design.
