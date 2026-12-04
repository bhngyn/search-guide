# ch7 audit log

Checks run: same 38 links and link texts as the source, 16 techniques, 8 tool notes, same status chips in the same order, headings unchanged, `check_citations.py` passes. Word count rose from 1,505 to 1,732 (about 15%), from added definitions and from splitting sentences.

## Kinds of changes

- Split long sentences. Replaced semicolons, colons and parenthetical lists with separate sentences.
- Removed mannered phrasing: "a tip from an anonymous source", "worthless as evidence", "miss the larger story", "a snapshot of a moving system", "literal-minded colleague", "polished nonsense report", "hostile reviewer", "botched", "hunt contradicting evidence".
- Reworded eight bold technique names for clarity: "Grade each cited source" to "Judge the quality of each cited source"; "several systems and tabulate" to "several AI tools and put the answers in a table"; "Probe a tool" to "Test a tool"; "Make the AI argue against itself" to "Ask the AI to argue against its own answer"; "Audit batch output" to "Check batch output"; "like a brief to a literal-minded colleague" to "as a detailed brief"; "Ground the model in documents" to "Give the model documents"; "keep inference for yourself" to "draw the conclusions yourself".
- Defined terms on first use: circular sourcing, LLM, tier, geolocation, named-entity extraction, batch work. Replaced "false-premise question" and "source-grounded tool" with plain descriptions. "Syndicated copy" became "republished copy". "Scholar" became "Google Scholar" in the technique text.
- Tool notes: kept each bullet's layout, date and chip. Only reworded the prose.

## Unsure

- "Rewording a question can flip a yes to a no for the same person." I could not tell whether "person" means the person asking or a person the question is about. I kept the wording close to the source ("change a yes to a no for the same person").
- "ask for raw attributes rather than inferred categories, which you then decide yourself." I read this as: the model lists what it sees, and the researcher assigns the categories. Kept "raw attributes" and "inferred categories" without examples, because the source gives none.
- "miss the larger story" in the intro became "miss the wider context". The source does not say what the larger story is.
- "navigation" (search-engine use) became "to reach a known site". This is the standard meaning, but the source does not spell it out.
- "extraction API" became "extraction service", to avoid defining API. The same note already calls it "that specific service".
- Tool note 6: "alongside Google, Scholar and Semantic Scholar alerts" is unclear about whether the post compares or combines them. I wrote "These work alongside".
