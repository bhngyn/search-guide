# Review: Geolocation & maps (lessons.md lines 514–800)

=== FIX | lessons.md
OLD: the model of a helicopter tells you its range and where it can land
NEW: the model of a helicopter tells you how much flat ground it needs to land
WHY: [ERROR] the post never mentions the helicopter's range; it uses the model (AS350) only to work out the flat landing area needed — evidence: SRS 2020-11-30 "Utah monolith": "suitable flat area to land an AS350", "flat circular area at least 20 m"; no "range" in data/text for that post

=== FIX | lessons.md
OLD: The photo showed a film set in Hamburg, used for an episode of a German television series.
NEW: The street was a set built in Hamburg for one episode of a German TV series.
WHY: [COPY] twelve-word run taken from the source — evidence: feeds/mq_quiztime-december-8-2017-827b83079f7a.txt: "a film set in Hamburg, used for an episode of a German TV-series"

=== FIX | lessons.md
OLD: They sorted the sites into tiers by the security features visible in satellite imagery, such as high perimeter walls, watchtowers and internal fences. They then checked the sites against witness accounts, media reports and official construction tenders.
NEW: They used satellite imagery, witness accounts, media reports and official construction tenders to sort the sites into four tiers by their security features, such as high outer walls, watchtowers and fences inside the site.
WHY: [ERROR] the handbook says all four kinds of source were used to classify the sites into four tiers; it does not describe a second step of "then checking" against witnesses and tenders. The new wording also removes a near-copied list — evidence: handbook.pdf p. 45: "have used satellite imagery, witness accounts, media reports and official construction tender documents to classify the detention facilities into four tiers depending on the existence of security features such as high perimeter walls, watchtowers and internal fencing"

