# Verify: Digital Witness ch. 10 (Farfour, satellite imagery), slug dw_10

Read: all of ch. 10, dw.txt lines 10215–10842 (PDF pp. 397–423). Every page cited in `techniques_dw_10_new.txt` was checked with `pdftotext -f N -l N` on the PDF.

## Existing drafts

There is no `techniques_dw_10.txt`, and no existing draft in any slice cites ch. 10, so there are no earlier page citations to verify.

## Pages cited in techniques_dw_10_new.txt

| PDF p. | Claim | Status |
|---|---|---|
| 398 | Spatial, spectral and temporal resolution defined; court evidence needs high resolution | OK |
| 403 | Imagery analysis can be replicated by others; interpretation can carry bias | OK |
| 405 | Near infrared is the main non-visible band used | OK |
| 406 | NIR sees through some smoke; man-made objects, vehicles under trees, tarpaulins stand out; NDVI and Gaza tank routes (Amnesty, Forensic Architecture) | OK |
| 407 | Frequent revisits narrow the date, possibly to when certain actors were present | OK |
| 410 | Eastern Aleppo: more than 110 damaged locations, 18 Sep to 1 Oct 2016 | OK |
| 412 | Nokwane, Eswatini: historical imagery used to corroborate testimony that homes stood there | OK |
| 413 | More than 200 structures missing 2002–2017; biotechnology park built | OK |
| 415 | Cameroon: cloud, few clear sharp images; 3 m Planet NIR showed active fires; another sensor detected hotspots the same day; corroborated testimony; radar mentioned | OK |
| 418 | Rakhine: cloud; hotspot detections first clue; gaps in cloud day by day confirmed villages | OK |
| 421 | Planet chose revisit over sharpness; ICEYE radar small satellites see through most cloud | OK |
| 422 | Table 10.1 (coverage viewer, order tools, prices); HHI interpretation guides | OK |

Case facts are taken from the body text only. The figure captions in this ebook appear displaced (for example the Aleppo section carries coordinates near 41.8°N 129.7°E, and a Cameroon caption gives 21 January where the text says 18 January), so no caption is cited.

## lessons.md lines extended

- Line 433, "Look at more than true colour, then confirm." (Geolocation & maps)
- Line 558, "Date a physical change with dated imagery and maps." (Archives & the past)

The Al Jazeera handbook's satellite chapter (pp. 40–51) is still unread and may touch the same lines. Line 399 ("Use historical and dated imagery…") was left alone because `techniques_dw_08-10.txt` already extends it.

## Skipped candidates

- **Imagery cannot prove an abuse alone; it checks testimony and memory (p. 403).** Duplicate of the drafted "Treat online material as one piece of the puzzle." in `techniques_dw_parts_I_IV.txt`. Only the replicable-method point was used, as one sentence in the new technique.
- **Access to closed areas such as North Korea, Rakhine, Jebel Marra (p. 403).** Background, not a method; the Rakhine example is used for cloud.
- **History of satellites: Landsat, SPOT, Ikonos, 31 cm licence, Planet fleet size (pp. 399–400, 404).** History and 2019 numbers that date fast. The US resolution limit and the Al-Mahdi mention are not method.
- **Applications: deforestation, Niger Delta oil spills, crops, minerals, OpenStreetMap after the Nepal quake (pp. 401–403).** General uses, no search method. Oil-spill NIR is covered by the line 433 extension.
- **Long-running abuses and monitoring sensitive areas such as Jebel Marra for troop build-ups (p. 407).** A monitoring idea, not a technique with steps; partly covered by the revisit point in the new technique.
- **Mass-grave detection (p. 406).** The author says it is not yet common practice.
- **Mozambique flood and mining sand deposits (p. 409).** Another before/after example; the line 558 extension already has two.
- **Section 5 new advances: machine learning, Orbital Insight, Descartes Labs, Skynet, Australian space agency (p. 421).** 2019 forecasts and companies. Checking automated analysis is already covered by "Test an analysis tool on dates when nothing happened."
- **Table 10.1 rows:** Terraserver (banned list); Google Earth Pro historical imagery, Sentinel Hub and fire data (already in tool notes); Bird.i (limited coverage in 2019, likely gone); QGIS (general software, no technique here). Prices and the coverage viewer are folded into one [unverified] tool note. DigitalGlobe is named as Maxar.
- **NDVI formula (p. 406).** Left out: the draft format forbids brackets and asterisks in bodies, and the existing line already defines NDVI.
- **Citing imagery by provider, date and coordinates.** The chapter's figures carry such captions, but the chapter never gives it as advice and the captions are displaced in this copy, so it was not drafted as the author's guidance.
- **No CASE file.** The five case studies (pp. 408–420) report results, not a search process.
