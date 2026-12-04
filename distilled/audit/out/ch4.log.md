# ch4 audit log (Archives & the past)

## Kinds of changes

- Split long sentences, and replaced most colons and semicolons in running text with full stops.
- Replaced mannered phrasing with plain wording. Examples: "before anyone thought it mattered" became "before it seemed important". "Search in the period's words, not yours" became "Search with the words used at the time". "Chase footnotes" became "Follow footnotes". "Go local and go offline" became "Use local and offline sources". "Capture before it vanishes" became "Save a copy before the page disappears". "steers you to" became "leads you to".
- Replaced "Bracket physical change" with "Date a physical change", and added one sentence that says what bracketing means: the change happened between the last source without it and the first source with it.
- Added short definitions at first use: OCR, primary record, masthead, plat, Ngram, WorldCat. "Bad metadata" became "wrong publication dates in the catalogue".
- Made vague references specific. "This shows whether..." became "Together these show whether...". "use the archive to recover" became "step back through the Wayback Machine's snapshots".
- Reordered the European Court of Human Rights sentence so the accusation comes before the answer to it.
- Tool notes: kept each bullet in its existing shape (plain `text (years) [chip]` for the first sixteen, bold-name form for the last three). Reworded a few terse phrases, such as "hit histogram by year" (now "chart of hits by year") and "proximity operator" (now "operator for finding terms near each other").

## Checks run

- All links, status chips, operators (`filetype:pdf`, `AROUND(n)`, `(1918..1920)`), name pairs, headings, technique count (14) and tool-note count (19) match the source. `check_citations.py` passes.
- Length went from about 1,100 to about 1,310 words outside links. The increase comes from the added definitions and from splitting sentences. No content was cut.

## Unsure

- I did not define Serial Set, State Papers, gazetteer, finding aid, finding guides or interlibrary loan. A correct short gloss for each would add facts that are not in the source. Consider adding them from a checked source.
- "Present-day framing can also make the question itself incoherent": I read this as a question asked in modern terms making no sense for the period.
- "Ngram's earliest dates can reflect bad metadata": I read "metadata" as the publication dates recorded for the scanned books.
- "which can date a clipped image": I read this as an image clipped from the page that the listing photographs.
- "NASA Worldview corrected-reflectance plus NOAA smoke/fire KML": I added "imagery" and "files" for grammar. I did not define corrected reflectance or KML here.
- The tool notes use two formats in the source (plain and bold-name). I did not normalise them.
