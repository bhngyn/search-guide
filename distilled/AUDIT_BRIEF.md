# Brief: plain-language audit of the guide's text

You are editing part of a study guide for investigators and human-rights researchers. The guide distills search methods from Daniel M. Russell's SearchReSearch blog, plus some methods from Bellingcat guides. The user finds parts of it hard to understand. Your job is to make the text clear and easy to follow.

## The user's rule (verbatim intent)

Write clearly, succinctly and to the point. No mannered prose: no flourishes, scene-setting, clever phrasing or rhetorical questions for effect. Use straightforward, clear language.

## What to fix

- Mannered or "writerly" phrasing: metaphors, aphorisms, slogans, dramatic contrasts ("not X but Y" for effect), stacked abstractions, phrases like "the real story", "climb from", "pivot into".
- Long sentences. Split them. One idea per sentence. Prefer full stops over semicolons, colons and dashes.
- Jargon that is not explained. Define a term the first time it appears in your piece, in a few plain words (for example EXIF, WHOIS, OCR, term of art, primary source). Keep standard terms; just explain them.
- Vague references: "this", "the post", "one case" with no antecedent. Say what is meant.
- Abstract nouns where a verb would do ("corroboration of" → "check that").
- Lists of items crammed into one sentence when a short list would read better. Keep the existing markdown forms, though (see below).

## What to keep exactly

- **Every fact, number, date, example and link.** Do not drop or add facts. Do not change a URL or link text's meaning. Every `[text](url)` in the source must still be in your output (the citation checker fails otherwise). You may reword link text only if needed for grammar; keep the title recognizable.
- **The markdown structure**, because a build script parses it:
  - `## ` chapter headings: keep the text exactly.
  - `### Techniques` and `### Tool notes (dated)` headings: keep exactly.
  - Each technique is a paragraph starting with a **bold technique name.** followed by the text. Keep one paragraph per technique, the same number of techniques, in the same order. You may reword the bold name if it is unclear, but keep it short.
  - Tool notes: `- **Name** (year): [status]. Text.` Keep the status chips (`[still works]`, `[changed]`, `[gone]`, `[unverified]`) exactly, and the dates.
  - Search queries are written in square brackets like `[parrotfish sand]` or in backticks. Keep them exactly.
  - Habits and checklist: numbered lists with a bold lead. Keep the count and order.
- Length: aim for about the same length or shorter. Do not pad. Do not cut content to save words.
- Copyright: the guide paraphrases. Do not add quotations.

## Output

Write two files with the Write tool (do not return the text in your reply):

1. `distilled/audit/out/<piece>.md`: the full edited piece, same structure as the source.
2. `distilled/audit/out/<piece>.log.md`: a short list of the kinds of changes you made, plus anything you were unsure about (for example a sentence whose meaning you could not tell).

Then reply only "done <piece>".

Do not edit any other file. In particular, do not touch `distilled/lessons.md`, `site/` or `data/`.
