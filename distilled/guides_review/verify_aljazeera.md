# Al Jazeera handbook: page check and skipped items (2026-12-04)

Every page below was checked with `pdftotext -f N -l N` on `guides/Open Source Investigation Handbook.pdf`. Page numbers are PDF pages.

## Existing drafts (`techniques_aljazeera.txt`)

| Draft | Pages cited | Verdict |
|---|---|---|
| NEW: Identify a ship by its IMO number, then follow its AIS track | 24, 25, 26 | OK. AIS and trackers p. 24; IMO/MMSI, map search, crew via LinkedIn p. 25; Global Fishing Watch, VMS, transponders switched off p. 26. |
| NEW: When you cannot visit a port, rebuild its traffic … | 38, 39 | OK. Facebook lists, deletion after June 2020, dorking, berths 18–19, satellite check, bills of lading/customs p. 38; minister's visit photos, worker selfie, Romania and Ukraine p. 39. |
| EXT: Track aircraft by serial number and registration … | 26, 27, 28 | OK. Hex code p. 26; ownership registries, Isle of Man/ICIJ p. 27; transponder on, ADS-B Exchange not filtering anonymity requests p. 28. |
| EXT: Read company filings, not just the summary | 36, 37 | OK. OpenCorporates director search and OCCRP Investigative Dashboard p. 36; ICIJ Offshore Leaks and ResourceContracts p. 37. |
| TOOL NOTE: Ship and flight trackers named in the handbook | 28 | WRONG (incomplete) -> should cite pp. 24, 26, 27, 28, 29. MarineTraffic/VesselFinder/FleetMon p. 24; Inmarsat Ships Directory and Global Fishing Watch p. 26; AeroTransport, CH Aviation, Airframes, RZJets p. 27; plane trackers p. 28; C4ADS Icarus Flights p. 29. |

## Partial file (`PARTIAL_aljazeera_new.txt`): all blocks kept

All OLD lines match `distilled/lessons.md` byte for byte, both `after:` targets exist, and the file ended on a complete block.

| Block | Pages | Verdict |
|---|---|---|
| NEW: Place photos in a 3D model of the scene … (Mariupol theatre) | 34, 35 | OK |
| NEW: Read a weapon's markings, then trace it through arms-trade records | 30, 31, 32, 46 | OK (classes p. 30; markings, calibre, serial p. 31; databases p. 32; Libya p. 46) |
| EXT: Check a satellite image's claimed date against dated imagery | 41 | OK |
| EXT: Search the map for combinations of features (Xinjiang tiers) | 45 | OK |
| EXT: Collect only what the question needs (GDPR/CCPA, encryption) | 15, 20 | OK |
| TOOL NOTE: Satellite imagery sources | 40, 44 | OK. The Copernicus Browser remark is not from the handbook; it is flagged inside the unverified note. |
| TOOL NOTE: Arms databases | 32 | OK |

## Added in this pass (`techniques_aljazeera_new.txt`)

- NEW: Tag every verified item from one shared list (Sudanese Archive), Sensemaking & the research process, pp. 21, 22, 23. Gap confirmed: no technique on shared tagging or coding of an incident dataset.
- EXT: Treat an AI-image detector as weak on compressed images (WITNESS box: unknown generation method, the Myanmar case, glitches fade), pp. 17, 18.

## Candidates skipped, and why

- p. 14, contact the target or stay distant: generic, and "Don't let your research alert the subject" already covers it (also extended in `techniques_dw_I_IV_b_new.txt`).
- p. 14, search tips (who posted, when, where; reverse image search; WeVerify): already covered in Verification & provenance.
- p. 16, three phases of verification (source, content, relevance): covered by the existing verification chapter. Low value.
- p. 15, encryption and GDPR/CCPA: done in the partial file (the "Collect only what the question needs" extension).
- p. 15/21, archiving standard (Bellingcat, GLAN, Syrian Archive): covered by the preservation techniques. The Sudanese Archive's broken-links detail is used in the new tagging technique.
- p. 17, geolocation basics and SunCalc: already in the guide (SunCalc tool note, shadow case).
- p. 17, publish your process for transparency: covered by "Expect real footage to be called fake, and show your working" and the reporting techniques.
- pp. 18–19, C2PA provenance metadata may expose people who cannot attribute their footage: close to WITNESS's point already in "Read content credentials as a file's history, not as proof", which is also extended in another draft. Not added again.
- p. 20, VPN: covered by "Hide your connection, and know what that does not hide".
- p. 20, six secondary-trauma practices (Safer Viewing study, 2020): the trauma techniques already cover limiting exposure, boundaries and learning from colleagues, and are extended by the dw_11-13 drafts.
- pp. 6–8, 10–12 (introduction, chapter 1 and its myths/tips): general framing, nothing actionable that the guide lacks. The three opening questions on p. 11 are covered by "Define the question before you search".
- p. 13, South Sudan random phone survey: social-science survey method, not search. Out of scope.
- p. 28, anyone can host an ADS-B receiver: minor; not useful to investigators.
- p. 41, five steps for reading a satellite image (scale, patterns, north, shadows, local knowledge): generic and covered by existing imagery techniques and `techniques_dw_10_new.txt` ("Choose satellite imagery for what you need to see and when").
- p. 42–43 Beirut before/after, p. 44 Smoke Screen, p. 47 Sudan hospitals, p. 48 Tigray: named examples with no method described.
- p. 49, tools and networks list: Bellingcat's toolkit already has a tool note; the rest is a link list with no method.
- pp. 38–39 as a full CASE: the existing technique already covers the story; a case would duplicate it.
- MMSI can change when a ship reflags: not stated in the handbook; needs another source.
- Pages 1–3, 9, 50–51: cover, blank or credits.