=== FIX | lessons.md
OLD: [Pineapples and radomes, 2016](https://searchresearch1.blogspot.com/2016/08/answer-pineapples-and-radomes-in-hawaii.html); [George's cane, 2014]
NEW: [In the middle of nowhere?, 2016](https://searchresearch1.blogspot.com/2016/05/answer-in-middle-of-nowhere.html); [Pineapples and radomes, 2016](https://searchresearch1.blogspot.com/2016/08/answer-pineapples-and-radomes-in-hawaii.html); [George's cane, 2014]
WHY: [CITATION] the technique's example "a list of research stations in Greenland" is in none of the posts it cites; it comes from the 2016 post "In the middle of nowhere?" (already cited at line 91 with this link text) — evidence: SRS 2016-05-17: "[ list of research stations in Greenland ] ... our lat/long is the Summit Station"; "Greenland" does not occur in the Pineapples, George's cane or Bodies of water posts

=== FIX | lessons.md
OLD: The law can limit a map as well. It notes that a team of archaeologists
NEW: The law can limit a map as well. The chapter says that a US law in force since 1997, the Kyl-Bingaman Amendment, in effect lets US companies distribute only low-resolution satellite imagery of Israeli-occupied territories, with several exceptions. Google Maps, Bing Maps and Apple Maps are all subject to it. It notes that a team of archaeologists
WHY: [ERROR] "that law" in the next clause refers to a law the guide never names, so the sentence cannot be understood or checked — evidence: eti/critical-maps.txt: "a law called the Kyl-Bingaman Amendment (KBA) which was put in force in the 1997. The KBA essentially ensures that US companies are only allowed to disseminate low resolution satellite imagery over Israel-occupied territories (with several exceptions)" and "successful in challenging elements of the Kyl-Bingaman Amendment (KBA) and in reducing its restrictions"

=== FIX | lessons.md
OLD: FIRMS gives no image and no cause, and it records only large fires.
NEW: FIRMS gives no image and no cause, and it can miss small or cool fires.
WHY: [HEDGE] the cited Bellingcat guide says smaller or cooler fires "might not always be detected", not that only large fires are recorded. If the stronger wording comes from Digital Witness ch. 1 (not available here), keep the original and ignore this fix — evidence: review3/raw/geo/scorched.txt: "The typical minimum size of a fire detected by these instruments is between 100 and 1,000 meters squared, meaning that cooler or smaller fires might not always be detected"

=== FIX | lessons.md
OLD: For example, a patch of activity at 0,0 in the Atlantic Ocean cannot be real.
NEW: For example, a patch of activity at 0,0 in the Atlantic Ocean is very unlikely to be real.
WHY: [HEDGE] the source hedges — evidence: review3/raw/geo/strava.txt: "It is extremely unlikely that there has ever been genuine Strava activity from this spot"

=== FIX | lessons.md
OLD: (the shapes of plots of land), straight borders or patches in a line usually have a cause. The cause may be an easement (a legal right to use a strip of someone else's land), a treaty line or the geology.
NEW: (the shapes of plots of land) or patches in a line often have a cause. The cause may be an easement (a legal right to use a strip of someone else's land) or the geology.
WHY: [ERROR] neither cited post mentions straight borders or a treaty line (2012: the Hetch Hetchy pipeline easement; 2017: a geology map); "usually" is also stronger than the sources, since the 2017 overlay found no cause — evidence: "treaty" occurs 0 times in data/text for both posts; SRS 2017-12-22: "the 'alignment' ... on an east-west axis is just an accident"

=== FIX | lessons.md
OLD: and see whether the pattern lines up. [What are those light patches?, 2017]
NEW: and see whether the pattern lines up. It may not. In the 2017 case the geology map showed no single kind of rock under a line of quarries, and Russell concluded that the alignment was an accident. [What are those light patches?, 2017]
WHY: [HEDGE] the technique implies the overlay explains the pattern; in the cited worked example it showed the opposite — evidence: SRS 2017-12-22: "So the 'alignment' of Bonny Doon, Felton, and Olive Springs on an east-west axis is just an accident. There's no outcrop of a particular type of rock that causes them all to line up."

=== FIX | lessons.md
OLD: [What made that mark on the land?, 2013](https://searchresearch1.blogspot.com/2013/09/answer-what-made-that-mark-on-land.html); [Farallons update, 2017]
NEW: [What made that mark on the land?, 2013](https://searchresearch1.blogspot.com/2013/09/answer-what-made-that-mark-on-land.html); [When did the outflow reach the pyramid?, 2013](https://searchresearch1.blogspot.com/2013/12/answer-when-did-outflow-reach-pyramid.html); [Farallons update, 2017]
WHY: [CITATION] the 45 km mudflow example is in none of the posts the technique cites; it comes from "Answer: When did the outflow reach the pyramid?" (6 Dec 2013, in data/posts.json) — evidence: that post: "That distance is around 45 km (27.9 miles). As we know from the eruption of Mount St. Helens in 1980, mudflows can easy travel over 50 miles"; "mudflow" does not occur in the "mark on the land" post

=== FIX | lessons.md
OLD: [[Fit photos into a 3D model by locating each camera]]; [[Search video for moving things and places you can't reach]]
NEW: [[Identify unlabelled sites with crowd-sourced maps and signs]]; [[Search video for moving things and places you can't reach]]
WHY: [MINOR] cross-link does not fit: the ponds case builds no 3D model and locates no camera by perspective lines; it matches a company photo to a 3D map view and confirms with an on-site video, which is exactly the passage in "Identify unlabelled sites…" (which cites this same post). Coordinator may prefer to keep both links — evidence: lessons.md line 560: "match a photo from a company's website to a 3D map view. Then confirm the match with a video filmed on the site"; line 608 is the Mariupol theatre model

=== FIX | lessons.md
OLD: In November 1991 Serbian soldiers moved more than 200 people from a hospital in Vukovar, Croatia, to a prison camp on a farm called Ovčara, where they beat and killed them.
NEW: In November 1991 Serbian soldiers took more than 200 people out of the hospital in Vukovar, Croatia, to Ovčara, a farm used as a prison camp. There they beat the prisoners for several hours and then shot them.
WHY: [COPY] about twenty words follow the source almost word for word; reworded, same facts — evidence: review3/raw/geo/dok.pdf p. 1: "Serbian soldiers moved over 200 individuals from a hospital in the town of Vukovar, Croatia to a prison camp on a farm called Ovčara. Here, the soldiers beat their prisoners for several hours and then shot and killed them."

=== FIX | lessons.md
OLD: His defence lawyer introduced a video of Dokmanović and colleagues travelling in a car along rural roads, with a time and date stamp that matched the time and date of the killings.
NEW: His defence lawyer put in a video that showed Dokmanović and colleagues in a car on country roads. Its time and date stamp matched when the killings took place.
WHY: [COPY] about twenty-five words follow the source almost word for word — evidence: dok.pdf p. 1: "introduced a video of Dokmanović and his colleagues traveling in a car along rural roads with a time and date stamp that matched the time and date of the killings"

=== FIX | lessons.md
OLD: and once the prosecution had shown that he lied about his alibi, the judges found it difficult to trust other statements he made under oath.
NEW: and after the prosecution showed that he had lied about it, the case study says, the judges could hardly trust, if at all, his other sworn statements.
WHY: [COPY] twelve-word run copied, and the source's "if not impossible" was dropped — evidence: dok.pdf p. 2: "the judges found it difficult, if not impossible, to trust other statements he made under oath"

=== FIX | lessons.md
OLD: - Wikimapia, 2013–2025: [still works]. The site is still up, but users add few updates.
NEW: - Wikimapia, 2013–2025: [still works]. The site is still edited by its users every day. Some secondary pages, such as Statistics, no longer work.
WHY: [DATED] "users add few updates" contradicts the toolkit snapshot, as toolnotes_status.md itself flags — evidence: distilled/newsources/toolnotes_status.md lines 50 and 195: "still edited by its community"; counter passed 33 million places in October 2026 (32.5 million in July 2025); "daily edits by several users"; "Statistics pages are dead"

=== FIX | lessons.md
OLD: Shadowmap, ShadowCalculator, FindMyShadow, 2017–2021: [unverified].
NEW: Shadowmap, ShadowCalculator, FindMyShadow, 2017–2021: [unverified]. Shadowmap's free version is now fixed to today's date, so timing a past shadow with it needs a paid plan.
WHY: [DATED] the note and the Skytree case (step 5) present Shadowmap as usable for a past date; the toolkit snapshot says that now needs a paid plan — evidence: toolnotes_status.md lines 51, 71, 205 (toolkit Shadowmap page, 2026-10-29)

=== FIX | lessons.md
OLD: Bing Streetside and Yandex Panorama are the main street-level alternatives to Google Street View. Bing had wide coverage
NEW: In 2020 Bing Streetside and Yandex Panorama were the main street-level alternatives to Google Street View. Bing Streetside is no longer available as of January 2026; Yandex Panorama remains. Bing had wide coverage
WHY: [DATED] the chip says [changed] but the text still presents Streetside in the present tense as a main alternative and does not say what changed — evidence: toolnotes_status.md lines 49, 245–247: "As of January 2026, Bing Maps Bird's Eye View and Streetside View are no longer available"; "The text ... needs a matching edit"

=== NOTE
Digital Witness (book not in this container): the following could be checked for internal consistency only, and nothing inconsistent was found. Unverifiable here: the Digital Witness parts of the techniques "Collect all readable text, then search the rarest in quotes" (ch. 6, p. 241), "Narrow the search area by reasoning before you scan by eye" (ch. 9, p. 394), "Sketch the scene as it would look from above" (Tbilisi example, ch. 9, pp. 371–373), "Identify unlabelled sites with crowd-sourced maps and signs" (Wikimapia tags; Rakhine village data; ch. 1 pp. 56–57, ch. 9 pp. 366, 368), "Choose satellite imagery for what you need to see and when" (whole technique, ch. 10), "Look at more than true colour, then confirm" (near infrared, NDVI in Gaza 2014, FIRMS time stamps and the settlement overlay; ch. 1 and ch. 10), "Use dated imagery to find when something changed" (Manhattan/Erbil counts and the Benghazi image, ch. 9 pp. 374–377), "Measure, then ask whether the claim is plausible" (ICC site visit, ch. 3); the whole case "The missile launcher on a Donetsk street"; and the tool notes "Bing Streetside and Yandex Panorama", "Daily 3-metre imagery from Planet, and commercial radar satellites" and "Buying archive imagery from commercial providers". Cross-check that did work: the Benghazi sentence in "Use dated imagery…" agrees with the Bellingcat article behind the Werfalli case (satellite image of 17 July 2017, spots where the bodies lay).

=== NOTE
"Measure, then ask whether the claim is plausible": the International Space Station example repeats an arithmetic slip in the source. Russell computes an angular width of 0.016 degrees for the station and 0.53 degrees for the sun, then divides 0.53 by 0.01 to get "about 1/50th". 0.53 / 0.016 is about 33, so his own figures predict one thirty-third, not one fiftieth, and his measured 1/52 does not match that prediction as closely as he says. The guide reports his numbers faithfully ("about one-fiftieth", "about one fifty-second"), so this is not a fidelity error, but the example is presented as a check that worked. Options for the coordinator: drop the two ISS sentences, or add "(his own figures in fact give about one thirty-third; the post divides by 0.01 instead of 0.016)". Evidence: SRS 2011-01-14 "Quick check on the validity of an image": "the subtended linear angle of the ISS at 350 km overhead is 0.016 degrees ... Divide 0.53 by 0.01 and you get 53."

=== NOTE
Tool-note chips that say [still works] without support in the toolkit snapshot (toolnotes_status.md lines 170–192, 213): "What's here?" (only "Measure distance" is confirmed; the two share one chip), the blue photosphere dots shown when dragging the Pegman ("Specific feature not confirmed"), Google Earth Timelapse ("not in toolkit"), Wikimedia GeoHack ("not in toolkit") and "Copying coordinates in Google Maps" ("not in toolkit"). I did not test them (brief: no live tests). If these chips rest on an earlier live check, keep them; otherwise they should read [unverified]. Related cross-chapter contradiction: line 1694 (outside this slice) marks "GeoHack and Wikimapia layers" [unverified], while lines 778–779 mark GeoHack and Wikimapia [still works].

=== NOTE
"Google Earth historical imagery slider, 2011–2025: [still works] in Earth Pro": the toolkit snapshot adds that from 25 June 2027 Google will no longer support downloading Google Earth Pro desktop (installed copies keep working), and that on the web version only historical Street View imagery, not historical satellite imagery, is confirmed (toolnotes_status.md line 183). The note's second sentence ("The web version has gained historical imagery as well [unverified]") is not supported by the snapshot; consider adding the 2027 cut-off. Several techniques in this chapter depend on Earth Pro (historical slider, image overlay, ruler, elevation profile).

=== NOTE
Sources fetched for this review (saved under distilled/review3/raw/geo/, git-ignored): 17 Bellingcat articles not held locally, the Verification Handbook 2 chapter 6 page, the WITNESS library product page, and the Dokmanović case study PDF. The PDF came from WITNESS's own file store, which is where the library page's download leads and which distilled/witness_library/inventory_C.md already records (the cited product page itself holds only a summary). All fetched without refusal.

=== NOTE
Small points left unchanged, for the coordinator's judgement. (1) "Measure, then ask…": the guide says a strip "only about 400 ft long"; the post measured 383 feet. (2) Case "The execution site in the Benghazi sand", step 2: "abandoned after 2011"; the article says construction "stopped in 2011 because of the civil war" and was never completed. (3) "Never rely on one imagery provider": I found no passage in the three cited SearchReSearch posts for "the tide, the season, the shadows" as ways providers differ; blurring, the missing island (Wego.Here, an official Fijian map) and GeoHack are all supported. (4) The simple dated tool notes (lines 772–785) give year ranges of posts ("2012–2021", "2014–2017") with no citation; I did not trace each range to its posts. (5) "Exporting your own location history (2014)" states a 2024 change to Google Maps Timeline that has no cited source in the guide and is not in the toolkit snapshot; its chip is already [unverified].

## Coverage

- Items in the slice: 82 (43 techniques, 11 worked cases, 28 tool notes).
- Checked against the cited source text: 63 (42 techniques in whole or in part, 10 cases, 11 tool notes that carry a citation). The other 17 tool notes have no citation or cite only Digital Witness; their chips were compared with toolnotes_status.md. Sources opened: about 50 SearchReSearch posts (targeted reading of each cited passage, not every post end to end), 28 Bellingcat articles (11 local, 17 fetched), handbook pp. 33–35, 40, 41, 44, 45 (pdftotext), Leiden pp. 16 and 26 (PDF pp. 17, 27), Exposing the Invisible critical-maps, 3 Quiztime and 1 Nixintel solutions, OSINTme, 2 Dutch OSINT Guy posts, Sudanese Archive, Verification Handbook 2 ch. 6, and the WITNESS case study.
- Fully supported as written: 52 of the 63 (9 techniques and 2 cases have fixes).
- Fixes: 17. By tag: ERROR 4, HEDGE 3, CITATION 2, COPY 4, DATED 3, MINOR 1. Three of the fixes (DATED) are to tool notes, from the toolkit snapshot. Notes: 6.
- The citation link texts and URLs I checked point to the right source; page numbers checked for the handbook (7 pages) and Leiden (2 pages) are correct. No conflict with the Berkeley Protocol found in this chapter.
- Could not verify:
  - Digital Witness is not available here: 1 technique wholly ("Choose satellite imagery for what you need to see and when"), 1 case ("The missile launcher on a Donetsk street"), 3 tool notes, and parts of 7 other techniques (listed in the first NOTE).
  - The 11 one-line tool notes at lines 772–782 carry no citation: chips compared with toolnotes_status.md only; their year ranges were not traced to posts. Five of their [still works] chips have no toolkit support (third NOTE).
  - One SearchReSearch post was not opened: "What happened here over the past 40 years?" (2020), cited for Timelapse in "Use dated imagery to find when something changed".
  - Within checked items, a few minor clauses were not located in the source (listed in the last NOTE).
