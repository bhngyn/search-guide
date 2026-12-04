# ch3 audit log (Geolocation & maps)

## Kinds of changes

- Split long sentences, and replaced most colons, semicolons and parentheses in running text with full stops.
- Replaced mannered phrasing with plain wording. Examples: "a lead, not a verdict" became "a lead to check". "Harvest" became "collect". "Shrink the search area with reasoning" became "Narrow the search area by reasoning". "is no runway" became "is too short to be a runway". "surprisingly fast" became "fast". "Maps also encode their makers' politics" became a plain statement about borders and labels.
- Reworded bold technique names that were unclear: "Chronolocate from shadows" became "Work out the date and time from shadows". "Recover the camera's heading" became "Work out which way the camera faced". "Geolocation is candidate checking, so enumerate..." became "List the candidate spots, then check each one against every clue". "Read the ground with more than true colour" became "Look at more than true colour". "Get the time from a shadow's length ratio" became "Get the time from the ratio of shadow length to object height".
- Added short definitions at first use: EXIF, photosphere, Pegman, great circle, thematic map, easement, KML, true colour, Sentinel, and crowd-sourced maps (Wikimapia, OpenStreetMap, Waymarking). NDVI was already defined.
- Rewrote the intro in second person ("you") to match the techniques, and split its list of methods into four short sentences.
- Tool notes: kept each bullet in its existing shape (the first eleven are plain, the last six are bold-name form). Only reworded a few terse phrases, such as "multi-source coordinate page" and "Free history depth is limited".

## Checks run

- All links, status chips, bracketed queries, headings, technique count (23) and tool-note count (17) match the source. `check_citations.py` passes.
- Length went from about 1,690 to about 1,960 words outside links. The increase comes from the added definitions and from splitting sentences. No content was cut.

## Unsure

- "45 km mudflow claim can be checked against known ranges": I read "known ranges" as how far mudflows are known to travel. Please confirm.
- "scanning satellite imagery at altitude": I read this as scanning from a high, zoomed-out view.
- "discard impossible spikes" in track files: I read this as points that would need an impossible speed.
- The gloss for Sentinel ("a family of European satellites whose imagery is free") and for Waymarking and Wikimapia ("maps and listings written by volunteers") are small additions for clarity. Remove them if they count as added facts.
- The one new number in the text is "360-degree" in the photosphere definition.
- The tool notes use two formats in the source (plain and bold-name). I did not normalise them.
