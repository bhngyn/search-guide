# ch5 audit log

## Kinds of changes

- Split long sentences, and replaced most colons, semicolons and dashes in prose with full stops. The intro's opening list of questions is now a plain statement with examples.
- Removed figurative phrasing: "really behind", "Again and again, the decisive step", "keys into official inventories", "Keep climbing the parent chain", "aliases hide biographies", "what gets dropped is revealing", "a point of pressure", "read meaning into a flight", "rich on everyday life".
- Defined terms at first use, in a few words: registries, procurement files, CSV export, county assessor, GIS, LLC, front group, library authority files, OCR, term of art, assignee, microfilm, analytics/advertising ID, Wayback Machine, EDGAR/SEC, call sign, SPARQL, API, ADS-B.
- Fixed a vague reference: "the camera question" now says "the 2014 challenge about what a set of cameras did", taken from the cited post's title.
- Reworded tool notes lightly for grammar. Kept each note's form (bold or not), chip, chip position and dates.

## Bold technique names changed (old → new)

- Trace land and property through the assessor, then trace the owner's owner. → Trace land and property through the assessor, then find who owns the owner.
- Unmask the backer of a site or group. → Find out who backs a site or group.
- Mine the paperwork that projects are required to file. → Read the paperwork that projects are required to file.
- Expand names before searching: formal forms, aliases, scripts and OCR errors. → Before searching a name, list its variants: formal forms, aliases, scripts and OCR errors.
- Separate a person from their namesakes. → Separate a person from other people with the same name.
- Ask who would be obliged to keep the record, then search for that office. → Ask which office is required to keep the record, then search for that office.
- Get library cards and use librarians. → Get library cards and ask librarians for help.
- Search ad libraries for who pays to reach whom. → Search ad libraries to see who pays for ads and who they target.
- On censored internets, search domestic platforms and archive at once. → Where the internet is censored, search domestic platforms and archive at once.

The other 11 names are unchanged.

## Checks run

- Link list (text and URL, in order) identical to source: 61 links.
- Headings identical. 20 techniques and 11 tool notes, same order. Chip sequence, backtick spans, bracket queries and all numbers match the source.
- `scripts/check_citations.py` passes on the output.

## Unsure, or worth a second look

- Length: the piece grew from about 1,810 to 2,200 words (counting link text). The growth is the added definitions and split sentences. No content was added beyond definitions. If this is too long, the definitions of CSV, LLC, microfilm and API are the easiest to drop.
- "map identify tool" and "block map": kept as written and not defined. I was not sure enough of the intended meaning to explain them without adding facts.
- "Sanborn maps": kept undefined, since explaining them (fire-insurance maps) would add a fact the source does not state.
- "aliases hide biographies" → "A biography may be filed under an alias." This is my reading of the source.
- "a point of pressure" → "you can also report the site to it." This is more specific than the source. Revert to "the processor is a lead and a place to apply pressure" if that is closer to the intent.
- "Patents date an idea" → "A patent tells you when an idea was recorded."
- "inventories (every quarry in a county)" → "A planning inventory might list every quarry in a county."
- Definitions of ADS-B, call sign, EDGAR/SEC, SPARQL and the tracking ID are general knowledge, not from the source text. Check them if strict "no added facts" applies to definitions too.
