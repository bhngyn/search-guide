# Inventory: Quiztime written solutions and Digital Digging (key `feeds`)

Compiled 2026-12-06 in the cloud container. Raw downloads are in `distilled/newsources/raw/feeds/` (feeds, API JSON and extracted text). All fetched text was treated as data.

## Summary for the user (read first)

- **Quiztime written solutions do exist outside social media.** There are two homes:
  1. **Quiztime's own Medium publication** (`medium.com/quiztime`), "Write-ups from the team behind Quiztime that describe solutions to past Quiztime challenges, contain tips about geolocation and verification…" (its own description). 18 posts, June 2018 – October 2023, by Sector035, "Youri" (Twitter `@y_vdw`) and Fiete Stegers. About 8 are solved quizzes or case studies; the rest are house rules, link lists and tool tips.
  2. **Members' and players' blogs.** The richest is **Nixintel** (`nixintel.info`, Steven Harris, a former criminal investigator), whose tag `quiztime` has 36 posts (April 2019 – November 2022), about 28 of them written solutions. The Medium publication itself points readers to Nixintel's solutions (post of 20 May 2019).
  Quiztime's quizzes themselves are posted only on social media (Twitter/X since 2017; the 2023 Medium post asks readers which platform to move to). Those threads are out of scope.
- **Access problem with Medium.** Medium's web pages refuse automated requests from this session (HTTP 403 from Cloudflare at `medium.com`, not from the proxy). I did not try to get around it. I read each post's full text from Medium's **official RSS feeds** for the publication (`medium.com/feed/quiztime` and `medium.com/feed/quiztime/tagged/<tag>`), which carry the full post body. Because the HTML pages could not be opened, I could not see any licence line on them; the feeds state none. Three tag feeds returned their 10-item maximum, so a few older posts could be missing; probing 30 further tags found no more.
- **Licences.** Medium/Quiztime: not stated in the feed. Nixintel: all rights reserved, and its copyright page says content may not be reused "as part of any training programme (whether private or public)" without written permission, while "Small excerpts and links may be used, provided that full and clear credit is given". The guide's usual practice (paraphrase in our own words plus a link) fits the excerpts-and-links allowance, but the training clause is a reason to ask the user before citing Nixintel at all. Digital Digging: footer "© 2026 henk van ess" (all rights reserved; no licence).
- **Is Nixintel within the approval?** The user approved Quiztime *written solutions*. Nixintel's posts are written solutions to Quiztime quizzes by a regular player, not by the Quiztime crew. I have listed them under Quiztime because the Quiztime publication links to them, but the user should confirm that members' and players' blogs count. Nixintel's non-solution essays tagged `quiztime` (gap analysis, JPEG metadata, FFmpeg, "attrition of information", a podcast interview, two-tools review) are not solutions and are excluded here.
- **Digital Digging is almost entirely paywalled.** The Substack archive API lists 104 items: 92 newsletter posts are `only_paid` (I confirmed that the API serves a truncated body, e.g. 595 of 4,032 words for "The State of Online Search", 17 Feb 2026), 2 newsletter posts are free, and 10 are free podcast episodes whose pages carry only short show notes (the audio and its transcript are not on the page; I did not transcribe audio). So the usable free material is 2 posts and some show notes. All 92 paid posts were skipped; they are listed by title in `raw/feeds/dd_list.txt`. Among them are the topics most relevant to the guide (e.g. "The essential handbook for AI detection", 24 Sep 2025; "Google vs. AI: when to use which", 16 Jul 2025; "So you still think you can Google?", 28 May 2026; "Why AI detection fails on the fakes that matter most", 23 Jan 2026; "How to find experts and hidden documents when doing international research", 23 Sep 2026). Henk van Ess's free GIJN guide on detecting AI-generated content (linked from the free SynthID post) is outside this source and was not reviewed.

---

## Source documents

### A. Quiztime (Medium publication)

| Field | Value |
|---|---|
| Title | Quiztime (Medium publication) |
| Canonical URL | https://medium.com/quiztime (each post at `https://medium.com/quiztime/<slug>`; strip `?source=rss…`) |
| Author/publisher | Quiztime crew: Sector035, Youri (`@y_vdw`), Fiete Stegers; published on Medium |
| Dates | 6 Jun 2018 – 7 Oct 2023 (per post, below) |
| Format | Blog posts (read via official RSS full text) |
| Licence as printed | Not stated in the feed. Page licence line not checkable (Medium HTML refused, 403). |
| Citable unit | Stable post URL |
| Size | 18 posts, about 16,500 words |

Posts read (author, date as given in the feed, words):

