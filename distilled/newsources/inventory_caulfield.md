# Inventory: Mike Caulfield, *Web Literacy for Student Fact-Checkers* and SIFT (key: `caulfield`)

Reviewed 2026-12-06. All teachings below are paraphrased. The guide was grepped (`distilled/lessons.md`) for each item; existing technique titles are quoted exactly.

## Source documents

### 1. *Web Literacy for Student Fact-Checkers* (book)

- **Title:** Web Literacy for Student Fact-Checkers
- **Author / publisher:** Michael A. Caulfield. Published on Pressbooks; written for the American Association of State Colleges and Universities' (AASCU) Digital Polarization Initiative (book pp. 44, 85, 193; author's publications page, https://hapgood.us/media/).
- **Canonical URL:** https://pressbooks.pub/webliteracy/ (current Pressbooks home). **Not accessible from this session:** pressbooks.pub returned HTTP 403 from the site; the older address webliteracy.pressbooks.com failed at the proxy CONNECT (502, the host appears not to resolve or is blocked for this session). I did not try to get around either.
- **Copy actually read:** the author's own PDF export, posted on his blog on 30 August 2019 ("Web Literacy for Student Fact-Checkers PDF", https://hapgood.us/2019/08/30/web-literacy-for-student-fact-checkers-pdf/), file https://hapgood.us/wp-content/uploads/2019/08/web-literacy-for-student-fact-checkers-1567184081.pdf. PDF metadata: Creator "Pressbooks 5.9.1", 270 PDF pages. Saved as `raw/caulfield/webliteracy.pdf` and `.txt`. (The Open Textbook Library listing points to Dropbox copies; I did not use them because they are not the author's or publisher's own copy.)
- **Publication date as printed:** no date is printed in the PDF. The author's blog post "Web Literacy for Student Fact-Checkers Is Out" is dated 13 February 2017 (https://hapgood.us/2017/02/13/web-literacy-for-student-fact-checkers-is-out/), and his publications page says it was released in February 2017. The PDF I read is the August 2019 export. Cite as 2017, and say the page numbers are those of the 2019 PDF export.
- **Format:** PDF (Pressbooks export), with figures (mostly screenshots of third-party pages).
- **Licence as printed (PDF p. 4, copyright page):** "Web Literacy for Student Fact-Checkers by Michael A. Caulfield is licensed under a Creative Commons Attribution 4.0 International License, except where otherwise noted." The figures are screenshots of other people's pages and posts, so do not reuse them; paraphrase the text as usual.
- **Citable unit:** printed page numbers (roman front matter, then arabic 1–260). **PDF page = printed page + 10**, confirmed with `pdftotext -f N -l N` on PDF pp. 47, 57, 70, 101, 171, 189, 212 (printed 37, 47, 60, 91, 161, 179, 202). Suggested citation: `[Caulfield, Web Literacy for Student Fact-Checkers, 2017, p. N](https://hapgood.us/wp-content/uploads/2019/08/web-literacy-for-student-fact-checkers-1567184081.pdf#page=M)` with M = N + 10. Note: `scripts/check_citations.py` currently strips `#page=` fragments only for ohchr.org, aljazeera.net and oup.com, so hapgood.us would need adding there (or the allowlist would need one entry per fragment).
- **Size:** 270 PDF pages; about 26,000 words of extracted text; 49 chapters in six parts (Four Moves and a Habit; Look for Previous Work; Go Upstream; Read Laterally; Field Guide; Accessibility).
- **Version note:** this export still uses the original 2017 "four moves" (check for previous work, go upstream, read laterally, circle back; pp. 5–6), not the 2019 SIFT names.

### 2. "SIFT (The Four Moves)" (blog post)

