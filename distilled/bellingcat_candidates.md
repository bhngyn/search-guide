# Bellingcat resources: candidate tactics for the guide

Compiled 2026-12-03 from Bellingcat's resources category (https://www.bellingcat.com/category/resources/). The archive has 28 pages and 276 articles, dated 2014 to December 2026. About a third are workshop notices, podcast guides, hiring posts or regional politics. I fetched 75 of the rest, choosing those that teach a search, verification or research method. For each I read the opening and the section headings. For the articles behind entries below I also read the method sections and checked each specific claim.

**How to read each entry**
- **Fits:** the chapter in `distilled/lessons.md` where the tactic belongs.
- **Covered?:** checked by searching `lessons.md` for the technique and its tool names. Techniques are named, not given line numbers, because the file is being edited.
- **Type:** durable strategy or tool-specific trick.
- **Tool check:** an HTTP request on 2026-12-03 to the tool's site or repository. "Responds" means it answered. It does not mean every feature in the article still works. A tool marked "not checked" got no request.

Ranked by value to investigators and human-rights researchers.

---

## Ranked candidates

### 1. Test an analysis layer on a control date before trusting it
- **What it does:** Before you treat an automated satellite layer (burn detection, damage detection, a classifier) as evidence, run it on the same area at dates when nothing happened. Use this whenever a tool's output is the main support for a serious finding.
- **Fits:** Verification & provenance. Could also go in Geolocation & maps.
- **Covered?:** Partly. "Probe a tool on your topic before relying on it" covers AI chatbots only. This extends the same check to remote-sensing tools. It is also a good worked case: a Sentinel Hub burn-detection script flagged "fires" over the open water of Lake Chad on quiet dates too, which undid a scorched-earth finding.
- **Type:** Durable.
- **Source:** [Ghost In The Machine: From Chad, A Case Study On Why You Shouldn't Blindly Trust Tech](https://www.bellingcat.com/resources/2020/07/17/ghost-in-the-machine-from-chad-a-case-study-on-why-you-shouldnt-blindly-trust-tech/), 2020-07-17

### 2. Archive as you go, so early versions can answer later challenges
- **What it does:** Save every post you rely on, at the moment you see it, to both the Wayback Machine and archive.today, which handles social media better. A later dispute can then be settled with the version that existed at the time. Use it on any material that could end up in a report, a complaint or a court.
- **Fits:** Archives & the past. Also suits the core habits.
- **Covered?:** Partly. "Capture before it vanishes" mentions Wayback Save Page Now only. Bellingcat adds three things:
  - archive.today for social posts;
  - capturing at the moment you first see the material;
  - a real outcome. At the European Court of Human Rights, Russia's representative claimed Bellingcat had doctored a photo of a soldier because a number on the vehicle behind him was missing. Many original posts had since been deleted. Archived copies settled it: the soldier first posted the photo with the number in mid-2014, then set an edited version without it as his VK profile picture on 23 December 2014. The edit was his, not Bellingcat's. This would make a strong worked case.
- **Type:** Durable method. Tools: Wayback Machine and archive.ph respond. For archiving many links as a team, Bellingcat's Auto Archiver responds on GitHub; its stable release was covered in August 2025.
- **Sources:** [How Open Source Evidence was Upheld in a Human Rights Court](https://www.bellingcat.com/resources/2023/03/28/how-open-source-evidence-was-upheld-in-a-human-rights-court/), 2023-03-28; [How to Archive Open Source Materials](https://www.bellingcat.com/resources/how-tos/2018/02/22/archive-open-source-materials/), 2018-02-22

### 3. Find the first uploader, not the aggregator or restreamer
- **What it does:** Before you analyse footage, trace it to the account that first posted it. Popular "OSINT aggregator" accounts and YouTube restreamers often recycle old clips, and some add explosion sounds to silent camera feeds. Use this for any conflict footage that reaches you second-hand.
- **Fits:** Verification & provenance.
- **Covered?:** Partly. "Trace every claim upstream to its originator" and "Test authenticity: earliest copy, then physical consistency" cover the principle. This adds the specific risk from aggregators and restreamed livestreams.
- **Type:** Durable.
- **Sources:** [OSHIT: Seven Deadly Sins of Bad Open Source Research](https://www.bellingcat.com/resources/2024/04/25/oshit-seven-deadly-sins-of-bad-open-source-research/), 2024-04-25; [Using Livestreams to Monitor Crises in Gaza and Beyond](https://www.bellingcat.com/resources/2023/11/09/using-livestreams-to-monitor-crises-in-gaza-and-beyond/), 2023-11-09

### 4. Same place does not mean same incident
- **What it does:** Geolocating a clip to the claimed spot proves where it was filmed, not when. Places in conflict zones are often hit more than once, so you still have to date the footage. Use it whenever a geolocation is offered as proof of a specific event.
- **Fits:** Verification & provenance, or Geolocation & maps.
- **Covered?:** No. The guide treats location and time separately but never warns that a correct location can be attached to the wrong event. Bellingcat's example is a video shared in October 2023 as new rocket fire. It was filmed in Gaza, but in May 2023. The quick check it suggests is a reverse image search on stills from the video.
- **Type:** Durable.
- **Source:** [Separating Fact from Fiction on Social Media in Times of Conflict](https://www.bellingcat.com/resources/how-tos/2023/10/26/separating-fact-from-fiction-on-social-media-in-times-of-conflict/), 2023-10-26

### 5. Treat manipulation-detection tools as weak and inconsistent evidence
- **What it does:** Error-level and similar forensic tools often flag areas that have nothing to do with any edit. Look for innocent explanations first, and run several tools before calling an image doctored. Use it when someone claims an image was manipulated.
- **Fits:** Images & video.
- **Covered?:** Partly. The guide has a FotoForensics tool note and "Test authenticity". Bellingcat ran 13 tools on one disputed image, and only one flagged the edit the claimant described. It also notes that recycled old images are far more common than doctored ones.
- **Type:** Durable.
- **Source:** [Testing for Manipulation: A Case Study from Colombia](https://www.bellingcat.com/resources/2023/05/02/testing-for-manipulation-a-case-study-from-colombia/), 2023-05-02

### 6. Do not trust an AI-image detector on compressed images
- **What it does:** AI-image detectors do well on large originals but miss many compressed AI images, and compressed copies are what investigators usually have. Use a detector's verdict as one signal, never as proof.
- **Fits:** Searching with AI — and checking it. Could also go in Images & video.
- **Covered?:** No. The guide has no AI-image detection advice.
- **Type:** The lesson is durable. Tool: AI or Not (2023), whose site responds; the accuracy figures are from 2023 and newer detectors exist.
- **Source:** [Testing AI or Not: How Well Does an AI Image Detector Do Its Job?](https://www.bellingcat.com/resources/2023/09/11/testing-ai-or-not-how-well-does-an-ai-image-detector-do-its-job/), 2023-09-11

### 7. Use LLMs to narrow a geolocation, never to finish it
- **What it does:** Current multimodal models are good at naming the region or city in a photo, but they rarely get the exact spot and they state wrong answers confidently. Treat the model's answer as a search area to check yourself.
- **Fits:** Searching with AI — and checking it.
- **Covered?:** Partly. "Treat AI image identification as a lead, never a finding" covers the principle. Bellingcat's rounds of tests (2023, two in 2025, 2026) add specifics the guide lacks:
  - the account's chat history and social profile can bias the answer;
  - temporary features such as a seasonal fair ride pull models toward a more photographed look-alike place;
  - models handle coordinates badly;
  - performance can get worse with a new model version (GPT-5 against o4-mini-high).
- **Type:** Durable lesson. The model rankings are tool-specific and dated, so leave them out.
- **Sources:**
  - [Can LLMs Supercharge Geolocations? Our Tests Show Big Improvements But Humans Remain Key](https://www.bellingcat.com/resources/2026/10/22/can-llms-supercharge-geolocations-our-tests-show-big-improvements-but-humans-remain-key/), 2026-10-22
  - [Have LLMs Finally Mastered Geolocation?](https://www.bellingcat.com/resources/how-tos/2025/06/06/have-llms-finally-mastered-geolocation/), 2025-06-06
  - [LLMs Vs. Geolocation: GPT-5 Performs Worse Than Other AI Models](https://www.bellingcat.com/resources/2025/08/14/llms-vs-geolocation-gpt-5-performs-worse-than-other-ai-models/), 2025-08-14
  - [Can AI Chatbots Be Used for Geolocation?](https://www.bellingcat.com/resources/2023/07/14/can-ai-chatbots-be-used-for-geolocation/), 2023-07-14

### 8. Date a photo from details that change: signage, banners and storefronts
- **What it does:** List the features in a photo that change over time, such as shop signs, event banners, posters and construction. Then date them:
  - search the event or campaign named on a banner to find its exact date;
  - collect other people's dated uploads of the same façade to bracket when the signage changed.

  Use it to date an undated photo once you know where it was taken.
- **Fits:** Images & video, next to "Bound the date with dated comparison photos".
- **Covered?:** Partly. The guide compares vegetation and construction. This adds a checklist of changeable features and two moves:
  - a charity's banner at a stadium gave the exact launch day of its campaign;
  - visitors' photos of a Prague gallery's changing signage dated a photo posted by a Facebook account bearing the name "Ruslan Boshirov".
- **Type:** Durable.
- **Source:** [Chronolocation: Determining When a Photo was Taken Using Facebook, Google Street View and Assorted Tiny Details](https://www.bellingcat.com/resources/2023/05/08/chronolocation-determining-when-a-photo-was-taken-using-facebook-google-street-view-and-assorted-tiny-details/), 2023-05-08

### 9. Get the time from a shadow's length, even when you don't know the object's height
- **What it does:** The ratio of a shadow's length to the height of the object casting it gives the sun's altitude, and so the time of day. The real size of the object is not needed. Use it when shadow direction is unclear but the length can be measured. It works best with:
  - the object and its shadow side-on to the camera;
  - flat ground;
  - no fisheye lens.
- **Fits:** Geolocation & maps, next to "Chronolocate from shadows, and expect two answers".
- **Covered?:** Partly. The guide's method needs the object's height, read from the map. This one only needs the ratio.
- **Type:** Durable. Tool: SunCalc, already in the guide; the site responds.
- **Source:** [Unsure When a Video or Photo was Taken? How to Tell by Measuring the Length of Shadows](https://www.bellingcat.com/resources/2021/05/18/unsure-when-a-video-or-photo-was-taken-how-to-tell-by-measuring-the-length-of-shadows/), 2021-05-18

### 10. Use a known time and a shadow ratio to find where on Earth a photo could be
- **What it does:** If you know when a photo was taken and can measure an object against its shadow, the sun's altitude limits the possible locations to a ring around the globe. Use it to cut a global search down to a few countries.
- **Fits:** Geolocation & maps.
- **Covered?:** No. The guide only uses shadows to find the time at a known place.
- **Type:** Durable idea. Tool: Bellingcat ShadowFinder (2024); its GitHub repository responds.
- **Source:** [Chasing Shadows: Geolocate Images with Bellingcat's Shadow Finder Tool](https://www.bellingcat.com/resources/2024/08/22/shadow-geolocate-geolocation-locate-image-tool-open-source-bellingcat-measure/), 2024-08-22

### 11. Use the sun to rule out candidate spots and recover the camera's heading
- **What it does:** With a timestamp and a visible sun or shadows, the sun's bearing shows which way the camera faced. Candidate locations where the geometry cannot match can then be dropped. Use it when a timestamped clip shows the sun and you have several candidate spots.
- **Fits:** Geolocation & maps, with "Recover the camera's heading, then extend a line".
- **Covered?:** Partly. The guide recovers heading from landmarks, not from the sun.
- **Type:** Durable.
- **Source:** [Using the Sun and the Shadows for Geolocation](https://www.bellingcat.com/resources/2020/12/03/using-the-sun-and-the-shadows-for-geolocation/), 2020-12-03

### 12. Split clues into big-picture details and micro-details
- **What it does:** Big-picture details, such as building type, brick pattern or a distinctive staircase, tell you where to look. Micro-details, such as cracks, a no-smoking sign or the pattern of a drain, confirm a match. Use the first kind to search and the second to prove the match.
- **Fits:** Geolocation & maps.
- **Covered?:** Partly. "Geolocation is candidate checking…" says to check every cue but doesn't separate the two roles. The source is also a candidate worked case: placing a photo of a Russian missile-programming team at a Ministry of Defence building.
- **Type:** Durable.
- **Source:** [How we Geolocated a Photo of a Russian Missile Programming Team](https://www.bellingcat.com/resources/2022/10/28/how-we-geolocated-a-photo-of-a-russian-missile-programming-team/), 2022-10-28

### 13. Search the map for combinations of features
- **What it does:** Query OpenStreetMap for places where several tagged features sit within a set distance of each other, such as a fountain, tram tracks and a shop within 100 m. Use it when you know the country or region but nothing in the photo is unique on its own.
- **Fits:** Geolocation & maps.
- **Covered?:** No. OpenStreetMap appears only as a crowd-sourced layer in "Identify unlabelled sites…".
- **Type:** Durable idea. Tool: Bellingcat OpenStreetMap Search (2023) responds at osm-search.bellingcat.com. Overpass Turbo, which is my addition and not in the article, does the same job with a query language; its site responds.
- **Source:** [Finding Geolocation Leads with Bellingcat's OpenStreetMap Search Tool](https://www.bellingcat.com/resources/how-tos/2023/05/08/finding-geolocation-leads-with-bellingcats-openstreetmap-search-tool/), 2023-05-08

### 14. Grid the search area and record which squares you have checked
- **What it does:** Before scanning imagery, overlay a grid of squares (1 km by default) on the area. Mark each square as you clear it, so that you and any collaborators know what has been covered. Use it for any search by eye of a large area.
- **Fits:** Geolocation & maps, next to "Shrink the search area with reasoning before you scan by eye".
- **Covered?:** No.
- **Type:** Durable. Tool: Bellingcat Search Grid Generator (2024) responds at grid.bellingcat.com and exports KML for Google Earth or QGIS.
- **Source:** [Tracking Your Search: A Guide to the Grid Generator](https://www.bellingcat.com/resources/how-tos/2024/08/05/tracking-your-search-a-guide-to-the-grid-generator/), 2024-08-05

### 15. Match the skyline or ridgeline where there is no street imagery
- **What it does:** In mountains and remote areas, render a 3D panorama from candidate coordinates and overlay its ridgeline on the photo. Use it when Street View and Mapillary do not cover the area.
- **Fits:** Geolocation & maps. Also usable in Archives & the past for old landscape photos.
- **Covered?:** Partly. The guide uses horizon features but has no panorama-rendering method or tool.
- **Type:** Tool-specific. PeakVisor responds (2023 article). Some features are paid, and it works best on natural terrain.
- **Sources:** [More than Mountaineering: Using PeakVisor for Geolocation](https://www.bellingcat.com/resources/2023/07/13/more-than-mountaineering-using-peakvisor-for-geolocation/), 2023-07-13; [Using New Tech to Investigate Old Photographs](https://www.bellingcat.com/resources/2022/08/09/using-new-tech-to-investigate-old-photographs/), 2022-08-09

### 16. Use off-angle historical imagery to see building sides and tall thin objects
- **What it does:** Each satellite pass is shot at a slightly different angle from vertical. Stepping through Google Earth's historical imagery shows the sides of buildings, the true shape of landforms, and the shadows of power lines and masts that are invisible straight down. Use it when you need to match a ground-level view to overhead imagery.
- **Fits:** Geolocation & maps.
- **Covered?:** No. The guide uses the historical slider only for dating.
- **Type:** Durable. Tool: Google Earth Pro historical imagery is already in the guide as still working.
- **Source:** [How To Use Google Earth's Three Dimensional View: Feat. Syria, Yemen, Sudan](https://www.bellingcat.com/resources/how-tos/2019/03/05/how-to-use-google-earths-three-dimensional-view-feat-syria-yemen-sudan/), 2019-03-05

### 17. Check the claimed date of a satellite image against dated imagery
- **What it does:** Compare field rows, crop patterns and vegetation in a disputed satellite image with dated imagery of the same place. Use it when a government or party publishes satellite images with a claimed date.
- **Fits:** Geolocation & maps, or Verification & provenance.
- **Covered?:** Partly. "Use historical and dated imagery to establish when something changed" dates change on the ground, not a disputed image. Bellingcat used this method to show that Russian Ministry of Defence MH17 images labelled July were taken earlier. It also warns that Google Earth mosaics strips from different dates, so read the date of each strip.
- **Type:** Durable. The 2015 DigitalGlobe ImageFinder no longer exists, and the old discover.maxar.com address now redirects to Maxar's paid ordering site, so drop the vendor step.
- **Sources:** [Who to Trust, Google or the Russian MoD? A Guide to Verifying Google Earth Satellite Image Dates](https://www.bellingcat.com/resources/2015/06/05/google-earth-image-verification/), 2015-06-05; [How to Find Historical Imagery of Russia's Faked Satellite Photos](https://www.bellingcat.com/resources/2015/05/31/how-to-find-historical-imagery-of-russias-faked-satellite-photos/), 2015-05-31

### 18. Read fire damage from orbit, and give heat data its context
- **What it does:** Burnt villages show three signs in imagery: white ash patches where houses stood, blackened ground, and exposed foundations. Infrared views confirm the loss of vegetation. NASA FIRMS heat detections can point to where fighting or burning happened, but regular, planned and controlled fires produce the same signals. Use these together to document destruction in places you cannot reach.
- **Fits:** Geolocation & maps.
- **Covered?:** Partly. FIRMS has a tool note. The guide has no damage signs and no warning about routine fires.
- **Type:** Durable method. FIRMS and Copernicus Browser respond. Sentinel Hub EO Browser and Playground, used in the 2018 article, also respond, but the guide already names Copernicus Browser as the replacement.
- **Sources:**
  - [How to Identify Burnt Villages by Satellite Imagery — Case-Studies from California, Nigeria and Myanmar](https://www.bellingcat.com/resources/how-tos/2018/09/04/identify-burnt-villages-satellite-imagery%e2%80%8a-case-studies-california-nigeria-myanmar/), 2018-09-04
  - [Scorched Earth: Using NASA Fire Data to Monitor War Zones](https://www.bellingcat.com/resources/2022/10/04/scorched-earth-using-nasa-fire-data-to-monitor-war-zones/), 2022-10-04
  - [OSHIT: Seven Deadly Sins…](https://www.bellingcat.com/resources/2024/04/25/oshit-seven-deadly-sins-of-bad-open-source-research/) (sin 4, misreading routine events)

### 19. Use false colour and band ratios, then confirm against records
- **What it does:** Combining infrared bands, or computing ratios such as NDVI, shows mining, crop health and pollution that true-colour imagery hides. Before drawing a conclusion:
  - switch back to true colour to rule out clouds;
  - cross-check against licence or concession maps.

  Use it to detect land-use change and environmental harm.
- **Fits:** Geolocation & maps.
- **Covered?:** No. The guide has no spectral-band material.
- **Type:** Durable. Tools: Copernicus Browser, already noted in the guide.
- **Source:** [A Beginner's Guide to Seeing More With Satellite Imagery](https://www.bellingcat.com/resources/2025/01/10/satellite-imagery-bands-guide/), 2025-01-10

### 20. When optical imagery is cloudy or unavailable, use radar change detection
- **What it does:** Sentinel-1 radar sees through cloud and darkness. Bellingcat's damage map compares each pixel's radar return with a year-long pre-war baseline and flags a significant change as likely damage. It is probabilistic, so confirm with optical imagery. Use it to triage damage across a whole city or region.
- **Fits:** Geolocation & maps.
- **Covered?:** No.
- **Type:** Tool-specific and current (April 2026). The underlying method has been peer-reviewed. The tool's Earth Engine page responds.
- **Source:** [When Satellite Imagery Goes Dark: New Tool Shows Damage in Iran and the Gulf](https://www.bellingcat.com/resources/2026/04/07/tool-damage-assessment-destruction-sentinel-satellite-imagery-iran-us-gulf/), 2026-04-07

### 21. Link anonymous websites through shared tracking IDs
- **What it does:** Sites run by the same operator often share an analytics, ad or tag-manager ID in their page source. To use it:
  1. Search the ID in quotes, and in reverse-lookup services, to find sibling sites.
  2. Confirm each match in the page source yourself.
  3. Because Google retired Universal Analytics (UA-) IDs in 2023, look for old IDs in Wayback Machine copies of the pages.

  Use it to unmask a network of disinformation or front sites.
- **Fits:** People, organizations & specialized collections, next to "Unmask the backer of a site or group".
- **Covered?:** No. "Analytics" and "tracking code" do not appear in the guide.
- **Type:** Durable method, but the tools change often:
  - SpyOnWeb (2015, 2017) did not respond, so leave it out;
  - SameID, named in the 2015 article, responds;
  - DNSlytics and BuiltWith Relationships, which are my additions and not in the articles, respond;
  - Bellingcat's Wayback Google Analytics tool (2024) responds on GitHub.

  The newer GA4 (G-) and GTM IDs are harder to cross-match than the old UA codes.
- **Sources:**
  - [Using the Wayback Machine and Google Analytics to Uncover Disinformation Networks](https://www.bellingcat.com/resources/2024/01/09/using-the-wayback-machine-and-google-analytics-to-uncover-disinformation-networks/), 2024-01-09
  - [Unveiling Hidden Connections with Google Analytics IDs](https://www.bellingcat.com/resources/2015/07/23/unveiling-hidden-connections-with-google-analytics-ids/), 2015-07-23

### 22. Find out who processes a site's payments
- **What it does:**
  1. Go to the site's checkout, creating an account if the payment options are hidden behind sign-up.
  2. Open the browser's developer tools or page source and look for the payment provider's script domain, such as `js.stripe.com`.
  3. Search that domain to identify the processor.

  Mainstream processors ban many abusive services, so the processor is both a lead and a pressure point. Use it when an online service is making money from abuse.
- **Fits:** People, organizations & specialized collections.
- **Covered?:** No.
- **Type:** Durable.
- **Source:** [How to Get Started: Investigating Payment Gateways Online](https://www.bellingcat.com/resources/2024/03/26/how-to-get-started-investigating-payment-gateways-online/), 2024-03-26

### 23. Search for look-alike letters from another alphabet
- **What it does:** Officials have hidden tenders from searches by typing Latin letters that look identical to Cyrillic ones, so the words never match. Search such databases for words that mix two alphabets, or for every look-alike spelling. Use it on procurement and registry databases in languages written in Cyrillic, Greek or similar alphabets.
- **Fits:** People, organizations & specialized collections, or Query craft & operators.
- **Covered?:** Partly. "Expand names before searching: formal forms, aliases, scripts and OCR errors" covers scripts and OCR errors, but not deliberate mixed-alphabet spellings.
- **Type:** Durable. The article's Python scraper is optional.
- **Source:** [Corrupt Latin: How Orthography Revealed Corruption in Kyrgyzstan](https://www.bellingcat.com/resources/how-tos/2018/10/22/corrupt-latin-orthography-revealed-corruption-kyrgyzstan/), 2018-10-22

### 24. Read company filings, not just the company summary
- **What it does:** In the UK, Companies House gives free filing histories, including incorporation documents that name partners, and a monthly bulk list of all companies. OpenCorporates searches registries in many countries at once, and its API (free for public-benefit projects) maps networks of officers. Use these to identify who is behind a company.
- **Fits:** People, organizations & specialized collections.
- **Covered?:** Partly. "Use web search to find the portal, then search inside it" and "Mine the paperwork that projects are required to file" cover the approach. Neither registry has a tool note.
- **Type:** Tool-specific (2017, 2023). Companies House and api.opencorporates.com respond. Check OpenCorporates' current terms for free access.
- **Sources:** [Companies House: A Short Guide](https://www.bellingcat.com/resources/how-tos/2017/06/23/companies-house-short-guide/), 2017-06-23; [Following the Money: A Beginner's Guide to Using the OpenCorporates API](https://www.bellingcat.com/resources/2023/08/24/following-the-money-a-beginners-guide-to-using-the-opencorporates-api/), 2023-08-24

### 25. Full-text search of US company filings (EDGAR)
- **What it does:** EDGAR full-text search finds a name or phrase across US securities filings. The SEC's own interface cannot download all results at once, so Bellingcat built tools that save them in bulk and build financial profiles of companies. Use it to trace US-listed companies and the people around them.
- **Fits:** People, organizations & specialized collections.
- **Covered?:** No.
- **Type:** Tool note (2023). Bellingcat's EDGAR repository on GitHub responds. sec.gov refused the automated check (403), but it is an official service in daily use.
- **Source:** [New Tools Dig Deeper Into Hard-to-Aggregate US Corporate Data](https://www.bellingcat.com/resources/2023/12/18/new-tools-dig-deeper-into-hard-to-aggregate-us-corporate-data/), 2023-12-18

### 26. Search ad libraries for who is paying to reach whom
- **What it does:** Meta's Ad Library shows ads by advertiser or keyword, with spending details for political ads. Results default to ads running now, so switch to all ads to see past campaigns. Filter by platform and date, and export to CSV (a few exports a day). Use it to trace influence campaigns and who funds them.
- **Fits:** People, organizations & specialized collections.
- **Covered?:** No.
- **Type:** Tool note (2024). The library refused the automated check (403) but is in public use. Exporting needs a logged-in Facebook account.
- **Source:** [Tracking Harris and Trump's Ad Spending on Facebook and Instagram](https://www.bellingcat.com/resources/2024/11/04/us-presidential-election-trump-harris-meta-ads/), 2024-11-04

### 27. Track aircraft by registration, then add context
- **What it does:** An aircraft keeps a fixed registration and a factory serial number (MSN). Its call sign can change from flight to flight. To follow it:
  1. Look it up by registration or MSN rather than by call sign.
  2. Use several trackers and plane-spotter photo sites together, because each covers different aircraft and history. ADS-B Exchange can filter for military aircraft.
  3. Before reading meaning into a flight, check the routine explanations. Bellingcat cites online sleuths who misread a private flight as a baseball player joining a new team.

  Use it to document the movements of powerful people and armed forces.
- **Fits:** People, organizations & specialized collections, or Geolocation & maps.
- **Covered?:** Partly. The guide has a FlightAware/Flightradar24 tool note and "Reconstruct a moving observer's position from track data". It does not cover the identifiers or the warning about over-reading flights.
- **Type:** The identifiers and the warning are durable.
  - ADS-B Exchange responds. adsb.lol and airplanes.live, which are my additions and not in the articles, refused the automated check (403).
  - Bellingcat's Turnstone (March 2026) searches many flights across two areas at once. Its code is in the adsb-history repository on GitHub, which responds. The hosted version is access-on-request only.
- **Sources:**
  - [A Beginner's Guide To Flight Tracking](https://www.bellingcat.com/resources/how-tos/2019/10/15/a-beginners-guide-to-flight-tracking/), 2019-10-15
  - [Bellingcat's New Tool to Explore Historical and Spatial Flight Data](https://www.bellingcat.com/resources/2026/03/05/turnstone-flight-tracking-tool/), 2026-03-05
  - [OSHIT: Seven Deadly Sins…](https://www.bellingcat.com/resources/2024/04/25/oshit-seven-deadly-sins-of-bad-open-source-research/), 2024-04-25

### 28. Gather all video of an event, starting with livestreams
- **What it does:**
  1. Search livestream platforms first, filtering for "Live", because they carry the earliest footage of a protest or attack.
  2. Then search the event day's uploads using the words and hashtags locals use, in the local language (for example "sismo" and "CDMX" for a Mexico City earthquake).
  3. Reverse-search video thumbnails and stills to find the original upload of each clip.

  Use it after any major event you need to reconstruct.
- **Fits:** Images & video.
- **Covered?:** Partly. "Search video for moving things, processes and places you can't reach" covers searching video, but not finding every clip of one event.
- **Type:** Durable, but the 2017 platform list (Periscope and others) is out of date. Amnesty's YouTube DataViewer, which the 2017 video guide used, did not respond. The InVID-WeVerify plugin responds and also extracts thumbnails.
- **Sources:** [How to Conduct Comprehensive Video Collection](https://www.bellingcat.com/resources/how-tos/2017/10/17/conduct-comprehensive-video-collection/), 2017-10-17; [Advanced Guide on Verifying Video Content](https://www.bellingcat.com/resources/how-tos/2017/06/30/advanced-guide-verifying-video-content/), 2017-06-30

### 29. Read timestamps in the file names of uploaded photos
- **What it does:** Many Android cameras name photos by date and time (for example `PXL_YYYYMMDD_HHMMSS`), and photos uploaded to Google Maps keep those names behind the scenes. The name dates the photo and hints at the phone model. Use it to date reference photos for chronolocation.
- **Fits:** Images & video, under "Mine the file before searching the pixels".
- **Covered?:** Partly. The guide says to check the file name, but doesn't give these patterns or say where to find the names.
- **Type:** The file-name patterns are durable. Bellingcat Filename Finder, a 2024 Chrome extension, is still listed in the Chrome Web Store; whether it works with today's Google Maps was not checked.
- **Source:** [Discovering Clues Hidden in Google Maps Image Filenames](https://www.bellingcat.com/resources/2024/10/15/google-maps-image-filename-finder-tool/), 2024-10-15

### 30. Work in a language you don't read: glossary first, then OCR and translation
- **What it does:** Start with a background overview of the actors, then build a glossary of group, faction and place names in the original script. Search with the glossary terms, and use OCR plus machine translation on posters, banners and video text. Use it to collect conflict sources in Arabic or any other unfamiliar language.
- **Fits:** Query craft & operators, near "Search in the language and on the country domain of the place".
- **Covered?:** Partly. The guide covers local-language searching and "Read unfamiliar scripts and symbols with recognisers, then confirm with people". It lacks the step of building a glossary of names before you search.
- **Type:** Durable.
- **Source:** [How to Collect Sources from Syria If You Don't Read Arabic](https://www.bellingcat.com/resources/how-tos/2018/07/10/how-to-collect-sources-from-syria-if-you-dont-read-arabic/), 2018-07-10

### 31. On censored internets, search domestic platforms and expect deletions
- **What it does:** In China, foreign platforms are blocked, and sensitive records, such as Xinjiang documents and some business registry entries, have been purged since about 2017. The best sources are domestic platforms such as Xiaohongshu (Rednote), which by the end of 2024 handled about half as many searches as Baidu. Archive whatever you find at once. Use this for research on China and other heavily censored countries.
- **Fits:** People, organizations & specialized collections, or Archives & the past.
- **Covered?:** No. China and Chinese platforms are not mentioned.
- **Type:** Durable principle. Xiaohongshu responds (it redirects to rednote.com). The 2023 article notes that the mainland versions of many Chinese platforms need a Chinese phone number, which is tied to the user's real identity, so researchers face an anonymity cost.
- **Sources:** [Mining China's 'Little Red Book' for Open Source Gold](https://www.bellingcat.com/resources/2026/04/20/xiaohongshu-rednote-open-source-guide/), 2026-04-20; [The Challenges of Conducting Open Source Research on China](https://www.bellingcat.com/resources/2023/04/18/china-challenges-open-source-osint-social-media/), 2023-04-18

### 32. Don't let your research tip off the subject
- **What it does:** Messaging apps fetch a preview of any link you paste. That request comes from the app's servers and can show a site's owner that their site is being discussed. Avoid pasting target URLs into chats, and use the private-viewing settings on platforms that show who viewed a profile. Use it when your subject may be watching for investigators.
- **Fits:** Sensemaking & the research process, or the core habits.
- **Covered?:** No. The guide has no material on operational security.
- **Type:** Durable. Bellingcat's LinkedIn guide also suggests alias accounts, which the guide itself says breaks LinkedIn's terms of service, and an email-lookup URL that is widely reported as discontinued (not checked here). Leave both out. Keep only LinkedIn's private viewing mode.
- **Sources:** [How To Blow Your Online Cover With URL Previews](https://www.bellingcat.com/resources/how-tos/2019/01/04/how-to-blow-your-online-cover-with-url-previews/), 2019-01-04; [Bellingcat's Invitation Is Waiting For Your Response: An Investigative Guide To LinkedIn](https://www.bellingcat.com/resources/how-tos/2019/03/21/bellingcats-invitation-is-waiting-for-your-response-an-investigative-guide-to-linkedin/), 2019-03-21

### 33. Decode licence-plate formats
- **What it does:** Plate colour and format encode the vehicle type and the issuing body. In Russia, for example:
  - black plates are military and state-security vehicles;
  - blue plates are police;
  - on white, red, blue and yellow plates the last two digits are the region code.

  Use it to attribute vehicles in conflict footage. A military plate will not identify the owner, but it can show which ministry or branch is moving equipment.
- **Fits:** Images & video.
- **Covered?:** No. "Harvest every legible string" covers reading text but not decoding plates.
- **Type:** The idea is durable. The formats differ by country, so cite the method rather than tables.
- **Source:** [Tracking Russian Military Vehicles on the Move](https://www.bellingcat.com/resources/how-tos/2022/02/08/tracking-russian-military-vehicles-on-the-move/), 2022-02-08

### 34. Interpret a symbol by asking what it is, where it appears and what the poster meant
- **What it does:** Symbols used by extremists are often ambiguous or ironic, and many have innocent uses. Search the symbol and its variants, look at where else it appears, and read what the poster says around it before calling it extremist. Use it when you are reporting on extremist imagery.
- **Fits:** Images & video, near "When image matching fails, describe it in words, then search the category".
- **Covered?:** Partly. The guide finds symbol catalogues but doesn't cover reading intent.
- **Type:** Durable.
- **Source:** [How (Not) To Interpret Far-Right Symbols](https://www.bellingcat.com/resources/2023/04/04/how-not-to-interpret-far-right-symbols/), 2023-04-04

### 35. Measure from a reference object in the same plane
- **What it does:** Size estimates only hold if the reference object meets three conditions:
  - it is in the same image as the object you are measuring;
  - it is at the same distance and angle from the camera;
  - its size is known independently.

  Check the measuring tool against something you can measure yourself; Google Earth's ruler gave 0.99 m for a 1 m tile.
- **Fits:** Images & video, under "Measure using a known object in the frame".
- **Covered?:** Mostly covered. The additions are the same-plane rule and calibrating the ruler.
- **Type:** Durable.
- **Source:** [Measuring Up: How to Calculate the Size of Objects in Open Source Material](https://www.bellingcat.com/resources/2023/09/07/measuring-up-how-to-calculate-the-size-of-objects-in-open-source-material/), 2023-09-07

---

## Considered and left out

These are listed so the same ground isn't covered twice.

- **Already covered:**
  - Reverse-search engine comparison, with Yandex as the strongest (2019): "Run the same image through several engines" already covers it.
  - Retracing a 1900s street with National Library of Scotland maps (2024): the guide already has an NLS tool note.
  - Locating the floor in a skyline photo (2024 Dubai case): an existing skyline worked case already covers it. Its extra trick, finding true eye level by extending perspective lines, could go into that case.
- **Ethics or terms-of-service problems:**
  - Phone contact-book apps such as TrueCaller and GetContact (2019): using them means uploading your own contacts, and they expose third parties' data.
  - Russian face-search sites (2019).
  - Alias LinkedIn profiles.
- **Tools that are gone or did not respond:**
  - Panoramio (shut down in 2017). The same 2015 series scraped Wikimapia, which still responds and is already in the guide;
  - SpyOnWeb and Amnesty's YouTube DataViewer, which did not respond to one request each on 2026-12-03;
  - not checked, but widely reported as discontinued: the LinkedIn email-lookup URL, TweetDeck and Twitter geofenced search (2019, 2021), and Google's cache view.
- **Too specialised for a search guide:** weapons and munitions identification; chemical-agent guides; internet routing (BGP/ASN) analysis of a sanctioned bank (2024); cryptocurrency tracing (2019); dark-web scraping (2016).
- **Method or wellbeing rather than search:** building a machine-learning classifier for civilian-harm posts (2026). Its lesson, check the classifier's output by hand, is already covered by "Audit batch output: check the first rows and a random sample". Material on vicarious trauma and recognising sexual and gender-based violence (2018, 2022, 2023) matters to the audience but does not teach a search method. It could become a short note on researcher wellbeing.

---

## How these could be integrated

**New techniques.** About 20 of the entries could go in as new or extended techniques:
- **Verification & provenance:** 1, 3, 4, 5.
- **Images & video:** 8, 28, 29, 33, 34. Extend "Measure using a known object in the frame" with 35.
- **Geolocation & maps:** 9–19. This would be the largest addition. To keep the chapter manageable, 18–20 (fire damage, spectral bands, radar change detection) could go under one technique: "Read the ground with more than true colour, then confirm".
- **People, organizations & specialized collections:** 21–27 and 31.
- **Searching with AI — and checking it:** 6 and 7.
- **Query craft & operators:** 23 and 30.
- **Sensemaking & the research process, or the core habits:** 32 (operational security). The guide has no material on it yet.

**New tool notes.** Each would carry the article date and a status chip, re-checked on the day they are added. All responded on 2026-12-03, except Meta Ad Library and EDGAR, which refused the automated check but are in daily public use:
- archive.today;
- Bellingcat Auto Archiver (stable release covered in August 2025);
- Bellingcat OpenStreetMap Search, Search Grid Generator and ShadowFinder;
- PeakVisor;
- the Iran Conflict Damage Proxy Map;
- Companies House, OpenCorporates and EDGAR full-text search;
- Meta Ad Library;
- ADS-B Exchange and its community alternatives, and Turnstone;
- tracking-ID lookups (DNSlytics, BuiltWith) and Wayback Google Analytics;
- InVID-WeVerify.

Leave out SpyOnWeb, Amnesty DataViewer and Panoramio.

**Possible new worked cases.** These follow the challenge → wrong first move → key step → path → lesson pattern. Bellingcat articles are case studies rather than puzzles, so each would need recasting as a challenge:
- **Lake Chad "scorched earth"** (2020): a burn-detection layer fires over water on quiet dates. The lesson is to test the tool on control dates. This is the strongest candidate.
- **The ECHR vehicle number** (2023): a "doctored photo" claim was answered with 2014 archived copies, which showed the soldier had edited his own photo. The lesson is to archive at the moment you first see the material.
- **Colombian "edited" guerrilla photo** (2023): 13 forensic tools give 13 different answers. The lesson is to look for an innocent explanation and an earlier copy before calling an image manipulated.
- **Prague gallery signage** (2023): visitors' dated photos bracket when a sign changed. The lesson is to date a photo from things that change.
- **Missile-programming team photo** (2022): big-picture details find the building, micro-details confirm it.

**Citations.** This is no longer an open decision. On 2026-12-03 `CLAUDE.md` was updated to say the user approved Bellingcat as a second source. `scripts/check_citations.py` now checks Bellingcat links against `data/bellingcat_sources.json` (a list of `{"url", "title", "published"}`), and `site/src/build.py` already labels those links. That allowlist file does not exist yet. Until it is created, the checker will fail on any Bellingcat citation added to `lessons.md`. Each entry above gives the exact URL, title and publication date needed for the allowlist.

Two smaller points:
- the checker normalises Bellingcat URLs to the `www.` host with a trailing slash;
- one URL (entry 18, burnt villages) contains an encoded invisible character (`%e2%80%8a`). Keep it exactly as given, or the link will break.