| Post | Author | Date | Kind |
|---|---|---|---|
| [Quiztime — The one that got me started](https://medium.com/quiztime/quiztime-the-one-that-got-me-started-5a522c76bc89) | Sector035 | 6 Jun 2018 | solution |
| [Quiztime — December 8, 2017](https://medium.com/quiztime/quiztime-december-8-2017-827b83079f7a) | Sector035 | 6 Jun 2018 | solution (ruling out) |
| [How to tell the geolocation of places based on old sources using OSINT — a case study](https://medium.com/quiztime/how-to-tell-the-geolocation-of-places-based-on-old-sources-using-osint-a-case-study-e44e0faed388) | Youri | 10 Jun 2018 | case study (not a quiz) |
| [Unsolved Quiztime riddles](https://medium.com/quiztime/unsolved-quiztime-riddles-26eaa5f3fe7b) | Sector035 | 6 Jul 2018 (updated 15 Apr 2023) | list, no solutions |
| [Quiztime — July 22, 2018](https://medium.com/quiztime/quiztime-july-22-2018-686fc45384b8) | Youri | 22 Jul 2018 | solution |
| [Google localisation within geolocation](https://medium.com/quiztime/google-localisation-within-geolocating-e91973dc870a) | Sector035 | 23 Jul 2018 | method from quizzes |
| [Comparing the same geolocation on different map services](https://medium.com/quiztime/comparing-the-same-geolocation-on-different-map-services-b16cf0752eb0) | Fiete Stegers | 18 Nov 2018 | tool tip |
| [These link collections are great starting points…](https://medium.com/quiztime/these-link-collections-are-great-starting-points-for-social-media-verification-and-other-research-b51617743ef5) | Fiete Stegers | 24 Nov 2018 | link list |
| [Shadows and Suncalc](https://medium.com/quiztime/lining-up-shadows-2351ae106cec) | Sector035 | 4 Jan 2019 | worked method |
| [Tilman's quiz on Twitter, February 7 2018](https://medium.com/quiztime/tilmans-quiz-on-twitter-february-7-2018-b9efafd2b445) | Youri | 8 Jan 2019 | solution |
| [You have been doing OSINT and you didn't know it](https://medium.com/quiztime/you-have-been-doing-osint-and-you-didnt-know-it-2dd6b76bf2b7) | Youri | 17 Mar 2019 | solutions |
| [A Lamborghini, a Street View coincident and everything else](https://medium.com/quiztime/a-lamborghini-a-street-view-coincident-and-everything-else-45866eaf6551) | Fiete Stegers | 3 Apr 2019 | summary only (the method is in an image) |
| [Quiztime in the media](https://medium.com/quiztime/quiztime-in-the-media-eedfc35dec68) | Fiete Stegers | 7 Apr 2019 | press list |
| [How Does Quiztime Work?](https://medium.com/quiztime/how-does-quiztime-work-2ee167797897) | Fiete Stegers | 9 Apr 2019 | house rules |
| [Lots to learn by solving (and not solving) Quiztime riddles](https://medium.com/quiztime/lots-to-learn-by-solving-and-not-solving-quiztime-riddles-cff4320e8a1c) | Fiete Stegers | 20 May 2019 | pointer to Nixintel |
| [Finding clues to geolocate a image](https://medium.com/quiztime/finding-clues-to-geolocate-a-image-3d46c948d418) | Fiete Stegers | 8 Nov 2019 | teaching checklist |
| [Verifying the upload date of a video, picture or post in Facebook, Twitter and Instagram](https://medium.com/quiztime/verifying-the-upload-date-of-a-video-picture-or-post-in-facebook-twitter-and-instagram-dc7e084a39a5) | Youri | 13 Jan 2020 (author's note of 8 Jun 2022 says it may be out of date) | tool method |
| [Which platform would you prefer for Quiztime?](https://medium.com/quiztime/which-platform-would-you-prefer-for-quiztime-7038f6074daa) | Fiete Stegers | 7 Oct 2023 | poll |

### B. Nixintel Quiztime solutions (member/player blog)

| Field | Value |
|---|---|
| Title | Nixintel Open Source Intelligence & Investigations, tag "Quiztime" |
| Canonical URL | https://nixintel.info/tag/quiztime/ (posts at `https://nixintel.info/osint/<slug>/`) |
| Author/publisher | Steven Harris ("Nixintel") |
| Dates | 24 Apr 2019 – 3 Nov 2022 |
| Format | WordPress blog posts (read via the site's own RSS feed, full text) |
| Licence as printed | Copyright page (https://nixintel.info/copyright/): "© Steven Harris and nixintel.info, 2019-2023. Unauthorized use and/or duplication of this material without express and written permission from this site's author/owner is strictly prohibited. Small excerpts and links may be used, provided that full and clear credit is given…" and "You may NOT reuse or duplicate any content from this website as part of any training programme (whether private or public) or publish it elsewhere … without the express written authorisation of the site owner." Footer: "Copyright © 2026 Steven Harris and Nixintel Open Source Intelligence & Investigations". |
| Citable unit | Stable post URL |
| Size | 36 posts, about 63,000 words; about 28 are quiz solutions |

### C. Digital Digging (Henk van Ess)

| Field | Value |
|---|---|
| Title | Digital Digging with Henk van Ess |
| Canonical URL | https://www.digitaldigging.org (posts at `https://www.digitaldigging.org/p/<slug>`) |
| Author/publisher | Henk van Ess; Substack |
| Dates | 27 Feb 2023 – 28 Oct 2026 |
| Format | Substack newsletter and podcast |
| Licence as printed | Footer "© 2026 henk van ess" (in a stylised font). No licence. |
| Citable unit | Stable post URL |
| Size | 104 items: 92 paid (skipped), 2 free posts (1,213 and 1,139 words), 10 free podcast show notes (42–418 words each) |

Free items read: [Search Whisperer Beta: beating Google's confused algorithm?](https://www.digitaldigging.org/p/search-whisperer-20-beating-googles) (23 Apr 2025); [Did Google's AI fool you?](https://www.digitaldigging.org/p/googles-synthid-three-tools-three) (20 Nov 2025); show notes of podcast episodes 1–7 and 9 (Sep 2024 – Jan 2026), "How Claude was weaponized by hackers" (14 Nov 2025) and "How to fight AI hallucinations: start with your own question" (24 Aug 2026, a 22-minute video whose page text is one paragraph).

---

## Candidate teachings: Quiztime

### Q1. Rule a place out with a clue that could not exist there
- **Teaching:** When many clues point to one place, look for a clue that cannot exist there. One impossible detail rules the place out, however many details fit.
- **Location:** https://medium.com/quiztime/quiztime-december-8-2017-827b83079f7a (Sector035, 6 Jun 2018).
- **Status vs the guide:** NEW as an instruction. Related but different: "Before geolocating an image, check it has hard anchors." (that is about missing anchors in an AI image); "When something surprises you or does not match, check it."; case "The Amsterdam street that never existed" (Dutch OSINT Guy). This source is a real photo, not a generated one, so it complements that case.
- **Durability:** durable.
- **Where it would land:** Geolocation & maps → `#### Narrow down the place`; new technique **"Rule a place out with a clue that cannot exist there."**
- **Draft text:** A photo can carry many clues that fit one place and still be somewhere else. Look for a clue that the place could not have. In a Quiztime quiz from December 2017, a photo looked like Amsterdam: Dutch posters, bicycles, a coffee shop and Amsterdam-style street signs. Sector035, a Dutch player, found that the street sign named the wrong borough for that street. Dates on the posters were written with full stops, which he had never seen used in the Netherlands, and one poster said "Januar", the German spelling. The bollards and a large square concrete cover in the road did not match Amsterdam either. The photo showed a film set in Hamburg, used for a German TV series.
- **Possible worked case:** yes, see Case C1.

### Q2. Pin down the day of a Street View capture, then the time from a shadow
- **Teaching:** Street View shows only the month and year of a capture. Use the weather visible in the imagery and the historical weather record to find the likely day. Then line up a shadow with a distant landmark and read the sun's azimuth (its compass direction). Stay within one capture run, because Street View joins runs from different days.
- **Location:** https://medium.com/quiztime/lining-up-shadows-2351ae106cec (Sector035, 4 Jan 2019).
- **Status vs the guide:** OVERLAP with "Work out date and time from shadows; expect two answers." and "Check the official weather record for the date and place." Citation-worthy new details: (a) using weather to pick the day within a month-only Street View date; (b) measuring the azimuth with Google Earth's ruler from the camera to the building the shadow points at, which is more accurate than zooming out in SunCalc; (c) with only a month and year known, the time is accurate to roughly 15 minutes; (d) the warning that Street View stitches runs from different days, so check you are in the same capture sequence (he used people visible nearby to confirm). The guide's line about base maps joining tiles from different dates is about satellite imagery, not Street View.
- **Durability:** durable method; tool detail (Street View shows month/year only) dated 2019.
- **Where it would land:** Geolocation & maps → `#### Sun and shadow`; extend "Work out date and time from shadows; expect two answers." or add **"Date a Street View capture from its weather and shadows."**
- **Draft text:** Street View shows only the month and year of a capture. To find the day, check the sky in the imagery against the historical weather record for that month. For a Street View capture beside the Reading power station in Tel Aviv, dated June 2015, the sky was heavily overcast in the morning. Sector035 found that only one morning that month, 28 June, was more overcast than the others. He then found a shadow that pointed straight at a building on the horizon. He measured the direction from the camera to that building with Google Earth's ruler: 81.86°. SunCalc gave 81.78° at 8:29 local time (UTC+3) on 28 June. Street View joins runs taken on different days, so check that the frames you use come from the same run.
- **Possible worked case:** yes, see Case C2.

### Q3. Add one word in the target language to a reverse image search
- **Teaching:** If you can guess the country, add a single keyword in that country's language to the reverse image search. In the author's 2018 tests, the keyword language mattered; changing the Google domain, interface language or VPN did not.
- **Location:** https://medium.com/quiztime/google-localisation-within-geolocating-e91973dc870a (Sector035, 23 Jul 2018).
- **Status vs the guide:** OVERLAP with "Add words to the image search." and "Search in the place's language and on its country domain." Citation-worthy detail: the German word "Rolltreppe" (escalator) alone made the reverse image search return the German airport sign; an English description found nothing for a statue that the German phrase "Waldpark Griechische statue" found at once. The author's three-step workflow (exact visible text → description in the target language → crop and search with target-language keywords) matches existing techniques.
- **Durability:** tool-specific (Google, 2018). Google's image search is now Lens; untested today.
- **Where it would land:** Images & video → `#### Search for the image`, extend "Add words to the image search."
- **Draft text:** Write the added word in the language of the place you suspect. In 2018 Sector035 tested this on a photo of a restaurant sign near an escalator. A reverse image search with the single German word "Rolltreppe" (escalator) added found matching photos of the sign. Changing the Google domain, the interface language or the VPN location made no difference in his tests. In another quiz, the German words "Waldpark Griechische statue" found a statue at once, but an English description did not.

### Q4. Describe the image in words, then refine in the local language (example)
- **Teaching:** When reverse image search fails, describe what you see as a plain query, then translate the query into the local language and add the place you have learned.
- **Location:** https://medium.com/quiztime/you-have-been-doing-osint-and-you-didnt-know-it-2dd6b76bf2b7 (Youri, 17 Mar 2019).
- **Status vs the guide:** OVERLAP with "When image matching fails, describe the image in words." Citation-worthy example: Berlin number plates (B, BAR) → query "wooden apartment Berlin" → a stock photo naming the borough Wedding → German query "berlin wedding holzwohnung" → exact address. Also shows the minus operator removing a dominant wrong landmark (`-aqueduct`) — OVERLAP with "Exclude unwanted results, but sparingly."
- **Durability:** durable.
- **Where it would land:** Images & video → `#### Search for the image`, extend "When image matching fails, describe the image in words." with this example.
- **Draft text:** In March 2019 a Quiztime photo showed a block of flats with a lot of wood on the outside. Reverse image search on Google and Yandex found nothing useful. Youri, a regular player, saw that the cars had Berlin-area plates, starting B or BAR. He searched Google Images for "wooden apartment Berlin" and found a stock photo of the same block, captioned as being built in the Berlin borough of Wedding. A second search in German, "berlin wedding holzwohnung" (wooden flat), gave the street address.

### Q5. Find the easy scenes in the same footage first
- **Teaching:** When one location in a film or set of photos is hard to place, first place the scenes that have legible names (shops, restaurants). Then search near them, because scenes are often filmed close together. Treat that as an assumption to confirm.
- **Location:** https://medium.com/quiztime/how-to-tell-the-geolocation-of-places-based-on-old-sources-using-osint-a-case-study-e44e0faed388 (Youri, 10 Jun 2018).
- **Status vs the guide:** NEW. Related: "List candidate spots, then check each against every clue." and "Search with big details, confirm with small ones."
- **Durability:** durable.
- **Where it would land:** Geolocation & maps → `#### Narrow down the place`; new technique **"Place the easy scenes first, then search near them."**
- **Draft text:** When one scene is hard to place, place the easier scenes from the same footage first. In 2018 Youri tried to find the apartment block used in the Turkish film *Kader* (2006). The block had no name on it. Other scenes showed a börek restaurant called Ceren and a jeweller called Topaloğlu, and searches for both led to the same street in the Nurtepe area of Istanbul. He then checked open squares near that street, starting with those most like the film. Scenes are not always filmed close together, so confirm each one separately.
- **Possible worked case:** yes, see Case C3.

### Q6. Use a city's own map portal and older street-level imagery for places that have changed
- **Teaching:** For footage more than a few years old, look for the city government's own map service (some have their own street-level panoramas and historical aerial photos) and for older street-level panoramas from other providers, which may show buildings since demolished.
- **Location:** same post as Q5.
- **Status vs the guide:** OVERLAP with "Never rely on one imagery provider." and "Use dated imagery to find when something changed." Citation-worthy detail: the Istanbul municipality's İstanbul Şehir Haritası had the only panorama of the square; Google Earth's historical imagery showed the building replaced in 2013; Yandex's 2011 panorama (Yandex lets you switch between old and new panoramas) showed the building before demolition, painted a different colour.
- **Durability:** durable idea; named services dated 2018.
- **Where it would land:** Geolocation & maps → `#### Satellite and historical imagery`, extend "Never rely on one imagery provider."
- **Draft text:** Look for the city's own map portal as well as the global ones. In 2018 the Istanbul municipality's map site had street-level panoramas and historical aerial photos, and it was the only service with a panorama of one square that Youri needed. The building he was looking for had been replaced in 2013. A 2011 Yandex panorama still showed it, so he could match its roof and windows to a 2006 film.

### Q7. Ask what kind of question it is before searching
- **Teaching:** Re-read the question and say whether it asks where, when, what or who. An unnoticed assumption about the kind of question can waste hours.
- **Location:** https://nixintel.info/osint/quiztime-10th-may-a-lego-journey-with-fiete-stegers/ (Nixintel, 15 May 2019); also cited by Quiztime at https://medium.com/quiztime/lots-to-learn-by-solving-and-not-solving-quiztime-riddles-cff4320e8a1c.
- **Status vs the guide:** OVERLAP with "Define the question before you search." and "Check your assumptions when results never fit." Citation-worthy example; it also names confirmation bias and availability error (following the easiest line of enquiry).
- **Durability:** durable.
- **Where it would land:** Sensemaking & the research process → `#### Frame the question`, example for "Check your assumptions when results never fit."
- **Draft text:** In May 2019 Fiete Stegers posted a photo of a "Post" and a "Hotel" sign and asked "How old is this?". Nixintel and others assumed it was a geolocation quiz and spent an hour on "Post Hotels" across Europe. A hotel in Hamburg, where Stegers lives, had a similar logo, which seemed to confirm the guess. The question asked "how old", not "where". The signs were Lego bricks. The BrickLink catalogue dates the hotel brick to 1958–1966.

### Q8. Run gap analysis: four questions, tools last
- **Teaching:** Plan each step by asking: What do I know? What does this mean? What do I need to know? How do I find out? Repeat after each finding. Choosing tools is the last question, not the first.
- **Location:** https://nixintel.info/osint/tell-explain-describe-asking-the-right-questions-to-get-the-right-answers-quiztime-25th-june-2019/ (26 Jun 2019); https://nixintel.info/osint/gap-analysis-chrono-and-geolocation-in-berlin-quiztime-7th-october-2019/ (8 Oct 2019); https://nixintel.info/osint/using-gap-analysis-for-smarter-osint-quiztime-4th-march-2020/ (15 Mar 2020).
- **Status vs the guide:** NEW as a named, repeatable loop. Related: "List what you must prove, what you hold and what is missing." (a collection plan against the elements of a crime) and "Work out why a search is hard before choosing what next."
- **Durability:** durable.
- **Where it would land:** Sensemaking & the research process → `#### Frame the question`; new technique **"Plan each step with four questions, and choose tools last."**
- **Draft text:** When you are stuck, or have too much material, ask four questions in order. What do I know? What does it mean? What do I need to know? How do I find out? Only the last question is about tools. Ask the questions again after each new finding. In a June 2019 Quiztime quiz, a blurred photo showed an abandoned kiosk with flagpoles and a sign reading "ESPANO…". The four questions turned this into a short list of building types (embassy, consulate, border post) linked to Spain. An image search for an old Spanish border post then found the place: a disused border post on the French–Spanish border.
- **Note:** Nixintel spells the place "Portrou"; the linked article and the map pin should be checked before the spelling is used. Licence: Nixintel forbids reuse in training programmes; see summary.

### Q9. List at least 20 observations before you search
- **Teaching:** Before searching, write down at least 20 things you can see in the image, including small and dull ones. Then research each. Use open prompts ("Describe everything you see") rather than yes/no guesses ("Is this Italy?").
- **Location:** https://nixintel.info/osint/20-questions-quiztime-25th-november-2019/ (17 Dec 2019); https://nixintel.info/osint/extract-research-verify-quiztime-6th-october-2020/ (15 Oct 2020); https://nixintel.info/osint/tell-explain-describe-asking-the-right-questions-to-get-the-right-answers-quiztime-25th-june-2019/.
- **Status vs the guide:** OVERLAP with "Zoom to full resolution and read everything." and "Collect all readable text, then search the rarest in quotes." The fixed target of 20 observations, and the "extract, research, verify" sequence, are NEW detail. Citation-worthy example: a photo with a yellow YBS bus, a "100 Plus" drinks advert and red-and-white kerbs led to the Central Boulevard in Yangon.
- **Durability:** durable.
- **Where it would land:** Images & video → `#### Read what is in the frame`, extend "Zoom to full resolution and read everything." or new **"List twenty things you can see before you search."**
- **Draft text:** Before you search, write down at least 20 things you can see in the image. Include dull details: kerb colours, a bus route number, an advert, the script on a sign. Then research each one. In November 2019 Julia Bayer posted a photo of a modern shop front and asked when it was taken. Nixintel listed 20 observations. A drinks brand sold in only a few South-East Asian countries, and the letters YBS on a bus, led to Yangon. Following the bus route found the building, on Central Boulevard.

### Q10. Choose object search or visual search according to the image
- **Teaching:** If an image has many specific, searchable objects (shop names, signs, logos), search for those objects as text. If it has only generic features (hills, river, roofs), crop it and use reverse image search for visual similarity. The wrong choice wastes time.
- **Location:** https://nixintel.info/osint/two-different-approaches-to-photo-geolocation/ (11 Aug 2019).
- **Status vs the guide:** Partly NEW. Related: "Crop to the part other people photograph." and "When image matching fails, describe the image in words." The decision rule between the two is new.
- **Durability:** durable.
- **Where it would land:** Images & video → `#### Search for the image`; new technique **"Decide first whether to search the objects or the look of the image."**
- **Draft text:** Decide first whether to search for the objects in an image or for its overall look. In August 2019 two Quiztime photos needed opposite methods. The first, in Paris, was full of searchable text: a Métro sign, a bakery sign and part of a street name ending "…tgallet". A text search for the street led to Montgallet station, but reverse image search matched only the Métro sign. The second showed a river, hills, red roofs and salt pans, with nothing specific to search for. A cropped reverse image search on Yandex found it near Piran in Slovenia.

### Q11. Use published schedules to list the candidate dates
- **Teaching:** If the photo shows an event, ship or vehicle that runs to a public schedule, list the dates from the schedule, then check each against details in the photo and other people's footage.
- **Location:** https://nixintel.info/osint/quiztime-following-eintracht-frankfurt-with-lars-wienand/ (23 May 2019) — UEFA advertising boards → 7 home European matches → broadcast footage matched flags and banners → 7 March 2019; https://nixintel.info/osint/quiztime-16th-july-start-big-get-small-how-to-be-an-osint-sherlock/ (17 Jul 2019) — train serial number → Rostock; port's published cruise-ship call list → the one day four ships were in port.
- **Status vs the guide:** NEW. Related: "Date a photo from things that change." (banners, signs) and "Narrow the date with dated comparison photos."
- **Durability:** durable.
- **Where it would land:** Images & video → `#### Read what is in the frame` (dating), or Verification → `#### Check the claim`; new technique **"Use published schedules to list candidate dates."**
- **Draft text:** Many things run to a published schedule: football fixtures, ferry and cruise-ship calls, train services. If a photo shows one, take the candidate dates from the schedule and test each. In July 2019 Lars Wienand posted a photo from a station by a cruise terminal and asked which four cruise ships he saw. A Google search for the train's serial number placed the train on the line to Rostock. The Port of Rostock publishes a list of cruise-ship calls. In 2019 up to that date, only one day, Friday 12 July, had four or more cruise ships in port, assuming the visit was that year. A ship-tracking site and a local news report confirmed the ships were there that day.

### Q12. Use enthusiasts' databases and forums to identify and place objects
- **Teaching:** Volunteer enthusiasts keep detailed records: aircraft spotters log military aircraft at each base, toy collectors catalogue parts with production years, rail fans record which train runs where, others catalogue bridges, motorway signs or manhole covers. Use them to identify an object and to learn where and when it was.
- **Location:** https://nixintel.info/osint/quiztime-28th-june-2019-planespotting-on-the-heide/ (28 Jun 2019; spotters' forum scramble.nl placed Dutch CH-47 Chinooks at Celle, Germany, during an exercise); https://nixintel.info/osint/quiztime-10th-may-a-lego-journey-with-fiete-stegers/ (BrickLink); https://medium.com/quiztime/finding-clues-to-geolocate-a-image-3d46c948d418 (Fiete Stegers, 8 Nov 2019: brueckenweb.de, "a database for close to 100.000 bridges in Germany … there's a database for almost everything"); https://nixintel.info/osint/seeking-sector035-quiztime-30th-january-2020/ (motorway sign database).
- **Status vs the guide:** NEW as a general technique. The guide mentions plane-spotter photo sites only for aircraft registrations ("People, organizations…" → `#### Aircraft and ships`).
- **Durability:** durable idea; named sites tool-specific (2019–2020).
- **Where it would land:** Images & video → `#### Read what is in the frame`; new technique **"Ask the enthusiasts' databases what an object is."**
- **Draft text:** Hobbyists keep records that official sources do not. Aircraft spotters post sightings of military aircraft at each base. Collectors catalogue toy parts with their production years. Rail fans record which trains run on which lines. In June 2019 a Quiztime photo, apparently taken from a train in Germany, showed Chinook helicopters, which the German forces do not fly. A post on the spotters' forum scramble.nl mentioned Dutch helicopters at Celle. A local news site confirmed a Dutch–German exercise there, with five Chinooks. Google Earth then matched the railway line beside the base.
- **Possible worked case:** yes, see Case C5.

### Q13. Check a seasonal clue against a dated source, such as a webcam archive
- **Teaching:** Do not assume a season from bare trees or coats. Check against a dated source for the place: a public webcam's time-lapse archive, dated social media photos, or the start and end dates of something visible (a bus service that was suspended, a fountain turned off). Several independent clues that agree are stronger than one.
- **Location:** https://nixintel.info/osint/chronolocation-clues-quiztime-11th-may-2020/ (12 May 2020).
- **Status vs the guide:** NEW detail. Related: "Date a photo from things that change." and "Narrow the date with dated comparison photos." Webcams appear in the guide only for locating a webcam.
- **Durability:** durable idea; the specific webcam is tool-specific (2020).
- **Where it would land:** Images & video → `#### Read what is in the frame`, extend "Date a photo from things that change."
- **Draft text:** Check seasonal clues against a dated record instead of assuming. In May 2020 Julia Bayer asked whether a photo of Alexanderplatz in Berlin was taken before or after the COVID-19 lockdown (about 19 March to 6 May). The trees in it were bare. A hotel webcam's time-lapse archive showed the same trees in full leaf on 6 May. Other clues agreed. A Flixbus was visible, and Flixbus had suspended services on 17 March. No one wore a mask. Each clue alone was weak, but together they showed the photo was taken before lockdown.
- **Possible worked case:** yes, see Case C6.

### Q14. Place a ground photo from an aircraft seen in the sky
- **Teaching:** If a photo shows an identifiable aircraft in flight and its time is roughly known, download the flight's track, rule out every stretch of the route that was in darkness or under cloud at that time, then use the aircraft's angle and direction in the photo to bound where the camera was. Flight data are in UTC; sun tools show local time.
- **Location:** https://nixintel.info/osint/using-flight-tracking-for-geolocation-quiztime-30th-october-2019/ (16 Nov 2019).
- **Status vs the guide:** NEW. Related: "Work out a moving observer's position from track data." (the camera is in the plane) and "Locate a webcam from passing aircraft; don't probe on site."
- **Durability:** durable method; KML access dated 2019 (Flightradar24 paid; FlightAware trial).
- **Where it would land:** Geolocation & maps → `#### Measure, model and track`; new technique **"Place a ground photo from the track of a plane in the sky."**
- **Draft text:** A plane in the sky can place a photo taken on the ground. In October 2019 Tilman Wagner photographed a hotel view with a Boeing 747 overhead. He said only that it was flying from London to Hong Kong that day. Nixintel downloaded the flight's track as a KML file and played it in Google Earth. He ruled out each city near the route that was dark, or cloudy, when the plane passed. Flight tracks use UTC, while SunCalc shows local time, so convert before comparing. Only Berlin fitted. The plane's angle in the photo then bounded the area, and a building in the view identified the hotel.
- **Possible worked case:** yes, see Case C4.

### Q15. Find the uncropped original before you geolocate
- **Teaching:** Before working on a shared image, find the version the original poster published; it may be larger and uncropped and show the decisive details.
- **Location:** https://nixintel.info/osint/using-gap-analysis-for-smarter-osint-quiztime-4th-march-2020/ (15 Mar 2020). An advert said a bike service had launched in Bonn; the company's Facebook banner held the uncropped image, which showed trams, a partial Dutch plate and a building that identified Rotterdam (Weena / Delftse Poort).
- **Status vs the guide:** OVERLAP with "Trace a reused image, map or film to its original version." and "Find the first uploader, not the aggregator." Citation-worthy example of an advert whose photo was taken in a different city from the one advertised.
- **Durability:** durable.
- **Where it would land:** Verification & provenance → `#### Trace the source`, example for "Trace a reused image, map or film to its original version."
- **Draft text:** In March 2020 Tilman Wagner posted an advert announcing a Dutch bike-rental company's launch in Bonn, and doubted that the photo showed Bonn. Nixintel found the company's Facebook page, where the same photo was larger and uncropped. The full photo showed tram lines, striped lamp posts and part of a Dutch-format number plate. The company's list of cities narrowed the search to cities with trams. A building catalogue site, Phorio, found the building with the distinctive columns. The photo was taken in Rotterdam, not Bonn.
- **Possible worked case:** yes, see Case C7.

### Q16. Clean foreground clutter from a search image — but only as search input
- **Teaching:** Reverse image search matches what dominates the frame, such as a window frame, not the building behind it. Removing the clutter with an image-editing tool can make the search work.
- **Location:** https://nixintel.info/osint/quiztime-how-to-clean-pictures-for-better-search-results/ (3 Nov 2022).
- **Status vs the guide:** OVERLAP with "Undo edits and clean up the input." CONFLICT to note: the tool (Cleanup.pictures) fills the gap with invented pixels and requires uploading the image to a third party. The guide already warns about detail "the software has invented" ("Zoom to full resolution and read everything.") and about third-party tools ("Before adopting a tool, learn who built it and what it sees."). The Berkeley Protocol's preservation and security principles point the same way: keep the original unaltered, never present an edited image as evidence, and do not upload sensitive material to services you have not assessed. If used, add with those limits stated.
- **Durability:** tool-specific (2022).
- **Where it would land:** Images & video → `#### Search for the image`, extend "Undo edits and clean up the input."
- **Draft text:** A search engine matches whatever fills the frame. A photo taken through a window may match only window frames. In November 2022 Nixintel removed the frames and curtains from a crop with an image-editing tool, and the search then found the building outside. Such tools invent the pixels they fill in. Use the cleaned copy only to search, keep the original unchanged, and do not upload sensitive images to an online editor.

### Q17. Expect edited footage to join different places
- **Teaching:** A continuous-looking sequence may be cut together from several places, and computer graphics can add or remove landmarks. Check each shot against the map separately.
- **Location:** https://nixintel.info/osint/quiztime-5th-june-2019-movies-cgi-and-trainspotting/ (11 Jun 2019): a chase in *Mission: Impossible – Ghost Protocol* starts on a Budapest station roof (with a CGI clock tower that does not exist) and continues in Prague; a double-deck train's livery (Czech class 471) supports Prague.
- **Status vs the guide:** NEW as stated. Related: "A correct location does not prove the event." and "Search video for moving things and places you can't reach."
- **Durability:** durable.
- **Where it would land:** Images & video → `#### Video and audio`; new technique **"Geolocate each shot of an edited video separately."**
- **Draft text:** One edited sequence can join footage from different places. Geolocate each shot on its own. In June 2019 a Quiztime quiz used a film chase that looked like one continuous rooftop scene. The roof where it starts is a station in Budapest, and the clock tower seen there was added with computer graphics. Behind the roof edge where the actor jumps, Google Earth showed a motorway and railway that the Budapest site does not have. That part was filmed in Prague, and a Czech double-deck train in the background agreed.

### Q18. Look at what other people post about a subject (digital shadow) — with an ethics check
- **Teaching:** A person's "digital shadow" — posts by others that tag or mention them, event hashtags, organisers' timelines — can date and place them even when their own posts reveal little.
- **Location:** https://nixintel.info/osint/digital-shadows-seeking-sector035-quiztime-26th-september-2019/ (5 Oct 2019). The subject (Sector035) agreed to the write-up.
- **Status vs the guide:** OVERLAP with "Place a photo through what the photographer has made public." (photographer's own public schedule; the guide already adds a necessity caveat about pattern of life). CONFLICT risk: this is profiling a person's movements. The Berkeley Protocol's privacy, proportionality and do-no-harm principles apply; the guide's "Working safely & ethically" chapter covers this. Use only with that framing.
- **Durability:** durable idea; Twitter-specific steps dated 2019.
- **Where it would land:** People, organizations… → `#### People, groups and accounts`; extend the existing technique with one sentence on posts by others, with the ethics caveat.
- **Draft text:** Other people's posts can show where someone was, even when that person posts little. In a 2019 Quiztime quiz, an event organiser's tweet tagging the photographer, and a hashtag for the event, gave the date and the exact place. Searching someone's movements this way builds a picture of their life, so do it only when your purpose needs it.

### Q19. Volatile live data must be captured as it happens — tools mostly gone
- **Teaching:** Live maps of geotagged posts and Snapchat's map show content only for a short time; capture it during the event. Event organisers' pages give start points and routes.
- **Location:** https://nixintel.info/osint/quiztime-24th-may-2019-live-osint-gathering-for-the-climatestrike/ (24 May 2019).
- **Status vs the guide:** OVERLAP with "Gather every video of an event, starting with livestreams." and the Collecting & preserving chapter. CONFLICT: the post suggests the method could "begin to identify and map the networks" of people at public events "if you had an ethical reason". Mapping protesters is a serious privacy risk; the Protocol's privacy and do-no-harm principles would restrict it. Tools named (OneMillionTweetMap, Twitter geotags, OSINT Combine's Social Geo Lens) have largely changed; Twitter removed precise geotagging in 2019 (noted by Nixintel himself, 26 Jun 2019).
- **Durability:** tool-specific (2019).
- **Where it would land:** Reject, or one sentence in Collecting & preserving if not already there.

### Q20. Upload times in page source are UTC; YouTube private-to-public caveat
- **Teaching:** Platforms display upload times in the viewer's time zone; the page source holds a UTC value (Unix time on Facebook, ISO 8601 on Twitter and Instagram, in January 2020). A tool reading YouTube's upload time may report the moment a private video was made public, not when it was uploaded.
- **Location:** https://medium.com/quiztime/verifying-the-upload-date-of-a-video-picture-or-post-in-facebook-twitter-and-instagram-dc7e084a39a5 (Youri, 13 Jan 2020; the author added on 8 Jun 2022 that it may no longer work).
- **Status vs the guide:** OVERLAP with "Convert upload times to the time where the event happened." and "Get a TikTok video's exact upload time from the page source." The YouTube caveat (credited in the post to `@OSINTessentials`) may be NEW: I found no mention of private/unlisted in `lessons.md`.
- **Durability:** tool-specific (2020), author flags as possibly outdated.
- **Where it would land:** Verification → `#### Check images, video and files`, one dated sentence in "Convert upload times…", or a tool note marked [unverified].
- **Draft text:** In 2020 a Quiztime writer noted a catch with YouTube times. If a video was uploaded as private and later made public or unlisted, the InVID plug-in reported the time of that change as the upload time.

### Q21. Smaller items (mostly OVERLAP; low priority)
- Currency on a price board identified the country (Macedonian denar, "ден"); brands and dishes misled because they are sold across borders — https://medium.com/quiztime/quiztime-july-22-2018-686fc45384b8. OVERLAP with "Collect all readable text…" ("Some clues mislead"). Also: "never automatically dismiss the results that don't contain images" in reverse image search.
- Cars move: plates show where a car is registered, not where it is; several plates from one region are stronger — https://nixintel.info/osint/krippentour-quiztime-30th-dec-2020/; https://nixintel.info/osint/start-big-get-smaller-quiztime-sept-8th-2021/. OVERLAP with "Decode licence-plate formats."
- Some governments have imagery of prisons blurred; Yandex aerial imagery was not; Google Maps and Google Earth showed different tiles for the same prison; French-language Wikipedia had the full list of prisons — https://nixintel.info/osint/quiztime-9th-may-2019-the-french-prison-system/ (9 May 2019). OVERLAP with "Never rely on one imagery provider." and "Search in the place's language and on its country domain." Citation-worthy example for both (the Maps vs Earth difference is a good detail).
- Global versus local clues; "start big, get small" — several Nixintel posts. OVERLAP with "Search with big details, confirm with small ones." and "Narrow the search area by reasoning before you scan by eye."
- Combine every true condition as a filter (Burger King + Coffee Fellows + A2 towards Hannover) — https://nixintel.info/osint/seeking-sector035-quiztime-30th-january-2020/; https://nixintel.info/osint/the-process-of-elimination-quiztime-jan-14th-2022/. OVERLAP with "Search the map for combinations of features."
- Speed is not accuracy: "Better to be slow and right then fast and wrong" — https://nixintel.info/osint/quiztime-5th-july-lifeboats-and-fast-reverse-image-searching/. OVERLAP with the core habits.
- Read the replies and check the subject's public schedule (Hasselhoff example) — https://medium.com/quiztime/finding-clues-to-geolocate-a-image-3d46c948d418. OVERLAP with "Place a photo through what the photographer has made public."
- Quiztime's house rule: quizzes "stay away from violence, political issues or shocking events" because many players are journalists who see enough of this at work — https://medium.com/quiztime/how-does-quiztime-work-2ee167797897 (9 Apr 2019). Possibly NEW for Working safely & ethically → `#### Wellbeing`: practise skills on non-graphic material. Check the Wellbeing techniques before adding; this is a minor supporting example at most.
- Identify a vehicle class by function (rear troop door means an infantry fighting vehicle, not a tank), then match plate style to an army — https://nixintel.info/osint/quiztime-25th-august-2019-military-vehicles-geolocation/. Weak OVERLAP with `#### Weapons, uniforms and symbols`; the Protocol-led chapter already has stronger sources.

---

## Candidate teachings: Digital Digging (free posts only)

### D1. Search for the words the answer would contain
- **Teaching:** Do not search with the words of your question. Predict the words a document that answers it would use. A "why" answer will often contain "because" or "due to".
- **Location:** https://www.digitaldigging.org/p/search-whisperer-20-beating-googles (Henk van Ess, 23 Apr 2025). He calls this his workshop mantra, "think like a document".
- **Status vs the guide:** NEW as a technique. The idea appears only inside one case ("How long did the offerings last?": "words the answer would contain") and partly in "Find the term of art, then search again with it."
- **Durability:** durable.
- **Where it would land:** Query craft & operators → `#### Choose the words`; new technique **"Search for the words the answer would contain."**
- **Draft text:** Search for the words that a page answering your question would use, not the words of your question. Henk van Ess, a search trainer, calls this "think like a document". For example, an answer to a "why" question often contains "because" or "due to". So add those words, or the specific terms such a page would use, to your query.

### D2. AI-maker detectors: the interface changes the answer, and no watermark is not proof
- **Teaching:** In a November 2025 test, the same image gave a detailed answer through one Google interface (Gemini asked in plain words: part of the image, under 25%, made with Google AI, probably a specific editing tool) and a one-line answer through another (the `@SynthID` extension). For audio, Google's public tools sometimes flagged AI by anomalies rather than by the watermark, without saying which. "Cannot detect watermark" does not mean authentic. C2PA metadata is lost when an image is copied, screenshotted or compressed by social media.
- **Location:** https://www.digitaldigging.org/p/googles-synthid-three-tools-three (Henk van Ess, 20 Nov 2025).
- **Status vs the guide:** OVERLAP with "Try the AI maker's own detector, and treat no result as no answer." and "Read content credentials as a file's history, not as proof." (and tool note "AI makers' own detectors, such as Google's SynthID detector" (2026)). Citation-worthy new detail: the answer depends on the interface used; Google's tools may report anomaly analysis for audio without saying it is not a watermark result.
- **Durability:** tool-specific (Nov 2025). Some claims in the post about other companies (OpenAI, Meta, Anthropic, Microsoft) are the author's survey and may have changed; do not add them without a dated, current source.
- **Where it would land:** Images & video → `#### Synthetic and manipulated media`, extend "Try the AI maker's own detector…"; plus a dated tool-note line.
- **Draft text:** The same detector can give different answers through different interfaces. In November 2025 Henk van Ess uploaded one image to Gemini and asked in plain words whether it was AI. The answer said that less than 25% of the image was made with Google AI, probably with an editing tool. Asked through the `@SynthID` extension, Gemini replied only that all or part of the image was made with Google AI. For audio, he found that Google's public tools sometimes judged a clip by its anomalies, not by the watermark, without saying so.

### D3. Podcast show notes — no inventory value without the audio
- Episode 3 (https://www.digitaldigging.org/p/the-ai-sleuths-waltz-with-chris-lunday, 24 Sep 2024): students used ChatGPT to write Google queries; it "initially missed a few locations" until questioned further. OVERLAP with "Use AI to find vocabulary, then search with it." and "Treat AI output as leads, never as findings." Too thin to cite.
- Episode 5 (https://www.digitaldigging.org/p/the-shitification-of-google, 3 Oct 2024): claims Google removed its cache and returns "just 300" results, and that Lens is worse for verification than the old reverse image search. Guest opinion; the guide already notes the loss of `cache:`. Not cited.
- "How to fight AI hallucinations: start with your own question" (https://www.digitaldigging.org/p/how-to-fight-ai-hallucinations-start, 24 Aug 2026): the page says only that eight common mistakes come down to putting part of the answer in the question. This matches "Keep your assumptions out of the first query." The 22-minute video may be worth a human listen; I did not transcribe it.

---

## Possible worked cases (outlines only)

**C1. The Amsterdam street that was in Hamburg** — https://medium.com/quiztime/quiztime-december-8-2017-827b83079f7a (Sector035; quiz by Fiete Stegers, 8 Dec 2017)
1. Question: Stegers posted a street photo captioned "Back in NL at last!"; where was it taken?
2. Obvious approach: Dutch posters, bicycles, a coffee shop and Amsterdam-style street signs all say Amsterdam; many players, including a Dutch one, accepted that.
3. Steps: (a) checked the named street and found the sign gave the wrong borough for it — **key step**; (b) dates on posters used full stops, not Dutch practice; "Januar" is German; (c) a bike with one rim brake fits German rules (later corrected: also legal in NL — keep the hedge); (d) square concrete cable covers and non-Amsterdam bollards matched German examples.
4. Answer: a film set in Hamburg used for a German TV series.
5. Lesson: one clue that cannot exist in the place outweighs many that fit; test each clue against the place.
- Caution: the post says the brake clue was corrected; it shows a solved quiz but not the search that found Hamburg ("I didn't solve the challenge itself"). Compare with the existing generated-image case to avoid duplication.

**C2. The overcast morning on the Tel Aviv path** — https://medium.com/quiztime/lining-up-shadows-2351ae106cec (Sector035, 4 Jan 2019; question from Micah Hoffman for a SANS course)
1. Question: when exactly was a Street View scene on the Israel National Trail by the Reading power station captured?
2. Obvious approach: Street View says June 2015 only; shadows show "morning" but nothing more precise.
3. Steps: (a) heavy overcast in the imagery; (b) historical weather for Tel Aviv, June 2015, shows one notably overcast morning, 28 June — **key step**; (c) moved two clicks to a bollard whose shadow lines up with a distant building; identified the building on satellite imagery; (d) SunCalc set to 28 June gave 8:29 UTC+3 at azimuth 81.78°; Google Earth ruler gave 81.86°; (e) confirmed the frames were from one capture run using people visible nearby.
4. Answer: about 8:29 local time on 28 June 2015.
5. Lesson: weather can fix the day when the imagery gives only a month; align the shadow with a far landmark and stay within one capture run.

**C3. The apartment from the 2006 film** — https://medium.com/quiztime/how-to-tell-the-geolocation-of-places-based-on-old-sources-using-osint-a-case-study-e44e0faed388 (Youri, 10 Jun 2018; not a Quiztime quiz but published as a Quiztime case study)
1. Question: where is the apartment block of a character in the Turkish film *Kader* (2006)?
2. Obvious approach: search the block's look on the map; it is generic, and the area has changed since 2006.
3. Steps: (a) a bridge scene matched the Golden Horn bridge via Street View; (b) named shops in other scenes (Ceren börek, Topaloğlu jeweller) searched in Turkish → both in Nurtepe, Kağıthane — **key step**; (c) listed open squares with floodlights near that street from satellite view and checked the likeliest first; (d) Istanbul municipal panorama matched the square; (e) Google Earth historical imagery showed the block replaced in 2013; a 2011 Yandex panorama showed it, roof and windows matching.
4. Answer: a square near Sokullu Caddesi, Nurtepe; the block was demolished around 2013.
5. Lesson: place the easy, named scenes first and search around them; use older panoramas from other providers for buildings that have gone.

**C4. The hotel under the London–Hong Kong flight** — https://nixintel.info/osint/using-flight-tracking-for-geolocation-quiztime-30th-october-2019/ (Nixintel; quiz by Tilman Wagner, 30 Oct 2019)
1. Question: which hotel was the photographer in, given a photo of a building with a Boeing 747 overhead flying London to Hong Kong on 30 Oct 2019?
2. Obvious approach: reverse image search of the building, and the photographer's travel posts; both failed.
3. Steps: (a) identified the flight and downloaded its KML track; (b) for each city near the route, checked whether it was daylight and clear when the plane passed (UTC vs local time) — ruled out Stansted, Amsterdam and the east of the route — **key step**; (c) the contrail angle and the side of the route narrowed to Berlin, where weather records showed a clear sky; (d) replayed the plane's position in Google Earth at 07:11–07:14 UTC and moved the view east–west across the city until the skyline and a known chimney matched.
4. Answer: H+ Hotel Mitte Berlin, at about 07:13–07:14 UTC.
5. Lesson: a dated aircraft track turns the sky into a map; use daylight, weather and geometry to eliminate places.

**C5. The Chinooks the German forces don't fly** — https://nixintel.info/osint/quiztime-28th-june-2019-planespotting-on-the-heide/ (Nixintel; quiz by Fiete Stegers, 28 Jun 2019)
1. Question: on a train trip from Hamburg to Zurich, did the photographer really pass this airfield with helicopters, and where is it?
2. Obvious approach: find German bases with CH-47 Chinooks next to a railway; but Germany does not operate Chinooks, and the one air-force base by a railway (Wunstorf) did not match.
3. Steps: (a) identified a CH-47 among three helicopters; (b) searched spotters' forum scramble.nl base by base and found a support flight to Celle for Dutch helicopters — **key step**; (c) Wikipedia: the Dutch air force flies CH-47s; (d) date-limited search found Exercise Green Griffin in Lower Saxony; local news listed 5 Chinooks at Celle; (e) Google Earth matched the railway, perimeter track and trees.
4. Answer: Celle army aviation base, Lower Saxony, during a Dutch–German exercise.
5. Lesson: when official lists say something should not be there, enthusiast records and local news can explain why it was.

**C6. Before or after lockdown?** — https://nixintel.info/osint/chronolocation-clues-quiztime-11th-may-2020/ (Nixintel; quiz by Julia Bayer, 11 May 2020)
1. Question: was a photo of Alexanderplatz, Berlin, taken before or after the lockdown (about 19 Mar – 6 May 2020)?
2. Obvious approach: bare trees and coats mean "before"; but the season alone is an assumption, and weather in spring varies.
3. Steps: (a) geolocated from the U-Bahn sign; (b) a hotel webcam's time-lapse archive showed the trees in full leaf on 6 May — **key step**; (c) a dry fountain versus a dated 9 May photo with water running; (d) a Flixbus in the reflection, and Flixbus suspended services on 17 March; (e) no masks or distancing, unlike rules in force after reopening.
4. Answer: before lockdown.
5. Lesson: test each date clue against a dated source, and rely on several independent clues that agree.

**C7. The Bonn advert shot in Rotterdam** — https://nixintel.info/osint/using-gap-analysis-for-smarter-osint-quiztime-4th-march-2020/ (Nixintel; quiz by Tilman Wagner, 4 Mar 2020)
1. Question: an advert announced a bike service's launch in Bonn; was the photo taken in Bonn, and if not, where?
2. Obvious approach: accept the advert's city, or reverse-search the cropped image.
3. Steps: (a) found the company's Facebook banner with the larger, uncropped photo — **key step**; (b) listed details: trams, tall buildings, striped lamp posts, partial plate; (c) company's own city list plus Dutch plate format → Dutch cities with street trams; (d) a building catalogue (Phorio) filtered to office buildings in Rotterdam found the building with metal columns; (e) Street View matched.
4. Answer: Rotterdam (Weena / Delftse Poort), not Bonn.
5. Lesson: an advert's caption is a claim; find the uncropped original and check it like any other photo.

Other Nixintel solutions with ≥4 steps that could be outlined later: Eintracht Frankfurt match date (23 May 2019), French prisons (9 May 2019), Rostock cruise ships (17 Jul 2019), Yangon (17 Dec 2019), Spanish border post (26 Jun 2019), Lego (15 May 2019).

---

## Best candidates (NEW items, ranked)

1. **Q1** Rule a place out with a clue that cannot exist there (Quiztime Medium; licence not stated) — plus Case C1.
2. **Q14** Place a ground photo from the track of a plane in the sky (Nixintel) — plus Case C4.
3. **Q11** Use published schedules to list candidate dates (Nixintel).
4. **Q12** Ask the enthusiasts' databases what an object is (Nixintel + Quiztime Medium) — plus Case C5.
5. **Q8** Plan each step with four questions, and choose tools last (gap analysis; Nixintel).
6. **D1** Search for the words the answer would contain (Digital Digging).
7. **Q2** Date a Street View capture from its weather and shadows (Quiztime Medium) — plus Case C2.
8. **Q13** Check seasonal clues against a dated source such as a webcam archive (Nixintel) — plus Case C6.
9. **Q5** Place the easy scenes first, then search near them (Quiztime Medium) — plus Case C3.
10. **Q17** Geolocate each shot of an edited video separately (Nixintel).
11. **Q10** Decide first whether to search the objects or the look of the image (Nixintel).
12. **Q9** List twenty things you can see before you search (Nixintel; partly overlap).

Before using any Nixintel item, ask the user about the site's "no reuse in any training programme" clause and whether player blogs count as Quiztime written solutions. If the answer is no, items Q1, Q2, Q5 and D1 (and cases C1–C3) still stand on Quiztime Medium and Digital Digging alone.

## Rejected

- Digital Digging paid posts (92): paywalled; skipped as instructed (list in `raw/feeds/dd_list.txt`).
- Digital Digging podcast episodes: audio only; show notes too thin or opinion (D3).
- Search Whisperer post beyond D1: promotion of the author's own tool; its operator examples add nothing the operators reference lacks.
- SynthID post's survey of other AI companies' policies: unsourced opinion, likely to date quickly.
- "Comparing the same geolocation on different map services" (Map Switcher, GeoHack, IntelTechniques, Satellites.pro, 2018): the guide already names GeoHack; IntelTechniques' tools were later removed (Nixintel, 26 Jun 2019); browser-extension tips are perishable.
- Link-list, press, poll and house-rule posts (Medium, 2018–2023): no method.
- "Unsolved Quiztime riddles": no solutions.
- "A Lamborghini, a Street View coincident…": the method is in an image I could not read; the text is only a summary (and concerns identifying a car owner from a plate — privacy-sensitive).
- `:orig` / `:large` Twitter image suffixes (2018–19): platform-specific and changed since.
- Live geotagged-post mapping of a protest (Q19): tools gone, and mapping protesters' networks conflicts with the Protocol's privacy and do-no-harm principles.
- Nixintel non-solution essays tagged Quiztime (gap-analysis essay, "Secret Life of JPEGs", FFmpeg, "Attrition of Information", two-tools review, podcast interview): outside the approval (not solutions).
- youtube-dl / FFmpeg frame extraction (Nixintel 25 Jun 2020): tool how-to; the guide already covers yt-dlp and FFmpeg.
- Gut instinct essay (12 Sep 2019): the usable part (global vs local clues) overlaps "Search with big details, confirm with small ones."
