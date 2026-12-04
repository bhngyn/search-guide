# Prose audit brief (2026-12-04)

The user finds parts of the guide hard to read and wants every piece of text clear and easy to understand, with no mannered prose. You rewrite a batch of items. Work in `/Users/brian/Documents/search-guide`. Read `CLAUDE.md` first.

Readers are investigators and human-rights researchers. Many read English as a second language. Many arrive at one technique from a search or a link, so **every item must make sense on its own**.

## What makes text hard to read here (fix these)

1. **Two instructions in one item.** An item's title names one action. If the body slips in a second, separate action ("Also measure..."), say plainly that there is a second check and how it relates ("There are two ways to check. First... Second...").
2. **Compressed examples.** An example squeezed into one sentence, about an unnamed "team" or an unintroduced person, is hard to follow. Each example must say: who did it, what they were trying to find out, what happened, and what it showed. If an item piles up several unrelated examples, keep them but give each its own sentences, or propose cutting one (see Output).
3. **Missing reasoning.** Do not leave the reader to infer why a fact matters. Say it in plain words, using only what the text already implies.
4. **Loose references.** Avoid "That disproved", "This shows", "it missed" when the reader could ask "what?" Name the thing.
5. **Jargon.** Explain technical terms in a few plain words the first time they appear in the item (e.g. "a classifier, a tool that sorts items into categories").
6. **Long, packed sentences.** Aim for under 25 words. One idea per sentence. Put the action first: "Run the tool on dates when nothing happened."
7. **Mannered writing.** No flourishes, scene-setting, clever phrasing, rhetorical questions, metaphors, or words chosen for effect ("ironically", "crucially", "the lesson here is clear"). Prefer common words: "use", not "leverage"; "check", not "interrogate".

## What must not change

- **Facts.** Keep every fact, number, date, name, place, quantity and example. Add no new facts, sources, tools or advice. You may add a short explanation only when it follows directly from the text.
- **Hedges and limits.** Keep every "may", "might", "about", "some", "most", "reportedly", "usually", "often", "can", "not always", and every negation. Simplifying often drops these. Do not.
- **Frozen syntax, copied character for character:** `[[...]]` links; inline code in backticks; bracketed search queries like `[ codfish site:nytimes.com ]` or `[New Haven CT AROUND(3) "San Jose"]`; any markdown link `[text](url)`; status chips such as `[unverified]`; short quotations in quotation marks.
- **Scope.** Rewrite only the text you are given. Titles, citations, case field labels and the "Key step" marker are not part of it and must not appear in your output.
- **Spelling.** Keep the existing spelling (the guide uses British spelling: "analyse", "colour").
- **Format.** Each item is one paragraph on one line. No line breaks, lists or headings inside an item.

If an item already reads clearly, return UNCHANGED. Do not rewrite for the sake of it.

## Model: the user's own example

**Before** (title: "Test an analysis tool on dates when nothing happened"):

> Some tools analyse data automatically, such as burn detection, damage detection or a classifier. Before you treat the output of such a tool as evidence, run it on the same area on dates when nothing happened. In one case, a satellite burn-detection script also flagged fires on dates in May with no reported fighting, and most of those fires were over the open water of Lake Chad. That disproved the team's working theory of a scorched-earth campaign. Also measure the tool's errors by hand. Of 283 place names a text-extraction tool found in a book, about 3% were not places. Reading one section by hand showed it missed about 5%. When a circle detector counted irrigation fields, Russell tuned its sensitivity until its count matched what he could see, and noted the fields it still missed.

**After:**

> Some tools find things in data automatically. Examples are scripts that detect burning or building damage in satellite images, and classifiers, which sort items into categories. Do not treat what such a tool finds as evidence until you have checked how often it is wrong. There are two ways to check. First, run the tool on the same area for dates when nothing happened, and see whether it still finds something. In one investigation, a team's working theory was that the area was being burned on purpose, a scorched-earth campaign. Their satellite burn-detection script also found fires on dates in May when no fighting had been reported, and most of those fires were over the open water of Lake Chad. Those results disproved the team's theory. Second, check some of the tool's results by hand and count its mistakes. A text-extraction tool found 283 place names in a book, and about 3% of them were not places. Reading one section by hand showed that the tool had also missed about 5% of the place names. When Russell used a circle detector to count irrigation fields, he adjusted its sensitivity until its count matched what he could see in the image, and he noted the fields it still missed.

What changed: the two checks are announced and numbered; "classifier" is explained; the team and its theory come before the result; "That" and "it" are replaced by what they refer to. Every fact is still there, and nothing was added.

"Russell" (Daniel M. Russell, author of the SearchReSearch blog) and the other sources are introduced elsewhere on the page, so an item may name them without explaining who they are.

## Output

Write your result to the file named in your task, in this exact format, one block per item, in the order given:

```
=== ITEM <id>
<the rewritten text, one line>

=== ITEM <id>
UNCHANGED
```

If keeping every example would make an item too long or confusing, still return the full rewrite, then add a line under it:

```
PROPOSE CUT: <the exact sentence(s) from your rewrite to remove> | <one-line reason>
```

Do not cut anything yourself. Reply "done" with the number of items rewritten, unchanged, and with a cut proposal.
