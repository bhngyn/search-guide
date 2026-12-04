# ch1 audit log

## Kinds of changes

- Split long sentences in the intro and in most techniques. Replaced colons and semicolons inside sentences with full stops.
- Removed figurative phrasing: "weakest link in its chain of sources", "chains are shorter than they look", "upstream", "relay", "treat a spread of numbers as a lead", "undid the team's working theory".
- Defined terms on first use: exact-phrase search, reading laterally, domain registration, `-site:`, `site:`, reverse image search, EXIF, aggregator account, geolocating, error level analysis, WHOIS and RDAP.
- Reworded seven bold technique names for clarity (techniques 1, 5, 6, 7, 10, 13 and 14; for example "Treat a spread of numbers as a lead" became "When numbers disagree, find out why"). The other nine are unchanged. Count and order are unchanged (16 techniques, 9 tool notes).
- All 41 links kept, in the same order. Status chips, dates and queries unchanged. `check_citations.py` passes.
- Length: about 11% longer than the source (1,583 to 1,753 words). The increase comes from the added definitions.

## Unsure

- **Source defect, "Read laterally" technique.** The source sentence ends "…excluding their own domain with `-site:`,." The stray comma suggests a third item in the list was cut off. I closed the sentence after the `-site:` step and added nothing. Check `lessons.md` for the missing item.
- **"Watch for broken citation scaffolding"** (Check AI output). I could not tell exactly what this means. I wrote "citation markers that are broken". If it means something more specific (leftover placeholder tags, numbered references with no matching source), the sentence should say so.
- **"Validate domains in bulk with a script."** I read this as checking that the domains of the cited links are valid. Reworded on that reading.
- **"reclassification in the series itself"** became "a change in how the data series classifies things". Check this matches the FAA pilot-data case.
- **"the institution that curates the person's words"** became "the institution that keeps the person's writings". This may be too narrow if the source meant speeches or archives in general.
- **SunCalc note.** "a systematic 30-minute offset between the two": I could not tell whether "the two" means SunCalc and Shadowmap, or the tool and the real shadow. I kept "between the two". The cited post's local text did not settle it.
- **"YouTube restreamers"** became "YouTube channels that rebroadcast other people's live feeds". This is my explanation of the term.