- **Title:** SIFT (The Four Moves)
- **Canonical URL:** https://hapgood.us/2019/06/19/sift-the-four-moves/
- **Author / publisher:** Mike Caulfield, on his blog *Hapgood*.
- **Publication date as printed:** June 19, 2019.
- **Format:** HTML blog post (about 1,000 words in the body; then over 500 comments, not used). Saved as `raw/caulfield/sift.html` / `sift.txt`.
- **Licence as printed (foot of the post):** "This work is licensed under a Creative Commons Attribution 4.0 International License."
- **Citable unit:** the post URL (no page numbers; sections headed Stop / Investigate the source / Find better coverage / Trace claims, quotes, and media back to the original context / It's about REcontextualizing).
- **Licence check summary:** the user's note (CC BY 4.0) is confirmed for both documents as printed.

---

## Candidate teachings

### A. SIFT and the habit

**A1. Treat a strong emotional reaction as a signal to check.**
- **Teaching:** When an item makes you angry, delighted, vindicated or proud, that reaction is the cue to stop and verify before you use or pass it on. Material that stirs strong feelings spreads fastest, and people who want to mislead exploit this. The SIFT "Stop" move asks you not to read or share an item until you know what it is.
- **Location:** book pp. 7–9 (printed); SIFT post, section "Stop".
- **Status vs the guide:** NEW. "emotion" appears only in the wellbeing chapter; no technique says that one's own reaction is a verification trigger. Consistent with the Protocol's emphasis on recognising cognitive bias (not re-checked page by page here).
- **Durability:** durable.
- **Where it would land:** Verification & provenance › `#### Check the claim`. New technique: **"Check hardest the claims you most want to be true."**
- **Draft text:** Check a claim most carefully when it makes you feel strongly. Anger, delight or a sense of being proved right makes people skip verification. Caulfield notes that content which stirs strong emotion spreads fastest on social networks, and that people who want to mislead use this. So when an item gives you that reaction, stop. Find out what the item is and where it came from before you rely on it or pass it on. [Caulfield, 2017, pp. 7–9]; [SIFT (The Four Moves), 2019]

**A2. Stop when you are lost, and match the depth of checking to the purpose.**
- **Teaching:** The second meaning of "Stop": when you notice you are following tangents, pause and recall what you set out to find. Decide how deep the check must go; a quick reputation check suffices for some purposes, while research of your own needs claim-by-claim verification. The book's fourth move, "circle back", says to restart with what you now know, using new search terms.
- **Location:** SIFT post, section "Stop"; book pp. 5–6 ("Circle back").
- **Status vs the guide:** OVERLAP with "Decide when to stop, and record why you stopped" and "Work out why a search is hard before choosing what next"; also "When stuck, remove terms". Adds a citation-worthy point: decide the depth needed by the purpose. For investigators the purpose is usually evidence, so the depth is always the full one (see Conflicts).
- **Durability:** durable.
- **Where it would land:** Sensemaking & the research process › `#### Frame the question` › extend "Decide when to stop, and record why you stopped".
- **Draft text:** When you notice you are following side issues, stop and remind yourself what you set out to find. Then decide how deep the check must go. Caulfield contrasts a quick check of whether a publication is reputable with research that checks each claim in an article. Work that may become evidence needs the second kind. [SIFT (The Four Moves), 2019]

**A3. When the claim matters more than the item, look for the best coverage of the claim.**
- **Teaching:** Sometimes you do not care about the particular article or video that reached you, only about whether its claim is true. Then set that item aside and search for the most reliable and thorough reporting or analysis of the claim, and scan several sources to see whether experts agree or disagree.
- **Location:** SIFT post, section "Find better coverage".
- **Status vs the guide:** Partial OVERLAP with "Search for evidence against the claim" and "Confirm a fact through independent routes". Neither says to drop the source that reached you and start from the best source on the topic. Citation-worthy as a short addition.
- **Durability:** durable.
- **Where it would land:** Verification & provenance › `#### Check the claim` › extend "Search for evidence against the claim" (or a new technique **"Set aside the item that reached you and find the best source on its claim."**).
- **Draft text:** Sometimes the item that reached you matters less than the claim it makes. Then you do not need to investigate that item first. Set it aside and search for the most reliable and detailed coverage of the claim. Read several sources to see whether experts agree or still disagree. [SIFT (The Four Moves), 2019]

**A4. SIFT as a whole: four moves to rebuild lost context.**
- **Teaching:** The four moves (Stop; Investigate the source; Find better coverage; Trace claims, quotes and media to the original context) share one aim: rebuilding the context that the web strips away (who is speaking, whether a claim is accepted, and the original frame of a quote, video or finding).
- **Location:** SIFT post, sections "It's about REcontextualizing" and "Trace claims…".
- **Status vs the guide:** OVERLAP. Core habit 1 "Check provenance before you believe a claim"; "Read laterally to learn who is behind a source"; "Trace every claim back to whoever first recorded it"; "Separate a borrowed image from the claim it illustrates". The examples (a clipped fight video; a caption that misleads; a medical claim that the cited paper may not support) are already covered by the guide's own examples.
- **Durability:** durable.
- **Where it would land:** possibly one sentence in the Verification chapter intro, or a link from habit 1. No new technique.

### B. Go upstream

**B1. On a site you trust, check who actually produced the piece: syndicated and sponsored content.**
- **Teaching:** A news site can carry wire-agency stories (for example Associated Press stories on the New York Times site); evaluate the agency, not the host. Syndicated stories are often licensed for a few weeks and then removed from the host site, so a story vanishing from a site is not in itself evidence of suppression. Sponsored content can sit among a reputable outlet's articles: in one example an in-depth piece on InfoWorld was by a Hewlett Packard vice-president, with no editorial oversight by the magazine.
- **Location:** book pp. 29–31 (sponsored content), 35–37 (syndication).
- **Status vs the guide:** NEW. No match for "syndicat", "sponsored content", "native ad" or "advertorial". "Open the study behind the headline" covers study sponsors only.
- **Durability:** durable (the arrangement of wire content and sponsored labels varies by site).
- **Where it would land:** Verification & provenance › `#### Trace the source`. New technique: **"Check who produced a piece, not just which site carries it."**
- **Draft text:** A page on a reputable news site may not be that outlet's own work. Caulfield's example is the New York Times site, which shows Associated Press stories with an AP label. To judge such a story, judge the Associated Press, not the Times. Wire stories are often shown for only a few weeks and then removed, so a missing story is not in itself a sign that it was buried. Look also for a "sponsored" label. In another of his examples, an in-depth article on the InfoWorld site was written by a Hewlett Packard vice-president without InfoWorld's oversight. [Caulfield, 2017, pp. 29–31, 35–37]

**B2. For a local event, go to the local outlet.**
- **Teaching:** Getting "upstream" means getting closer to the event in time and also in place. Local reporters are more likely to get local facts right and to ask whether a claim is even possible. Find which outlets cover the place (e.g. a search for the town plus "local affiliate"), then search their site. In results, read the URLs: a path such as `news/local/` on a station's site is a good sign. In the book's example, the first downstream report put a photo in Portland, Oregon; the local Maine station's page showed it was taken in Biddeford, Maine, and named the photographer. In another, the local Hawaii news service was the one outlet that checked whether lava could set shoes alight, and found an accelerant had been used.
- **Location:** book pp. 43, 46–49 (Biddeford), 60–61 (Hawaii News Now), 63, 67–68, 70–72 (Stockton).
- **Status vs the guide:** Partial OVERLAP: "Limit the search to the authoritative or local domain" (site: on a local newspaper), "Prepare your sources before a crisis breaks" (list local outlets), "Use local and offline sources" (archives). None states the "go local to get upstream" step or the URL-path cue. NEW as a technique for current events.
- **Durability:** durable (URL patterns vary by site).
- **Where it would land:** Verification & provenance › `#### Trace the source`. New technique: **"For a local event, find the local outlet's report."**
- **Draft text:** For a local event, look for the report by a local outlet. Local reporters know the area and are more likely to get local facts right. First find which outlets cover the place, then search their sites. In the results, read the web addresses: a path such as `news/local/` suggests the outlet's own local reporting. In one of Caulfield's examples, a viral photo was first reported as taken in Portland, Oregon. A Maine TV station's local news page showed it was taken in Biddeford, Maine, and named the photographer. Local news can still be wrong, but it is a cleaner starting point than coverage of coverage. [Caulfield, 2017, pp. 46–49, 70–72]

**B3. "Via", missing credits and the end of the article.**
- **Teaching:** A page that says it got a story "via" another site is not the source; follow the credit. News outlets often leave rival outlets out of the chain, so the path a story reports can skip the outlet that actually made it spread (the Biddeford photo became viral through a local CBS affiliate that later reports did not mention). Headlines can overstate; read the original article to the end, where updates may change the story (the lava photo's source article carried an addendum reporting that the fire was staged with an accelerant).
- **Location:** book pp. 49–50, 58–60.
- **Status vs the guide:** OVERLAP with "Trace every claim back to whoever first recorded it" and "Map how your sources relate and who makes the claim"; "Check whether the source is satire or a spoof" already says to read notes at the foot of a page. Citation-worthy additions: outlets omit rivals from the chain; check updates and addenda at the end of the original article.
- **Durability:** durable.
- **Where it would land:** extend "Map how your sources relate and who makes the claim" (Verification › `#### Trace the source`).
- **Draft text:** Do not trust the chain of credit that a story reports about itself. News outlets often leave rival outlets out of it. In one of Caulfield's examples, later reports of a viral photo did not mention the local CBS station whose post had made it spread. When a page says it got a story "via" another site, go to that site. Read the original article to the end, because an update there can change the story. [Caulfield, 2017, pp. 49–50, 58–60]

**B4. Date-filter image-search results to get past later compilations.**
- **Teaching:** After a reverse image search, restrict results to an older date range and swap the engine's suggested phrase (e.g. "birds attacking people", typical of slideshow titles) for a plain noun ("bird"). Originals are rarely on compilation pages, which come later in the viral cycle. Adjust the end year until the results are about the specific photo.
- **Location:** book pp. 63–69.
- **Status vs the guide:** OVERLAP with "Limit by time" (moving the date window in image search) and "Add words to the image search". Citation-worthy detail: replace compilation-style phrases with a plain noun. The specific Google "Tools › Time › Custom range" steps and the 2009–2010 starting year are tool-specific (2017); Google's image search has since moved to Lens.
- **Durability:** strategy durable; steps tool-specific (2017).
- **Where it would land:** extend "Limit by time" (Query craft › `#### Use operators`).

**B5. Find the original broadcast behind a doctored clip in TV caption archives.**
- **Teaching:** The Internet Archive's TV News Archive searches the captions of major news programmes aired since 2009. A search for a distinctive phrase from a suspect video found the original ABC broadcast, which showed that the image the speaker was pointing to had been swapped. Such archives are not indexed by general web search.
- **Location:** book pp. 177–179.
- **Status vs the guide:** OVERLAP with "Search transcripts to find what was said in audio and video" (which covers podcasts and YouTube transcripts, not broadcast TV captions). Adds a citation-worthy collection and example.
- **Durability:** tool-specific (2017); TV News Archive believed still online but not checked in this session.
- **Where it would land:** Images & video › `#### Video and audio` › extend "Search transcripts to find what was said in audio and video".
- **Draft text:** For words spoken on television news, search a TV caption archive. In 2017 the Internet Archive's TV News Archive let users search the captions of major news programmes aired after 2009. Caulfield used it to check a video that seemed to show Donald Trump calling a photo of the Hajj pilgrimage a "sea of love". A search for the phrase found the original ABC broadcast, in which Trump was talking about his inauguration crowd, so the picture in the video had been swapped. General web search does not index these archives. [Caulfield, 2017, pp. 177–179]

### C. Read laterally and judge the source

**C1. Lateral reading and the `-site:` search.**
- **Teaching:** Leave an unfamiliar site and see what others say about it; search the domain while excluding the site's own pages (`baltimoregazette.com -site:baltimoregazette.com`). Lateral readers also look at pages that link to the site.
- **Location:** book pp. 81–83, 89–92.
- **Status vs the guide:** OVERLAP, exact: "Read laterally to learn who is behind a source" and "Find out who backs a site or group" (both give the `-site:` search). Not citation-worthy beyond a possible extra citation for the term "lateral reading" (Caulfield credits the phrase to Sam Wineburg's Stanford team, p. 82).
- **Durability:** durable.

**C2. WHOIS: masking is normal, but the registration date still tells you something.**
- **Teaching:** Privacy masking services hide most owners, so a masked record is not suspicious in itself; the registration date cannot be hidden and shows whether a site is old or newly set up. A site posing as an established local newspaper whose domain was registered a year earlier is a warning sign.
- **Location:** book pp. 93–95, 195–198.
- **Status vs the guide:** OVERLAP with "Read laterally to learn who is behind a source" (domain registration), "Check a domain's ownership history, not just its old pages" and "Trace suspicious infrastructure, and never use the lure" (RDAP registration date). Small citation-worthy detail: an "established" outlet with a new domain. The named tools (ICANN lookup, Domain Dossier) are 2017 tool notes; not checked.
- **Durability:** durable principle; tools tool-specific (2017).
- **Where it would land:** extend "Read laterally to learn who is behind a source" with one sentence, if wanted.

**C3. Judge a source by process, expertise and aim (incentives to be accurate).**
- **Teaching:** Following Wikipedia's reliable-source guidelines, judge a source by its process (does it verify and correct?), its expertise (researchers, professionals with domain knowledge, specialist reporters) and its aim (what incentives it has to get facts right: an opinion column loses little for an error; a scientist can lose a career). Prefer sources whose business model, reputation and history give strong incentives to be accurate.
- **Location:** book pp. 85–88.
- **Status vs the guide:** NEW as stated. "Rate the source and the information separately" covers reliability of the provider in Protocol terms but not these three criteria or the incentive test.
- **Durability:** durable.
- **Where it would land:** Verification & provenance › `#### Trace the source`, next to "Rate the source and the information separately". New technique: **"Ask what a source has to lose if it gets the facts wrong."**
- **Draft text:** To judge a source, look at three things. First, its process: does it check facts and publish corrections? Second, its expertise: do its authors know the field, as researchers or as working professionals? Third, its aim: what does it lose if it gets a fact wrong? Caulfield contrasts an opinion columnist, who loses little for an error, with a scientist, whose career a retracted paper can end. Prefer sources with strong reasons to be accurate. [Caulfield, 2017, pp. 85–88]

**C4. For a fact, judge a news outlet on its accuracy record, not its slant.**
- **Teaching:** Separate news gathering (finding and checking facts) from news analysis (the story built on them). Bias mostly shows in the analysis: what is covered, whom reporters talk to, how facts are arranged. To source a fact, ask about the outlet's record of accuracy. Signs of a trustworthy outlet: resources for accuracy and corrections, transparency (opinion labelled, conflicts disclosed, sources named and linked), trained reporters; consider agenda last, since bias is easy to see in those you disagree with. Major papers still fail (the book cites Knight Ridder outperforming the New York Times on pre-Iraq-war intelligence).
- **Location:** book pp. 121–125, 127–129.
- **Status vs the guide:** NEW (only one "corrections"/"record of accuracy" hit, not on this point). Related to "Rate the source and the information separately" and "Prepare your sources before a crisis breaks".
- **Durability:** durable.
- **Where it would land:** Verification & provenance › `#### Trace the source`. New technique: **"For a fact, judge an outlet by its accuracy record, not its slant."**
- **Draft text:** When you need a fact from a news outlet, ask about its record of accuracy, not its political slant. Caulfield separates news gathering, which finds and checks facts, from news analysis, which builds a story from them. Slant shows mostly in the analysis. Signs of careful news gathering include staff and processes for checking and correcting, opinion pieces labelled as opinion, disclosed conflicts of interest, and named sources. Major papers still fail: he notes that before the Iraq war the Knight Ridder agency reported on faulty intelligence more reliably than the New York Times. [Caulfield, 2017, pp. 121–125, 128–129]

**C5. Decide who the experts are before you search.**
- **Teaching:** Before searching a contested question, decide which body you would accept as expert (for a health question, perhaps a national health institute or the WHO), then look up what it says. Choosing experts after seeing results tends to favour those who agree with you.
- **Location:** book p. 119 (also pp. 115–118, worked through with the National Cancer Institute).
- **Status vs the guide:** OVERLAP with core habit 4 "Choose the collection before the query" and "Prepare your sources before a crisis breaks"; neither frames it as a guard against confirmation bias. Citation-worthy.
- **Durability:** durable.
- **Where it would land:** Sensemaking › `#### Weigh the evidence`, extending "Look for the competing explanation", or Query craft › `#### Choose the words`, extending "Keep your assumptions out of the first query".
- **Draft text:** Before you search a disputed question, decide whose expertise you would accept. Then find out what that body says. If you choose your experts after you see the results, you will tend to trust the ones who agree with you. [Caulfield, 2017, p. 119]

**C6. Check the venue, type and author of a cited study.**
- **Teaching:** Quick, elimination-only checks on research cited for a claim: is the venue a peer-reviewed journal (a society's magazine is not; the book's Europhysics News example)? Does the journal have any recognised standing (impact factor used only to screen out, never to rank)? Is the item original research or a review, or only a short letter or comment? Does the author publish in the field of the claim (Google Scholar profile; expertise in obesity is not expertise in opioids)? Citation counts show that experts have read and discussed a paper, not that it is right; 40 citations is a lot in most fields.
- **Location:** book pp. 101–108, 111–113, 165.
- **Status vs the guide:** Partial OVERLAP with "Open the study behind the headline" (methods, sample, funders) and "Open every citation and check it supports the claim". The venue/type/author-field checks are NEW.
- **Durability:** durable (impact-factor display in Google panels is tool-specific, 2017).
- **Where it would land:** Verification & provenance › `#### Check the claim`, extending "Open the study behind the headline", or a new technique **"Check where a cited study was published and what kind of paper it is."**
- **Draft text:** When a claim rests on a study, check three things quickly. First, check that it appeared in a peer-reviewed journal. Caulfield's example is Europhysics News, cited as a journal, which is a physics society's magazine. Second, check what kind of paper it is: new research, a review of many studies, or only a short letter or comment. Third, check that the author publishes in the field of the claim, for example in Google Scholar. These checks can rule a source out. They cannot show that a paper is right. [Caulfield, 2017, pp. 101–108, 111–113]

**C7. Summarise the weight of research, not the newest study.**
- **Teaching:** New studies do not "replace" old ones; evidence accumulates, and findings consistent with earlier work are usually more trustworthy than surprising ones. Report the state of research and the majority and significant minority views, using reviews and authoritative summaries rather than single studies. "You are often not a person in a position to know."
- **Location:** book pp. 99, 109–111, 115–118.
- **Status vs the guide:** OVERLAP with "Look for the competing explanation" (report competing explanations; do not present them as consensus). Adds: prefer reviews and summaries over single studies. Citation-worthy as one sentence.
- **Durability:** durable.
- **Where it would land:** extend "Look for the competing explanation" (Sensemaking › `#### Weigh the evidence`).

**C8. Test an organisation for astroturfing.**
- **Teaching:** Astroturfing means corporate or wealthy outside backers presenting a campaign as a local grassroots one through front groups. Ask who funded it, who founded it (and where), and what interest they have in the outcome. It is a sliding scale; what matters most is whether the group's reality matches the story it tells about itself.
- **Location:** book pp. 173–174.
- **Status vs the guide:** OVERLAP with "Find out who backs a site or group" (front groups) and the worked case on the Environmental Policy Alliance. The three questions and the "does reality match the story" test are a citation-worthy addition.
- **Durability:** durable.
- **Where it would land:** extend "Find out who backs a site or group" (People, organizations › `#### Websites and infrastructure`).
- **Draft text:** To test whether a "grassroots" group is a front for outside interests, ask three questions. Who funds it? Who founded it, and where? What does it stand to gain from the outcome it campaigns for? Caulfield calls this a sliding scale rather than a yes-or-no test. What matters most is whether the group's reality matches the story it tells about itself. [Caulfield, 2017, pp. 173–174]

**C9. Treat promoted posts as ads and trace who paid.**
- **Teaching:** A promoted post reaches you because someone paid, not because someone you follow shared it. Find the organisation behind it and what others say about it (the book's example traced a medicines campaign group to pharmaceutical-industry ties via NPR).
- **Location:** book pp. 205–208.
- **Status vs the guide:** OVERLAP with "Search ad libraries for who pays and whom ads target". Not citation-worthy beyond that; the example is US-specific and the platform has changed.
- **Durability:** principle durable; platform details tool-specific (2017).

### D. Accounts, screenshots and dates

**D1. A screenshot of a post is not the post.**
- **Teaching:** Screenshots of posts are easy to fabricate with online "tweet generators". People also screenshot for legitimate reasons (fear the post will be deleted; to discuss it without drawing harassment; sometimes to cut out the original poster). Check whether the post exists on the account's own timeline before relying on a screenshot.
- **Location:** book pp. 147–149.
- **Status vs the guide:** OVERLAP: "Map how your sources relate and who makes the claim" mentions screenshots shared without a link as copies. Adds: fake-post generators exist; check the account itself; legitimate reasons for screenshots. Citation-worthy as one or two sentences.
- **Durability:** durable.
- **Where it would land:** extend "Map how your sources relate and who makes the claim" or Verification › `#### Check images, video and files`.
- **Draft text:** Before you rely on a screenshot of a post, look for the post on the account itself. Websites exist that make fake images of posts, and Caulfield made one in a few minutes to show this. Not every screenshot is fake. People take them because they expect the post to be deleted, or to discuss it without drawing attacks from its author's followers. [Caulfield, 2017, pp. 147–149]

**D2. Check an unverified account by age, followers you know, history and official links.**
- **Teaching:** Without a reliable badge, weigh several signs together: when the account was created (and whether that fits), whether people you can identify, such as a known employee, follow it, whether its past posts are what you would expect, and whether official pages link to the handle. No single sign settles it.
- **Location:** book pp. 144–147.
- **Status vs the guide:** OVERLAP with "Map how your sources relate and who makes the claim" (does the person exist outside self-made profiles) and "Record an account's numeric ID, not only its username". The "official pages link to the handle" and "a known insider follows it" checks are small citation-worthy details. The badge advice on pp. 140–143 is obsolete (see Rejected).
- **Durability:** durable signals; platform specifics tool-specific (2017).
- **Where it would land:** People › `#### People, groups and accounts`, as an addition to an existing account technique.

**D3. Hoax sites move a story's date forward; compare archived copies.**
- **Teaching:** A page's printed date may be false. A hoax site (ABCNews.com.co) kept changing the date on one story (March, June, September, November) so it looked like breaking news. Wayback Machine snapshots taken at different times show the changing dates.
- **Location:** book pp. 159–161 (Wayback basics pp. 155–157).
- **Status vs the guide:** NEW. The guide uses the Wayback Machine for dead pages, analytics IDs and domain history, not for testing a page's displayed date.
- **Durability:** durable.
- **Where it would land:** Archives & the past (no `####` groups in that chapter), or Verification › `#### Check the claim`. New technique: **"Check a page's date against its archived copies."**
- **Draft text:** Do not trust the date printed on a page. Caulfield found a story on the hoax site ABCNews.com.co whose date changed from March to June to September to November in Wayback Machine snapshots. Hoax sites do this because people share news more readily when they think it is new. To test a page's date, open archived copies from different times and compare the dates they show. [Caulfield, 2017, pp. 159–161]

**D4. Estimate when a page first appeared from the search engine's index date.**
- **Teaching:** In 2017, a `site:` search on the exact page URL plus an all-inclusive date range made Google display the date it first indexed the page, usually within days of publication on popular sites (much less reliable on obscure ones). This shows content existed at that URL by that date, not exactly when it was published.
- **Location:** book pp. 162–163.
- **Status vs the guide:** NEW, but tool-specific. Google has changed how dates are shown; not tested in this session. Include only as a dated tool note marked [unverified].
- **Durability:** tool-specific (2017).
- **Where it would land:** Archives & the past › `### Tool notes (dated)`.

**D5. Deleted posts by politicians; cached copies.**
- **Teaching:** Politwoops logged tweets deleted by public officials; Google's cached copy of an account page could show recent deleted posts, with the cache time in GMT.
- **Location:** book pp. 149–151.
- **Status vs the guide:** Tool-specific (2017). Google's cache links have, to my knowledge, been withdrawn (2024); Politwoops depended on Twitter data access; neither was checked here. Reject as current practice (see Rejected). The guide's preservation chapter covers the durable lesson (archive when you first see it).

### E. Searching

**E1. Words in the query pull in the sources that use those words.**
- **Teaching:** Search engines match your words, so loaded or presupposing terms return the sites that use them: "was 9/11 a hoax" returned conspiracy sites in the top five, because reputable sources do not use that framing; a query with a specific figure ("72 cents on the dollar") returns pages giving that figure; terms used mainly by extremist groups return those groups' pages. Before searching, picture the kinds of source you expect; if they are absent, reformulate rather than click. Scan poor results for a better term (e.g. a Wikipedia article on "Holocaust denialism" offers better vocabulary).
- **Location:** book pp. 199–203.
- **Status vs the guide:** OVERLAP, close: "Keep your assumptions out of the first query" (already says leave out hypothesis and specific numbers; neutral words); "Find the term of art, then search again with it"; "Don't take the top result as the answer" (Holocaust example). Citation-worthy details: decide before searching what kinds of source you expect, and reformulate if they are missing; terms that only one community uses bring you that community's pages.
- **Durability:** durable.
- **Where it would land:** extend "Keep your assumptions out of the first query" (Query craft › `#### Choose the words`).
- **Draft text:** Before you run a search, decide what kinds of source you expect to see. If they are not in the results, change the query instead of clicking the top result. A term used mainly by one community brings back that community's pages. Caulfield found that a search asking whether 9/11 was a "hoax" returned conspiracy sites in its top five results, because serious sources do not describe the attacks that way. [Caulfield, 2017, pp. 199–202]

**E2. Treat the search engine's direct answer as one more result.**
- **Teaching:** Answer panels ("featured snippets") fail in three ways: false simplicity (a single number where the honest answer is contested, e.g. "how many apostles"), misleading highlights (several ages highlighted for one question), and plain misinformation from low-quality pages (a claim that five US presidents were in the Ku Klux Klan, sourced to a dubious book). Click through, trace the claim and check the source.
- **Location:** book pp. 181–189.
- **Status vs the guide:** OVERLAP with core habit 1 (do not stop at an answer box) and "Don't take the top result as the answer". The three failure types are a citation-worthy addition; panels have since been joined by AI Overviews, which the guide's AI chapter covers.
- **Durability:** principle durable; panel examples tool-specific (2017).
- **Where it would land:** extend "Don't take the top result as the answer" (Query craft › `#### Read and manage results`).
- **Draft text:** Treat the direct answer a search engine shows above its results as one more search result. Caulfield describes three ways these answers fail. They give one simple answer to a disputed question. They highlight several conflicting figures in one snippet. And they repeat false claims from weak pages, such as a claim that five US presidents were Ku Klux Klan members. Open the page behind the answer, and check where its claim comes from. [Caulfield, 2017, pp. 181–189]

**E3. Check old headlines across several newspaper archives at once, and beware OCR.**
- **Teaching:** To check an image of an old headline, search several archive sites in one query (`site:` with OR). Do not quote the phrase at first, because OCR (machine reading of the scan) garbles words. OCR can merge text from an adjacent advert into the headline (the "Nixon Sees Witch-Hunt" result read "…Sears Insiders Say", from a Sears advert beside it); look at the page image. Archive search may handle date filters badly; put the year in the query as plain text.
- **Location:** book pp. 209–216.
- **Status vs the guide:** OVERLAP with "Use several newspaper archives", "Read the scanned page, not the OCR text" and "Quote only the reliable fragment". Citation-worthy detail: OCR merging adjacent adverts into a headline. The named archives are tool notes (2017).
- **Durability:** principle durable; archive names tool-specific (2017).
- **Where it would land:** extend "Read the scanned page, not the OCR text" (Archives & the past).
- **Draft text:** OCR can also mix text from next to an article into it. Caulfield searched for a 1973 Los Angeles Times headline, "Nixon Sees 'Witch-Hunt'". The archive's text read "Nixon sees witch-hunt Sears insiders say", because the software had joined the headline to a Sears advert beside it. The page image showed what was really printed. [Caulfield, 2017, pp. 211–214]

**E4. Find a quotation's source in a book search, then date the first edition.**
- **Teaching:** If the supposed author wrote books, search a book collection for a short unique fragment of the quote; read the surrounding page to check context. The date shown is often that of the edition indexed, not the first publication; check the front pages or the book's Wikipedia article.
- **Location:** book pp. 167–170.
- **Status vs the guide:** OVERLAP with "Leave the suspected author out of quote searches", "Quote only the reliable fragment" and "Limit book search by date to see when a phrase existed". Small citation-worthy detail: the indexed edition's date is not the first publication date.
- **Durability:** durable.

**E5. Search fact-checkers first with `site:`.**
- **Teaching:** Before checking a claim yourself, search known fact-checking sites for it with several `site:` filters, then start from where they stopped.
- **Location:** book pp. 13–17, 19–20 (list of fact-checkers, 2017).
- **Status vs the guide:** OVERLAP, exact: "Search for evidence against the claim" and the tool note "Searching fact-checkers directly (2020)". See Conflicts for how far to rely on a fact-check.
- **Durability:** durable; the list of sites is dated (2017).

**E6. Wikipedia as a map to sources.**
- **Teaching:** Wikipedia's sourcing rules mean most claims carry a footnote to a source; use it as a summary and a route to sources.
- **Location:** book pp. 21–22.
- **Status vs the guide:** OVERLAP: "Follow footnotes back to the primary record"; Wikipedia talk/history tool note. Not citation-worthy.

---

## Conflicts with the Berkeley Protocol or the guide

1. **"Stop when a reputable source or fact-check answers it" (book pp. 6, 13, 17; SIFT "Stop").** The book says that if previous work answers the question you can treat it as closed, and that if you reach a source "known to be reputable" you can stop. For investigators this conflicts with the Protocol's requirement to verify and document each item, and with the guide's core habits 1 and 2. **Resolution (Protocol prevails):** treat fact-checks and reputable outlets as leads and secondary sources; trace to the primary material and record the verification steps. Caulfield himself says deep research needs claim-by-claim checking (SIFT "Stop"), so present A2/A3/E5 with that framing.
2. **Platform verification badges as identity evidence (book pp. 140–143).** Advice to trust the blue badge is obsolete and was never sufficient under the Protocol, which asks for source verification from several independent factors. Reject; keep only the multi-signal checks in D2.
3. **Saving and sharing framing.** The book's frame is whether to share or retweet; the guide's is evidence. No direct conflict, but drafts must not carry over "decide whether to share" language.
4. **Google cache for deleted posts (pp. 150–151).** Conflicts with the guide's preservation chapter in practice: the cache is not an archive, and appears to have been withdrawn. The Protocol's answer is to capture and preserve material yourself when you first see it ("Archive a post when you first see it").

## Possible worked cases

These are real viral-image verifications with four or more search steps, but they are student-level and not human-rights investigations. List for the user's decision; neither is strong.

1. **The "National Geographic photographer" on fire on lava** (book pp. 55–62).
   - Question: Is a viral photo of a man whose shoes and tripod appear to catch fire on lava real, and is he a National Geographic photographer?
   - Obvious approach: trust the headline of the first article, or the Reddit argument about it.
   - Steps: reverse image search → Reddit thread → article quoting the photographer (headline overstates his words) → **Key step:** notice the "via" credit and go upstream to PetaPixel, whose addendum cites Hawaii News Now → open the local outlet's report and check that outlet laterally.
   - Answer: real lava, but the fire was staged with an accelerant; not a National Geographic shoot.
   - Lesson: follow "via" credits and read original articles to the end; local outlets ask whether a claim is even possible.
2. **The shopping-cart "parking revenge" photo** (book pp. 45–52).
   - Question: Where and by whom was a viral photo of a car ringed with shopping carts taken, and is it new?
   - Obvious approach: accept the first news report (Portland, Oregon; "shared hundreds of times").
   - Steps: search the text on the image → YouTube clip gives Portland, Oregon → **Key step:** scan result URLs and pick the station page under `news/local/`, which names Matthew Mills and Biddeford, Maine → search his original caption to find his own post → reverse image search shows the prank format dates to at least 2012 on Reddit.
   - Answer: taken by Mills (who did not arrange the carts) in Biddeford, Maine; made viral by a local CBS station; part of an older meme.
   - Lesson: downstream reports get place and scale wrong; read URLs to pick the local source.

## Best candidates (NEW, ranked)

1. **B1** Check who produced a piece, not just which site carries it (syndication, sponsored content). pp. 29–31, 35–37.
2. **D3** Check a page's date against its archived copies (hoax sites re-date stories). pp. 159–161.
3. **B2** For a local event, find the local outlet's report (and read URLs for `news/local/`). pp. 46–49, 70–72.
4. **C4** For a fact, judge an outlet by its accuracy record, not its slant. pp. 121–125, 128–129.
5. **C3** Ask what a source has to lose if it gets the facts wrong (process, expertise, aim). pp. 85–88.
6. **A1** Check hardest the claims you most want to be true (emotion as a trigger). pp. 7–9; SIFT.
7. **C6** Check where a cited study was published and what kind of paper it is. pp. 101–108, 111–113.
8. **A3** Set aside the item that reached you and find the best source on its claim. SIFT.
9. **B5** (extension) TV caption archive to find the original broadcast. pp. 177–179.
10. Citation-worthy OVERLAP additions: E1 (expect-the-sources-first), E2 (three failure types of answer boxes), E3 (OCR merges adverts), C8 (astroturf questions), B3 (outlets omit rivals; read to the end), D1 (fake post screenshots), C5 (choose experts first).

## Rejected

- **Twitter verification badge, hover-card check, Cuomo/Kimble examples (pp. 137–143):** obsolete since paid verification; never sufficient.
- **Politwoops and Google cache for deleted tweets (pp. 149–151):** tool-specific (2017); cache appears withdrawn; not checked.
- **Right-click "Search Google for image/text" in Chrome (pp. 40–41, 55–56):** trivial browser tip; interface has changed (Lens).
- **Buzzsumo for finding viral stories (pp. 191–193):** a tool for finding practice material, not investigation; freemium limits.
- **Weather resources list (p. 175):** a bare list of 2017 US links (AirNow, a fire incident system, Facebook Live Map); the guide already has "Check the official weather record for the date and place".
- **Lists of fact-checkers and national newspapers of record (pp. 19–20, 127–128):** dated, US/Anglophone-centric lists; the durable point is kept in C4.
- **Impact-factor thresholds and Google knowledge-panel display (pp. 101–104):** tool-specific; kept only as "screen out, never rank" inside C6.
- **Citation-rate averages (p. 165):** minor; the "citations show expert attention, not quality" point folds into C6.
- **Activities and exercise lists (pp. 33–34, 73–77, 97, 131–134, 153):** classroom exercises without worked answers.
- **Wikipedia as consensus (pp. 21–22), `-site:` lateral search (pp. 89–92), fact-checker `site:` search (pp. 13–17):** exact overlap with existing techniques; nothing new to cite.
- **Accessibility image descriptions (pp. 221–260):** alt-text for the book's figures.
- **SIFT post comments (500+):** third-party, not part of the source.
- **Open Textbook Library Dropbox copies:** not the author's or publisher's own copy; not used.
