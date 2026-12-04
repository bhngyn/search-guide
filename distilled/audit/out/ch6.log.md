# ch6 audit log

## Kinds of changes

- Rewrote the intro. Removed "a hypothesis about how the target document was written", "the wall people hit", "the gap between", "close that gap on purpose and then widen it again". Added a one-line definition of operators.
- Split long sentences, and replaced most colons, semicolons and parenthetical asides in prose with full stops.
- Removed figurative phrasing: "Harvest", "opens more locked searches", "pulls a different body of sources", "Lift a boilerplate sentence", "general ranking buries", "English framing hides", "Exclude the flood", "swamps the results", "Don't lead the witness", "echo a biased premise", "all drift", "nugget", "anchors", "when the engine \"helps\"", "wreck", "Hunt", "standing watch", "pay off", "a bug in the query rather than proof of absence".
- Defined terms at first use: operators, term of art, TLD, ccTLD, false cognates, LLM search, OCR, Verbatim, preprint, alert, tenders, scrape.
- Fixed vague references: "It works for two people" → "The operator works for…"; "before you trust a zero" → "Before you trust a search with zero results".
- Reworded four tool notes lightly for grammar. Kept each note's form, chip, chip position and dates. The `before:`/`after:` note still has both chips.

## Bold technique names changed (old → new)

- Harvest the term of art, then re-search with it. → Find the term of art, then search again with it.
- Search every name a place, person or thing has carried. → Search every name a place, person or thing has had.
- Fill-in-the-blank with a quoted phrase plus `*`. → Fill in the blank with a quoted phrase plus `*`.
- Scope to the authoritative or local domain. → Limit the search to the authoritative or local domain.
- Triangulate perspectives by running one query across named outlets. → Compare perspectives by running one query across named outlets.
- Exclude the flood, but sparingly. → Exclude unwanted results, but sparingly.
- Don't lead the witness. → Keep your assumptions out of the first query.
- Force literal matching when the engine "helps". → Force literal matching when the engine changes your query.
- Hunt documents and assets by file and URL. → Find documents and files by file type and URL.
- Constrain by time. → Limit by time.
- Make the query a standing watch. → Turn key queries into alerts.
- When stuck, back off. → When stuck, remove terms.

The other 5 names are unchanged.

## Checks run

- Link list (text and URL, in order) identical to source: 58 links.
- Headings identical. 17 techniques and 14 tool notes, same order. Chip sequence, backtick spans, bracket queries and all numbers match the source.
- `scripts/check_citations.py` passes on the output.

## Unsure, or worth a second look

- Length: about 1,570 → 1,760 words (counting link text), from the added definitions and split sentences.
- "boilerplate sentence" → "a standard sentence from a known document, one that recurs with small changes". This is my reading.
- "assets" → "files" (in the bold name and in "other sites that reuse the same file"). The source may also mean images or other media, which "file" still covers.
- "Latin words on their own mean little" → "Words written entirely in Latin letters mean little". I read "Latin words" as words in the Latin alphabet, not the Latin language.
- "check that the domain is actually `nj.gov` before you trust a zero": I kept `nj.gov` as the example of a state's real domain. The source does not say what the mistaken domain was.
- "Triangulate" → "Compare" loses a little of the sense of using several viewpoints to locate the truth. The body text still says to use several outlets.
- "the first query" in the renamed "Don't lead the witness" technique comes from the body text ("out of the first query").
- Definitions of TLD, ccTLD, false cognates, preprint, alert and tender are general knowledge, not from the source text.
