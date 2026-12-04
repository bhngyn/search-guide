# front: audit log

## Kinds of changes

- Split long sentences into one idea each (habits 1, 3, 4, 5, 7, 10, 11; checklist 1, 9, 10).
- Replaced mannered phrasing with plain statements:
  - "Climb from the summary..." → "Go back from the summary..."
  - "Silence usually means a vocabulary mismatch, not an empty record" → says directly that a search finding nothing usually means the words differ.
  - "points to where the real story is" → "shows where the important information is".
  - "before smoothing it over" → "before you explain it away".
  - "is a pivot into records" → "can be looked up in records".
  - "are part of the search path" → "can find what your searches did not".
  - "A negative claim needs a documented search, not 'I couldn't find it'" → two plain sentences.
  - "An unopenable citation counts as missing" → "If you cannot open a citation, treat it as missing."
- Defined terms at first use: provenance, answer box, primary record, term of art, premise, metadata, bearings, operator, EXIF, alt text, transliterations, negative findings.
- Replaced less common words: "period word/language" → "word(s) used at the time"; "corpus" → "collection"; "general web index" → "general web search engines"; "eyeballing" → "judging by eye"; "disconfirming evidence" → "evidence against it"; "cues" → "clues"; "external constraints" → "outside facts that limit the possible place or time"; "shared upstream sources" → "whether your sources share an earlier source"; "anomalies" → "discrepancies" (to match habit 6).
- Reworded some bold leads for clarity (count and order unchanged: 12 habits, 15 steps):
  - Habit 1 "Provenance before belief." → "Check provenance before you believe a claim."
  - Habit 5 "...try to break it." → "...try to disprove it."
  - Habit 6 "Discrepancies are findings." → "Treat discrepancies as findings."
  - Habit 8 "Measure instead of eyeballing." → "Measure instead of judging by eye."
  - Habit 11 "Keep a log, and calibrate." → "Keep a log, and state your confidence."
  - Checklist 9 "Trace upstream:" → "Trace to the source:"
  - Checklist 12 "Treat AI as a lead generator:" → "Treat AI as a source of leads:"
  - Checklist 13 "Hunt for disconfirmation:" → "Look for contrary evidence:"
  - Checklist 15 "Report with calibration:" → "Report your confidence:"
- Intro: "distilled from" → "based on". Title and both `## ` headings unchanged. The source has no links; none added.

## Checks run

- The two patterns `site/src/build.py` uses for this section (lines 78 and 81) match 12 habits and 15 checklist items in the output. I did not run `build.py` itself.
- Nothing in `site/src/` refers to the old lead wording.
- Length: 985 words against 834 in the source (about 18% longer). The increase is the twelve added definitions. Dropping some definitions would bring it back to the source length.

## Unsure

- Two chapter files repeat old lead wording ("Provenance before belief" in `distilled/chapters/verification.md`, "Measure instead of eyeballing" in `distilled/chapters/geolocation.md`). After those pieces are audited, their wording may differ from the front matter.
- Habit 6, "where the real story is": I read this as "where the important information is". It could also mean that the discrepancy itself may be the finding.
- Checklist 11, "external constraints": I read this as known outside facts that limit the possible place or time. The source gives no example, so I added none.
- Habit 12, "part of the search path": I wrote that these people "can find what your searches did not". This is slightly more specific than the source.
- The definitions of answer box, alt text, metadata, EXIF, bearings and transliterations are my wording, not from the source.
