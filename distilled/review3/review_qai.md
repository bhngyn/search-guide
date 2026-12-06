# Review qai: core habits, Query craft & operators, Searching with AI, checklist, operators.json

Reviewed against `distilled/review3/lessons.md` (lines 5–21, 1304–1541, 1846–1862) and `distilled/review3/operators.json`. Sources read: SearchReSearch texts in `data/text/`, Dutch OSINT Guy texts, Verification Handbook texts, Caulfield PDF, Berkeley Protocol PDF, WITNESS judges guide PDF, two local Bellingcat texts. Fetched once each and saved under `distilled/review3/raw/`: seven Bellingcat articles (`qai_bc/`), Russell's operators doc (`qai_gdoc/russell_ops.txt`), the Twitter operators README (`qai_tw/README.md`).

## Query craft & operators

=== FIX | lessons.md
OLD: PDF pp. 202–204](https://global.oup.com/academic/product/digital-witness-9780198836063); [What's the common thread?, 2017](https://searchresearch1.blogspot.com/2017/02/answer-whats-common-thread.html)
NEW: PDF pp. 202–204](https://global.oup.com/academic/product/digital-witness-9780198836063); [What's the common thread?, 2017](https://searchresearch1.blogspot.com/2017/02/answer-whats-common-thread.html); [Find a time-lapse MAP of wildfire growth in California?, 2020](https://searchresearch1.blogspot.com/2020/09/answer-find-time-lapse-map-of-wildfire.html); [What's the story? Steel in the sand, 2019](https://searchresearch1.blogspot.com/2019/02/answer-whats-story-steel-in-sand-new.html)
WHY: [CITATION] Two of the three example terms come from posts the technique does not cite: "progression map" is from the 2020 wildfire-map post and "H pile" from the 2019 Steel in the sand post; only "rights-of-way" is in a cited post — evidence: data/text/4060839009768899343.txt lines 47, 68 ("called progression maps"); data/text/3566353695399479366.txt line 69 ("H beam" and "H pile"); data/text/5893227694078131396.txt line 89.

=== FIX | lessons.md
OLD: During the 2019 Kincade fire in California, some people tweeted #kinkaidfire because of autocorrect.
NEW: When the Kincade fire burned in California in 2019, autocorrect led some people to tweet #kinkaidfire.
WHY: [COPY] The sentence follows the handbook almost word for word — evidence: vh3 ...4-monitoring-for-fakes...txt line 243 "during the 2019 Kincade fire in California, some tweeted #kinkaidfire because of autocorrect issues".

=== FIX | lessons.md
OLD: An article from a suspected Russian intelligence operation spelt Salisbury, the English city where the former Russian agent Sergei Skripal was poisoned, as "Solsbury".
NEW: A suspected Russian intelligence operation published an article that spelt Salisbury as "Solsbury". Salisbury is the English city where Sergei Skripal, a former Russian agent, was poisoned.
WHY: [COPY] Near-verbatim run from the handbook — evidence: vh3 ...11-network-analysis-and-attribution.txt line 259 "an article by a suspected Russian intelligence operation referred to Salisbury, the British city where former Russian agent Sergei Skripal was poisoned, as “Solsbury.”"

=== FIX | lessons.md
OLD: which Google does not document. It asks for two names
NEW: which Russell described in 2010 as long available but little written about. It asks for two names
WHY: [ERROR] No cited post says Google does not document AROUND. The 2010 post says it had worked for 5 or 6 years and "nobody ever bothered to write much about it"; a 2014 post calls it "the approved version of your NEAR operator"; Russell's Feb 2024 list of "currently documented" operators includes it — evidence: data/text/640217367641863752.txt lines 5–11; data/text/7209702710508385513.txt line 43; distilled/review3/raw/qai_gdoc/russell_ops.txt ("term1 AROUND n term2").

=== FIX | lessons.md
OLD: The operator behaves inconsistently, so check the snippets and do not assume it worked.
NEW: In 2010 Russell noted that when Google finds nothing within the limit, it ranks the results as if AROUND were not in the query. So check the snippets and do not assume it worked.
WHY: [ERROR] "Behaves inconsistently" is in none of the four cited posts, nor in any of the 12 corpus posts that use AROUND(. What the source does say is the fallback behaviour — evidence: data/text/640217367641863752.txt "if Google can't find anything within the limit, it will just do regular ranking of the terms without the AROUND coming into play".

=== FIX | lessons.md
OLD: AROUND is an undocumented Google operator, and how it behaves now is not confirmed.
NEW: This guide has not confirmed how AROUND behaves now.
WHY: [ERROR] "Undocumented" is not in the cited post or elsewhere in the corpus (see the two fixes above); the currency hedge is kept — evidence: data/text/402805340541964931.txt (lesson 1 only says "remember the AROUND operator").

=== FIX | lessons.md
OLD: an undocumented operator that behaves inconsistently. [unverified] ([What's the connection?, 2014](https://searchresearch1.blogspot.com/2014/04/thanks-to-everyone-who-solved-this.html))
NEW: in 2010 Russell wrote that it must be typed in capitals, and that Google ranks results as usual when nothing matches within n words. [unverified] ([AROUND has always been around, 2010](https://searchresearch1.blogspot.com/2010/10/around-has-always-been-around.html))
WHY: [ERROR] "Undocumented" and "behaves inconsistently" are unsupported. [CITATION] The cited 2014 post only shows a reader's lowercase [around(3)] query; the capitals rule and the fallback behaviour are in the 2010 post — evidence: data/text/640217367641863752.txt "the AROUND() operator MUST BE IN CAPS"; data/text/6437942092630526858.txt line 28.

=== FIX | lessons.md
OLD: In another example, a search about Holocaust crematoria returned revisionist sites in the top three places.
NEW: In another example, from 2016, a search about Holocaust crematoria returned revisionist sites in the top three places.
WHY: [DATED] A ranking observed in one 2016 post is stated without a date — evidence: data/text/1157082844777645884.txt lines 55–61 (post dated 2016-03-11, "gives revisionist results in the top 3 positions").

=== FIX | lessons.md
OLD: was removed by 2013
NEW: was removed in 2013
WHY: [MINOR] The post dates the removal: the operator worked "up until this past week" — evidence: data/text/6022928225828774707.txt (post dated 2013-07-02).

## Searching with AI

=== FIX | lessons.md
OLD: [What ELSE can your AI do?, 2026](https://searchresearch1.blogspot.com/2026/08/searchresearch-82626-what-else-can-your.html)
NEW: [What ELSE can your AI do?, 2026](https://searchresearch1.blogspot.com/2026/08/searchresearch-82626-what-else-can-your.html); [Gemini has serious hallucinations, 2024](https://searchresearch1.blogspot.com/2024/04/gemini-has-serious-hallucinations-at.html)
WHY: [CITATION] The claim that rewording flips an answer from no to yes about the same person is in none of the four cited posts; it is in the 2024 composers post (ChatGPT, musician Gamal Abdel-Rahim) — evidence: data/text/8747463708792993426.txt "The answer completely flipped to "Yes, Gamal Abdel-Rahim does have a society"".

=== FIX | lessons.md
OLD: and the report will be nonsense. [Pro tips on AI for deep research, 2025](https://searchresearch1.blogspot.com/2025/11/searchresearch-11525-pro-tips-on-using.html)
NEW: and the report will be nonsense. [Pro tips on AI for deep research, 2025](https://searchresearch1.blogspot.com/2025/11/searchresearch-11525-pro-tips-on-using.html); [SearchResearch, Search, and Deep Research, 2025](https://searchresearch1.blogspot.com/2025/02/searchresearch-262025-searchresearch.html); [What's the most significant thing going on here? (3/3), 2025](https://searchresearch1.blogspot.com/2025/01/answer-whats-most-significant-thing.html)
WHY: [CITATION] The padding and nonsense-question claims are not in the two cited posts. They are in the 6 Feb 2025 post (off-topic filler; "ask a silly research question, you'll get a silly answer"); the contradictions and source-reputation checks are in the 3 Jan 2025 post — evidence: data/text/8064862668210418682.txt lines 29, 31; data/text/3396916794618949319.txt lines 69, 79. Both URLs are in data/posts.json.

=== FIX | lessons.md
OLD: Every model sometimes gave a confident wrong answer.
NEW: In the June 2025 test every model at some point gave an answer that was entirely wrong, and the later tests found that even the best models still gave wrong locations confidently.
WHY: [HEDGE] "Every model" holds only for the June 2025 test, which says "entirely wrong", not "confident"; the August 2025 article says "the majority of models" hallucinated — evidence: distilled/review3/raw/qai_bc/bc4.txt line 98 "All the models, at some point, returned answers that were entirely wrong"; bc5.txt line 40 "The majority of models... Even the best options... still, at times, confidently point to the wrong location"; bc3.txt line 65.

=== FIX | lessons.md
OLD: When chatbots were tested on biographies, the biographies came back roughly half wrong, and in one test a living person was declared dead.
NEW: In 2023 ChatGPT-4 wrote a biography of Russell that he judged about 50% correct, and none of the five short biographies he asked for was free of errors. Another LLM-written short biography said that he had died a few years earlier.
WHY: [HEDGE] The source reports one biography that was about 50% correct and five that all had errors, not biographies in general being half wrong. The "declared dead" detail is not in either cited post; it is in a 1 April 2023 post — evidence: data/text/6307407134923161976.txt ("a blurb about me that's about 50% correct"; "Out of the 5 bios I tried, none of them were blunder-free"); data/posts.json id 6049487382799839818 ("learned that I had supposedly passed away a few years ago").

=== FIX | lessons.md
OLD: [Comment: How well do LLMs answer SRS questions?, 2023](https://searchresearch1.blogspot.com/2023/04/comment-how-well-do-llms-answer-srs.html)
NEW: [Comment: How well do LLMs answer SRS questions?, 2023](https://searchresearch1.blogspot.com/2023/04/comment-how-well-do-llms-answer-srs.html); [Using LLMs to find amazing words that fit a pattern, 2023](https://searchresearch1.blogspot.com/2023/04/using-llms-to-find-amazing-words-that.html)
WHY: [CITATION] Adds the post that holds the "passed away" biography (see the fix above) — evidence: data/posts.json id 6049487382799839818, published 2023-04-01.

=== FIX | lessons.md
OLD: [An LLM doesn't know its own mind, 2023](https://searchresearch1.blogspot.com/2023/04/an-llm-doesnt-know-its-own-mind-about.html)
NEW: [An LLM doesn't know its own mind, 2023](https://searchresearch1.blogspot.com/2023/04/an-llm-doesnt-know-its-own-mind-about.html); [Tree rings: cones or cylinders?, 2024](https://searchresearch1.blogspot.com/2024/02/answer-are-tree-rings-nested-cones-or.html)
WHY: [CITATION] The sentence that the AI answer on a search page differed from the chat version of the same product comes from the tree-rings post, which this technique does not cite — evidence: data/text/2766198750351695047.txt "the Gen-AI answer feature in Google gave a different answer in the SERP than regular Gemini! ... The SERP says "no," but Gemini says "yes.""

## Checklist

=== FIX | lessons.md
OLD: Many smaller engines reuse Bing's or Google's index, so they are not independent.
NEW: Many smaller engines have used Bing's or Google's index (in 2023 DuckDuckGo used Bing's and Startpage used Google's), so check before you count them as independent.
WHY: [DATED] The only source for this is a 2023 post, and the technique that carries it ([[Compare several AI tools' answers to one prompt in a table]]) dates it "In 2023"; the checklist states it as current — evidence: data/text/5459698721122009737.txt line 17 (post dated 2023-06-21).

## operators.json

=== FIX | operators.json
OLD: Russell lists it, but other notes in this guide found it behaves inconsistently.
NEW: Russell lists it, written with a space as in the example. In 2010 he noted that when nothing matches within n words, Google ranks the results as usual, so check the snippets.
WHY: [ERROR] No source says AROUND behaves inconsistently (see the lessons.md fixes). The chapters write AROUND(n); Russell's 2024 doc writes [ search AROUND 3 engine ] — evidence: distilled/review3/raw/qai_gdoc/russell_ops.txt "term1 AROUND n term2"; data/text/640217367641863752.txt.

=== FIX | operators.json
OLD: Wildcard for one or more whole words. Works best inside a quoted phrase.
NEW: Wildcard for one or more whole words (Russell says up to five). Works best inside a quoted phrase.
WHY: [MINOR] The source gives a limit that the row leaves out — evidence: russell_ops.txt "find the best matches, up to 5 terms in length ... works only on whole words".

=== FIX | operators.json
OLD: Posts that link to news sites on a list X keeps. The list is not public.
NEW: Posts that link to news sites on a list X keeps. The README's author does not know whether X publishes the list; the README gives a copy taken from the web app.
WHY: [ERROR] The source does not say the list is not public — evidence: distilled/review3/raw/qai_tw/README.md line 215 "no idea if this list is public" and line 362 "The list of Domains Twitter considers "news" ... Extracted from Local Storage".

=== FIX | operators.json
OLD: "ex": "since:2023-04-15 until:2023-04-16", "what": "On or after a date, and before a date (not inclusive). Combine them for a window.
NEW: "ex": "Khartoum since:2023-04-15 until:2023-04-16", "what": "On or after a date, and before a date (not inclusive). Combine them for a window. Every time operator needs another word or operator with it.
WHY: [ERROR] The source says time operators do not work alone, and the example shows them alone — evidence: README.md line 141 "All the Time operators have to be used in conjunction with something else to work."

=== FIX | operators.json
OLD: "ex": "since_time:1681538400"
NEW: "ex": "Khartoum since_time:1681538400"
WHY: [ERROR] Same limitation: a time operator alone is not a working example — evidence: README.md line 141.

=== FIX | operators.json
OLD: "ex": "max_id:<post ID>"
NEW: "ex": "Khartoum max_id:<post ID>"
WHY: [ERROR] Same limitation — evidence: README.md line 141.

=== FIX | operators.json
OLD: "ex": "within_time:3h"
NEW: "ex": "earthquake within_time:3h"
WHY: [ERROR] Same limitation — evidence: README.md line 141 (the README's own example is "nasa within_time:30s").

=== FIX | operators.json
OLD: Reportedly covers only the last week or so.
NEW: Reportedly covers only the last 7 to 10 days.
WHY: [MINOR] The source gives the span — evidence: README.md "Only works within the last 7-10 days or so" (filter:nativeretweets and include:nativeretweets rows).

## Notes

=== NOTE
AROUND outside my slice: the same unsupported "undocumented / behaves inconsistently" wording is at lessons.md line 822 ("Limit book search by date to see when a phrase existed": "Google's undocumented AROUND(n) operator ... but it behaves inconsistently") and line 1282 (tool note "`AROUND(n)` proximity search ... undocumented and inconsistent", citing the 2014 "Comment on SRS Challenges" post, which in fact calls AROUND "the approved version of your NEAR operator"). I searched all 12 corpus posts that contain "AROUND(" and found no statement that it is undocumented or inconsistent. The same wording is in distilled/newsources/toolnotes_status.md items 97 and 115. The owning reviewers or the coordinator should apply the same correction. Also: the lesson of "Case: The campus towers and a link to San José" says "Proximity operators may not work as described, so check the snippets yourself"; the post's own lesson does not say this. I left it because it is the guide's currency hedge, but it is not from the source.

=== NOTE
AROUND syntax differs between the chapters and the operators reference. The chapters and all blog posts write `AROUND(n)` with brackets; Russell's February 2024 doc, which the reference summarises, writes `term1 AROUND n term2` with spaces, and the reference row follows the doc. Neither form was tested (the brief forbids live tests). Suggest the reference row mention both forms; the user may want to test.

=== NOTE
Digital Witness is not in this container, so three items in my slice are unverified at that source: (1) "Find the term of art, then search again with it": the Syrian officers example (ch. 6, Myers, PDF pp. 202–204); (2) "Keep your assumptions out of the first query": the two captions for one video (ch. 5, Edwards, PDF pp. 174–175); (3) "Turn key queries into alerts": the sentences on material surfacing months or years later and on slang terms (ch. 5, Edwards, PDF p. 176). They are internally consistent with the rest of each item.

=== NOTE
Uncited editorial advice, not found in the cited sources: (a) "Turn key queries into alerts": "Keep sensitive case details out of these tasks, because they run on someone else's service" is not in the 2025 scheduled-tasks post; it agrees with "Decide for each task whether AI may help" (Dekens, AI Risks in OSINT, 2026), so a ` See: [[Decide for each task whether AI may help]]` link or that citation would support it. (b) "Test software how-tos yourself; keep cases out of chatbots": the last sentence ("Do not paste witness details ... unless your organization has approved that tool") goes beyond the post, which only reports that Google warned staff about leaks; the same Dekens post supports it. (c) "Compare outlets by running one query on each": "state-aligned outlets" and "outlets in the local language" generalise the 2014 Crimea post, which runs site: on The Atlantic, Voice of America ("the official US Government perspective"), the BBC and names The Moscow Times as pro-government; "check the credentials of the analyst that each outlet cites" I could not find in either cited post (unverified, not fixed).

=== NOTE
Status chips with no supporting evidence in the toolkit snapshot. distilled/newsources/toolnotes_status.md marks each of these "[still works]: not in toolkit", so the chip rests on no check: Google Verbatim (2011), Google Alerts (2012–2023), OneLook (2011), "Searching headlines only" (2016), the Colab plotting note (2024-06-20) and the NotebookLM note (2025). Russell's February 2024 operators doc does support, as of that date, `site:`, `-site:`, `filetype:`, `inurl:`, `intitle:`, `intext:`, `before:`/`after:`, number ranges (`..`), the `*` wildcard and `AROUND`; it also mentions Verbatim mode as current. So: the chips for those operators are supported to February 2024; "Number ranges ... [unverified]" could cite that doc's date; and the case sentence "In 2017 the asterisk acted as a wildcard ... This guide has not confirmed that it still does" could say Russell still listed the wildcard in February 2024. The coordinator should decide whether the six "not in toolkit" chips stay [still works] or become [unverified]. Also in "Google Verbatim, under Tools (2011)": the 2011 post puts Verbatim under "More search tools" in the left-hand panel; "under Tools" is the later location, so the year in brackets is the post date, not the date of that menu path.

=== NOTE
operators.json, Google "advanced_page": the list of filters (language, date, reading level, usage rights) matches Russell's February 2024 doc. "Reading level" is the entry most likely to be stale; the doc still lists it, and I did not test it. The Verbatim menu path (Tools, then All results, then Verbatim) is not in Russell's doc; it matches the tool note "Forcing an exact word" in the chapter. Google "gone": link: mid-2016, info: mid-2017, related: June 2023 (the doc says "Deprecated"), `+`, `~`, filetype:csv (deindexed July 2023) and filetype:mp3 all match the doc and agree with the chapters ("Find sites similar to a known one", "Forcing an exact word", "Searching for synonyms"). The guide cites a 2024 post titled "... the regretted loss of cache:" (line 962) but no chapter text discusses `cache:` and Russell's doc does not list it, so the reference is not inconsistent; the coordinator may want `cache:` added to "gone" from that post.

=== NOTE
operators.json, X section: all 36 rows checked against the README. Besides the fixes above they match. The intro's "last changed in January 2024" cannot be confirmed from the README text alone; the latest "Last Checked" date in it is 2024-01-31 (the filter:self_threads row), and all other rows used are 2022-11-01 or 2022-11-10, which fits "most rows last checked November 2022". The X `geocode:` row and the chapter's dated tool note on `geocode:` (2017, [unverified]) are consistent. Rows the README has that the reference leaves out (for example `+word`, `filter:social`, `filter:retweets`, `quoted_user_id:`, `card_url:`, `filter:pro_video`, `near:me`, `lang:qme` and similar codes) are omissions, not errors.

=== NOTE
Habit and checklist links: all 90 `[[...]]` targets in the 12 habits and 15 checklist steps resolve to a technique, and each fits its sentence. Three could be stronger, for the coordinator to decide: habit 1 ("Go back to the primary record ... the original upload") does not link [[Trace every claim back to whoever first recorded it]] or [[Find the first uploader, not the aggregator]]; habit 10 ("remove one restriction at a time", "Start with a neutral query") does not link [[When stuck, remove terms]] or [[Keep your assumptions out of the first query]], and its third link, [[Quote only the reliable fragment]], is the weakest fit; checklist step 8's sentence about smaller engines reusing an index is supported by [[Compare several AI tools' answers to one prompt in a table]], which the step does not link. Case "How long did the offerings last?" lists [[Find material that has not been digitised]] under Techniques used; in the post all four books were read through a local library, inter-library loan, Google Books preview and the Internet Archive, so the fit is loose (the inter-library loan is the only non-digital step).

=== NOTE
Items whose cited source I read only in part (targeted search for the named facts, not a full read): "Search in the place's language and on its country domain", "Find documents and files by file type and URL", "When stuck, remove terms", "Choose the right tool for the job", "Use AI to find vocabulary, then search with it", "Give the model documents you have vetted", "Ask AI specific questions about images, and decide yourself", and the undated-citation AI tool notes for 2014-09-17 and 2024-02-08. Every specific fact I searched for in them was found; general method statements in them were not each traced.

## Coverage

- Items in slice: 104 in lessons.md (12 habits, 15 checklist steps, 26 Query craft techniques, 22 AI techniques, 6 worked cases, 23 tool notes) plus operators.json (16 Google rows, 36 X rows, 2 intros, advanced_page, 2 "gone" lists).
- Checked against the source: all 6 cases in full (answer and challenge posts read end to end); 48 techniques (40 with every named fact traced, 8 by targeted search, listed in the last NOTE); 23 tool notes (21 against the cited or dated post, 2 partly); all 52 operator rows against the two fetched source documents; habits and checklist have no citations and were checked for internal consistency and link fit (90 links).
- Fully supported with no change: 5 of 6 cases (one sentence in the campus towers case changed for the AROUND claim); 39 of 48 techniques; 21 of 23 tool notes; 44 of 52 operator rows; 12 of 12 habits; 14 of 15 checklist steps.
- Fixes: 24 in total. lessons.md 16: ERROR 4, CITATION 5, HEDGE 2, COPY 2, DATED 2, MINOR 1. operators.json 8: ERROR 6, MINOR 2.
- Could not verify: the three Digital Witness passages (book not in this container); "check the credentials of the analyst" in "Compare outlets by running one query on each" (not found in the cited posts); currency of any tool or operator (no live tests, per the brief); the README's last-change date.
- Fetches: 9 pages, one request each, all returned 200; nothing was refused.
