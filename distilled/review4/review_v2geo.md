# Second-pass review: Geolocation & maps (lessons.md lines 514–800), key v2geo

=== FIX | lessons.md
OLD: Bus destinations, shop names, taxi phone numbers, foundry marks on manhole covers, aircraft registrations and company logos can each identify a city.
NEW: Bus destinations, shop names, taxi phone numbers, aircraft registrations and company logos can each identify a city.
WHY: [ERROR] "foundry marks on manhole covers" is in none of the cited sources, and in the post it comes from the mark did not identify a city: it led to the foundry's catalogue, and the place came from the photographer — evidence: "foundry"/"manhole" occur 0 times in data/text/151223710358104931.txt and 6336498557656911500.txt; data/text/2761552815847273143.txt (2014, not cited here): "[ D & L Fdry ] which led me to the foundry's web site... and their catalog", location from "Owen Byrne ... 4th and China Basin"

=== FIX | lessons.md
OLD: [Where on earth?, 2012](https://searchresearch1.blogspot.com/2012/05/answer-where-on-earth.html); [Digital Witness, ch. 6 (Myers), 2020, PDF p. 241]
NEW: [Where on earth?, 2012](https://searchresearch1.blogspot.com/2012/05/answer-where-on-earth.html); [Where are you?, 2012](https://searchresearch1.blogspot.com/2012/02/answer-where-are-you.html); [Digital Witness, ch. 6 (Myers), 2020, PDF p. 241]
WHY: [CITATION] two examples in the technique, "company logos" and "a flag that doesn't fit the rest of the scene", come from a post the technique does not cite (it is in data/posts.json and already cited with this link text at the case "The amnesiac's window view") — evidence: data/text/8802359530272845765.txt: "Two buildings have logos that might be useful, and there's a flag ... an Egyptian flag, but surely isn't Cairo"; lesson 1: "Sometimes clues can be misleading (the Egyptian flag)"; "flag" and "logo" occur 0 times in the two cited SearchReSearch posts

=== FIX | lessons.md
OLD: located a photo of an English street this way.
NEW: located a photo of an English town this way.
WHY: [MINOR] the interview does not say the photo showed a street; it describes shops, an estate agent's board and a clock tower in Banbury — evidence: rescreen2/raw/osint/osintme/text/2020_10_05_visual-photo-identification-with-charles-white.txt: "Banbury, Oxfordshire UK ... distinctive cropped parts (the clocktower) I took note of the stores"

=== FIX | lessons.md
OLD: Also, seals do not live in tropical seas, apart from Hawaiʻi's monk seals.
NEW: Also, seals generally do not live in tropical seas. The exceptions are Hawaiʻi's monk seals and places where a cold current reaches the tropics.
WHY: [HEDGE] the post states the rule with "generally" and with a second exception that the guide dropped — evidence: data/text/5779875278652501079.txt line 60: "Generally speaking, with the single exception of monk seals in Hawai'i, seals and sea lions just don't live in tropical seas (unless there's a cold water current in the tropical latitudes)"

=== FIX | lessons.md
OLD: using photos that other people had tagged to the map.
NEW: using photos that other people had tagged to places on Panoramio, a photo-sharing site.
WHY: [ERROR] the sentence before names Wikimapia, so "the map" reads as Wikimapia; the minaret photos came from a different site — evidence: rescreen2/raw/bellingcat/art/2014-07-15_geolocation-techniques-mapping-landmarks.txt: "Panoramio is a website that combine maps with photographs tagged to specific locations ... I'm on the lookout for mosques and their minarets"

=== FIX | lessons.md
OLD: Sector035, a Quiztime team member, noticed
NEW: Sector035 of Quiztime noticed
WHY: [MINOR] the article does not say what Sector035's role in Quiztime is; it only carries his byline in the Quiztime publication. The new wording matches the guide's other mention ("In 2019 Sector035 of Quiztime") — evidence: newsources/raw/feeds/mq_quiztime-december-8-2017-827b83079f7a.txt: "AUTHOR: Sector035"; no "team" or "member" in the text

=== FIX | lessons.md
OLD: Brega's western residential area appeared to lack the curving roads seen in the video.
NEW: The roads in Brega's western residential area did not seem to curve as the roads in the video did.
WHY: [COPY] eleven-word run taken from the source — evidence: rescreen2/raw/bellingcat/art/2014-07-09_a-beginners-guide-to-geolocation.txt: "The western residential area appears to lack the curving roads seen in the video"

=== FIX | lessons.md
OLD: enter the coordinates into Wikimapia, OpenStreetMap or Waymarking and compare their entries.
NEW: enter the coordinates into Wikimapia or Waymarking and compare their entries.
WHY: [ERROR] OpenStreetMap is an added list item: none of the four cited SearchReSearch posts mentions it (the Digital Witness pages cited are about Wikimapia tags and village data, per guides_review/notes_dw_08-10.md) — evidence: "OpenStreetMap|OSM" occurs 0 times in data/text/7206252411604149830, 223289136264697025, 8478887195049869829 and 886827887843431216; George's cane post: "I went to Waymarking and WikiMapia and both two slightly different sets of resources"

=== FIX | lessons.md
OLD: Imagery providers differ in when their images were taken, the tide, the season, the shadows and what they censor.
NEW: Imagery providers show the same place in different ways, and they differ in what they blur.
WHY: [ERROR] "the tide, the season, the shadows" are not in any cited source (the first pass could not find them either); the posts say only that providers give different views and obscure different things — evidence: "tide|season|shadow" occur 0 times in data/text/3106553210922932757, 4037120714515483284 and 6985362197393594533; 2019 post line 68: "I can get very different views of a place ... Sometimes one service has it in clear view while another has it obscured"

=== FIX | lessons.md
OLD: Confirm that damage with optical imagery, which records reflected sunlight, such as Sentinel-2.
NEW: Confirm that damage with optical imagery such as Sentinel-2. Optical imagery records reflected sunlight.
WHY: [CLARITY] the explanation of "optical imagery" sat between the term and its example, so "such as Sentinel-2" seemed to attach to "sunlight"; no fact changed

=== FIX | lessons.md
OLD: NASA FIRMS heat detections point to fires. Farm burning, wildfires and industry such as cement kilns give the same signal.
NEW: NASA FIRMS heat detections point to fires. A detection is not proof of an attack: farm burning, wildfires and industry such as cement kilns are detected in the same way.
WHY: [CLARITY] "the same signal" had nothing to refer to (the same as what?); the source's point is that not every detection in a war zone is caused by the conflict — evidence: review3/raw/geo/scorched.txt line 57: "not all fires and thermal anomalies shown in war zones represent military activity or fires caused by conflict. They can also be caused by hot smoke, industrial processes, wildfires and agricultural activity"; line 58 cement kilns

=== FIX | lessons.md
OLD: Check the same area months or years earlier to see whether the same patch has appeared before.
NEW: To rule out algae, check the same area months or years earlier to see whether the same patch has appeared before.
WHY: [HEDGE] the guide presents this as a check for every kind of false positive; the source gives it for algae blooms only — evidence: rescreen2/raw/bellingcat/art/2024-08-30_marine-oil-spill-detection-guide.txt line 122: "Phytoplankton, a type of algae bloom, can easily appear and behave like an oil spill ... The trick is to check the same area months or even years earlier to see whether the algae has appeared before"

=== FIX | lessons.md
OLD: Any shadow fits two dates a year, so report both.
NEW: A shadow can fit two dates a year, so look for both and report both.
WHY: [HEDGE] "any shadow" is stronger than the posts, and one of the cited posts says the opposite as a general rule; the case below already says "A shadow can fit two dates a year" — evidence: data/text/643684953281119508.txt line 32: "each shadow is unique... except for that one day of the year when the analemma crosses over itself"; data/text/7347510131919579637.txt line 86: "There are TWO days in the year when that photo could have been taken"

=== FIX | lessons.md
OLD: From the International Space Station's width and height, Russell worked out
NEW: From the International Space Station's width and its altitude of 350 km, Russell worked out
WHY: [CLARITY] "height" reads as the station's own height; the calculation uses its width and its distance overhead — evidence: data/text/705685882238489837.txt line 37: "the subtended linear angle of the ISS at 350 km overhead is 0.016 degrees"

=== FIX | lessons.md
OLD: so by his tally the US image holds about 524.
NEW: which would bring the US total to about 524. The post does not add these up; it says the program found "around 500".
WHY: [ERROR] 524 is the guide's own sum (499 + 20 + 5), but the text attributes it to Russell — evidence: "524" occurs 0 times in data/text/5999800717080074998.txt; line 149: "It misses around 20 small circles and 5 large ones"; "we've used a program to find around 500 center-pivot irrigation systems"

=== FIX | lessons.md
OLD: (499 found by the finder, about 524 by Russell's tally of misses)
NEW: (499 found by the finder, or about 524 if the roughly 25 circles Russell saw it miss are added)
WHY: [ERROR] same wrong attribution in the case's answer: Russell counts the misses but never gives 524 — evidence: as above, data/text/5999800717080074998.txt

=== FIX | lessons.md
OLD: The executions took place in the Ghanfuda area of western Benghazi, at about 32.023144, 20.029181.
NEW: The executions took place in the Ghanfuda area of south-west Benghazi, at about 32.023144, 20.029181.
WHY: [ERROR] the article places the area south-west of Benghazi, as step 2 of the same case says; "western" is not in the article — evidence: review3/raw/geo/werfalli.txt line 64: "filmed in a southwest area of Benghazi"; line 65: "located to the southwest of Benghazi"; the only "western" is "a north western corner of the area with 'Chinese Buildings'"

=== FIX | lessons.md
OLD: The alibi video did not show Dokmanović going from Point A to Point B, as he claimed. It showed him going from Point A back to Point A, so he must have made a U-turn.
NEW: Dokmanović claimed the alibi video showed a journey from one place to another. It showed him setting out and coming back to where he started, so he must have made a U-turn.
WHY: [COPY] about twenty words follow the source closely, including its "Point A to Point B" wording — evidence: review3/raw/geo/dok.pdf p. 2: "Dokmanović's video did not show him going from Point A to Point B, as was claimed, but rather it showed him going from Point A to Point A ... must have made a U-turn"

=== FIX | lessons.md
OLD: The end of the alibi tape showed only buses, part of the roof of a house and the top of a tree.
NEW: At its very end the alibi tape showed only some buses, a piece of a house roof and a treetop.
WHY: [COPY] thirteen-word run taken from the source — evidence: dok.pdf p. 2: "all that can be seen on the recording are buses, part of a roof of a house and the top of a tree"

=== FIX | lessons.md
OLD: Using the pattern of the branches, the expert established that the walnut tree at the end of the investigator's clip did not match the tree at the end of Dokmanović's video.
NEW: The expert compared the branch patterns. He found that the tree that ends Dokmanović's video was not the walnut tree that ends the investigator's clip.
WHY: [COPY] about twenty-five words follow the source almost word for word — evidence: dok.pdf p. 2: "Using the pattern of branches, Tabbash was able to establish that the walnut tree at the end of the investigator's video clip did not match the tree at the end of Dokmanovic's video"

=== FIX | lessons.md
OLD: In Dekens's worked example, a photo has already been located from what it shows, and the investigator then reviews the WiGLE records around that address as a further, historical layer. Nico Dekens sets out the limits.
NEW: In Nico Dekens's worked example, a photo has already been located from what it shows, and the investigator then reviews the WiGLE records around that address as a further, historical layer. Dekens sets out the limits.
WHY: [CLARITY] the author was named by surname only before he was introduced by his full name; order swapped, nothing else changed

=== FIX | lessons.md
OLD: The methods below are free and work in any country.
NEW: Most of the methods below are free and can be used for any country.
WHY: [CONFLICT] the chapter itself contradicts "are free": the Al-Hamidiya case buys high-resolution imagery, the hotel case needs a paid Flightradar24 account or a FlightAware trial, the tool notes say Shadowmap needs a paid plan for past dates and list paid imagery providers; "work in any country" also overstates, since several techniques say Street View is missing in places — evidence: lessons.md lines 751 ("The team bought high-resolution imagery"), 761 ("needed a paid Flightradar24 account"), 781, 792, 795

=== NOTE
Digital Witness is still not in this container. For its items I could only compare the guide with the notes made when the book was available (distilled/guides_review/notes_dw_06-07.md and notes_dw_08-10.md), which is a secondary check, not the source. Those notes agree with the guide on: the phone-number sentence in "Collect all readable text…" (ch. 6 p. 241); the Tbilisi example in "Sketch the scene…"; the Manhattan/Erbil counts in "Use dated imagery…" (the notes say they date from about 2018, as the guide does); Wikimapia tag search (ch. 9 pp. 366–368); the outline of the Donetsk case (pp. 354–360) and Bing/Yandex coverage (p. 350). Still unverified against the book itself: "Choose satellite imagery for what you need to see and when" (whole item), the near-infrared, NDVI/Gaza, FIRMS time-stamp and settlement-overlay sentences in "Look at more than true colour…", the ICC site-visit sentences in "Measure, then ask…", the eastern-Ukraine slag heaps and Syrian minarets in "Narrow the search area…", every detail of the case "The missile launcher on a Donetsk street", and the tool notes "Daily 3-metre imagery from Planet…" and "Buying archive imagery…".

=== NOTE
"Track files may also be in KML, a text format for map data, whether the files are your own or were seized" ("Work out a moving observer's position from track data"): "or were seized" is the guide's own application; the cited 2014 post is about Russell's own phone track. It is not presented as a fact from the source, so I left it, but the coordinator may prefer "whether the files are your own or someone else's".

=== NOTE
"Use the plants and animals in a photo to place it": the last sentence ("Animals do stray outside their range, so treat a range as strong evidence, not proof") is the guide's own caution; none of the three cited posts says it. It is a hedge, not a factual claim, so I left it.

=== NOTE
Uncited one-line tool notes (lines 772–782): I traced the year ranges to posts in data/text by keyword. Supported: "coordinates" in web search (2014: "New: Coordinates on demand"), GeoHack (2013), FindMyShadow (2017) to Shadowmap (2021), EarthExplorer (2024; also used in a 2025 post), Maps Globe view and Ctrl+drag (2023 post found; I did not find the 2020 one), Timelapse (2017 and 2020 posts found; I did not find a 2024 one). The two end years I could not find may come from posts that use other wording; they are low-risk and I propose no change. Chips were settled by the user on 2026-12-06 and are not re-opened here.

=== NOTE
Checked and found correct, where the first pass had gaps: the "What happened here over the past 40 years?" post (2020) does use Google Earth Timelapse (line 41), so its citation in "Use dated imagery…" is right. All four tool notes with SearchReSearch or handbook citations (Bing traffic cameras, `site:maps.google.com`, Natural Earth and Earth Pro import, handbook pp. 40 and 44) match their sources. The WiGLE, Mapillary/KartaView, Overpass Turbo and ARES notes match theirs. Decisions already in COORD.md (400 ft vs 383 ft, the ISS arithmetic slip, "abandoned after 2011") are not re-proposed.

## Coverage

- Items in the slice: 83 (chapter introduction, 43 techniques, 11 worked cases, 28 tool notes).
- Checked sentence by sentence against the source text in this pass: 61. That is 34 techniques in full, 6 techniques for their non-Digital-Witness sentences only, 10 cases, 10 cited tool notes and the introduction. Started with what the first pass left: the 2020 Timelapse post, the "tide, season, shadows" clause, and the tool notes.
- Checked more lightly (key names, numbers and dates only, relying partly on the first pass): "Fit photos into a 3D model…" (handbook pp. 33–35), "Check a satellite image's date…" (the two Bellingcat 2015 articles; handbook p. 41 read in full), "Match the ridgeline…", "Grid a large search area…", "Use a known time and a shadow…", "Use the sun to rule out candidate spots", the Bellingcat parts of "Look at more than true colour…" other than FIRMS and oil, and steps 6–7 of the hotel case.
- Not verifiable here: Digital Witness items (1 technique, 1 case, 3 tool notes in whole; parts of 7 techniques), see the first NOTE. The 11 uncited one-line tool notes have no source to check a sentence against; year ranges traced by keyword only.
- Fixes: 22. By tag: ERROR 8, HEDGE 3, COPY 4, CITATION 1, CONFLICT 1, MINOR 2, CLARITY 4 (one tagged CLARITY also corrects "height" to "altitude"). Notes: 5.
- Repeats elsewhere in the guide: I searched the whole file for each wrong claim. "524" as Russell's tally appears twice, both in this slice and both fixed; "OpenStreetMap or Waymarking", "the tide, the season", "foundry marks", "western Benghazi" and "Any shadow fits two dates" appear nowhere else (line 433 uses the foundry mark correctly, citing its own post).
- Clarity: I read every item for the points in the brief. Apart from the four CLARITY fixes, the text reads clearly; I found no broken joins, dangling "See:" links or unexplained acronyms in this slice.
