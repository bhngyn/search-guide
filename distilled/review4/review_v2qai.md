# Review v2qai (second pass): Query craft & operators, Searching with AI, checklist, operators.json

Reviewed against `distilled/review4/lessons.md` (lines 1304–1541 and 1846–1862) and `distilled/review4/operators.json`. Sources read from local copies only: SearchReSearch texts in `data/text/`, Dutch OSINT Guy texts, Verification Handbook 2 and 3, Caulfield PDF, Berkeley Protocol PDF, WITNESS judges guide PDF, Bellingcat texts (`distilled/review3/raw/qai_bc/` and `rescreen2/raw/bellingcat/art/`), Digital Digging text, Russell's operators doc and the Twitter README saved in the first pass. Nothing was fetched.

## Query craft & operators

=== FIX | lessons.md
OLD: Searching with it solves more stuck searches than any operator does.
NEW: Searching with it can get a stuck search moving.
WHY: [ERROR] The comparison with operators is in none of the eight cited sources; it was added by the chapter drafter ("opens more locked searches than any operator does" in distilled/chapters/query-operators.md). The posts only say the specialist term let Russell focus the search — evidence: data/text/5893227694078131396.txt lines 161–165 ("as a specialist's term, I was able to really focus in"); data/text/7028914918826933801.txt line 61.

=== FIX | lessons.md
OLD: The term often turns up in a weak source or in a foreign-language URL. A library database
NEW: A library database
WHY: [ERROR] No cited post says this. In the Redondasaurus post the term "gastralia" came from the first ordinary search, and Spanish Wikipedia is mentioned only for the term's history; the roadside post found "rights of way" on Caltrans pages; the anti-reading post finds terms in snippets. The German-language page that supplied a term is in the POWs post, which this item does not cite — evidence: data/text/7028914918826933801.txt lines 26–27, 63; data/text/1867373669580454852.txt.

=== FIX | lessons.md
OLD: People under stress misspell places and names
NEW: People under stress may misspell places and names
WHY: [HEDGE] The handbook says "may" — evidence: vh3 ...4-monitoring-for-fakes...txt line 243 "during stressful situations, people may misspell locations or names".

=== FIX | lessons.md
OLD: This matters even more with LLM search (search through an AI chatbot), because it tends to repeat a biased premise back to you.
NEW: This also matters with LLM search (search through an AI chatbot), because it tends to repeat a biased premise back to you.
WHY: [ERROR] "Even more" is not in the source, which says an LLM gives "a similar kind of biased answer" to a web search — evidence: data/text/3150051532910776827.txt lines 42–46, 93.

=== FIX | lessons.md
OLD: Memory, OCR (software that turns scanned pages into text) and retellings all change the wording of a quotation.
NEW: Memory, typing mistakes and retellings all change the wording of a quotation.
WHY: [ERROR] OCR is not mentioned in any of the three cited posts (no "OCR", "scan" or "optical" in the passages on wording). They name misremembering, typos and alteration over time — evidence: data/text/1796959062215024462.txt ("a typo or variation on the quote that wormed its way in over time"; quotations "get slightly altered over time"); data/text/1537479173576838562.txt line 25 ("misattributed or misremembered").

=== FIX | lessons.md
OLD: Searching in English misses most sources about events abroad.
NEW: For some questions about another country, the sources you need are written in that country's language, and an English search will not find them.
WHY: [ERROR] "Misses most sources about events abroad" is a generalisation that none of the three cited posts makes. The POWs post says that for one question (what Germans thought of US camps) "you HAVE to look for content in the language of choice"; the recipes post says to search a dish in its language of origin — evidence: data/text/1538806431018225204.txt (Search lessons); data/text/2139203337242545128.txt lines 54–62.

=== FIX | lessons.md
OLD: In Kyrgyzstan, officials hid at least 72 tenders (invitations to bid for government contracts) from ordinary searches. They did it by typing
NEW: In Kyrgyzstan, at least 72 tenders (invitations to bid for government contracts) were hidden from ordinary searches in less than a year, according to the outlet Akchabar, which Bellingcat quotes. Officials did it by typing
WHY: [HEDGE] Bellingcat does not state the figure itself; it quotes Akchabar, with the period "in less than a year" — evidence: distilled/review3/raw/qai_bc/bc2.txt line 19 ("in less than a year, at least 72 tenders were hidden using the corruption Latin scheme ... writes Akchabar").

=== FIX | lessons.md
OLD: It also finds legitimate preprint copies of paywalled papers, which you would otherwise have to pay to read. A preprint is an author's version of a paper, posted before journal publication. Second, `inurl:` with a filename, product code or directory pattern finds pages that have moved. It also finds other sites that reuse the same file. It also helps to read
NEW: It can also find a copy of a paywalled paper that someone has put on the open web. Russell adds that if you go on to use such a paper, the right thing to do is to buy a legal copy from the publisher. Second, `inurl:` with a filename or product code finds pages that have moved, and other sites that reuse the same file. It also helps to read
WHY: [ERROR] The post does not say the copies are legitimate or that they are preprints. It says they are "copies that other people have put up on the open web (usually for educational purposes)" and that if you use the paper "the right thing to do is to go purchase a legal copy". "Directory pattern" is not in the 2018 post, which uses inurl: with a filename and a product code only (the directory example in the 2011 post uses site:, which the item's last sentence covers). [CLARITY] Three sentences in a row began "It also" — evidence: data/text/7608043404775206023.txt (paragraph on "Reflections of the environment in memory" and lesson 4); data/text/5058202153607395923.txt ([ inurl:gpma0960_01_bg.jpg ], [ inurl:gpma0960 ], lesson 2).

=== FIX | lessons.md
OLD: Search engines change your query without telling you. They substitute
NEW: Search engines change your query. They substitute
WHY: [ERROR] "Without telling you" is in none of the three cited posts. The 2011 post describes the changes (synonyms, spell-correction, personalization) and says they help most of the time; it does not say they are hidden — evidence: data/text/8578053649522692452.txt ("99% of the time, those alterations actually improve your search results").

=== FIX | lessons.md
OLD: Zero results usually mean the query is wrong. They do not prove that nothing exists.
NEW: Zero results can mean that the query is too narrow or aimed at the wrong site. They do not prove that nothing exists.
WHY: [HEDGE] "Usually" is not in the cited posts. They give cases where an over-limited search found nothing because the item was elsewhere (the Daily News, not the New York Times), and one where an invalid site: target gave nothing — evidence: data/text/1825067137978083230.txt (lesson 1, "miss your search by being too specific"); data/text/3061613914507114240.txt ("Over-scoping").

=== FIX | lessons.md
OLD: Web search engines cannot see most posts inside platforms such as Facebook.
NEW: In 2017 Russell noted that Google could not search the posts on Facebook.
WHY: [DATED] The only source is one sentence in a 2017 post about Google and Facebook; the item states it in the present tense for all engines and platforms — evidence: data/text/2478560318094725978.txt line 120 ("Google can't search the posts on Facebook").

=== FIX | lessons.md
OLD: Every few months, review your feeds and drop the ones you no longer read.
NEW: Review your alerts after about a week, keep the useful ones and drop the rest. Prune them again when their quality falls.
WHY: [ERROR] "Every few months" is not in the cited posts. The 2023 post says to check after a week and to prune as necessary — evidence: data/text/3843919237623711673.txt line 66 ("After a week, keep those alerts that are useful; prune ...") and line 80 ("prune them as necessary ... cut back on the alert feeds that aren't high quality").

=== FIX | lessons.md
OLD: criteria for inclusion. [Google Alerts--standing queries, 2012]
NEW: criteria for inclusion. See: [[Decide for each task whether AI may help]]. [Google Alerts--standing queries, 2012]
WHY: [CITATION] Coordinator decision from the first pass that was not applied (COORD.md, "qai: alerts technique"). The sentence "Keep sensitive case details out of these tasks, because they run on someone else's service" is not in the 2025 scheduled-tasks post; the linked technique (Dekens, AI Risks in OSINT, 2026) carries it — evidence: distilled/rescreen2/raw/osint/dog/text/ai-risks-in-osint.txt lines 35, 73.

## Searching with AI

=== FIX | lessons.md
OLD: such as writing code for a chart or a filter for a list
NEW: such as writing code for a chart or filtering a list
WHY: [ERROR] No cited post has an LLM write a filter. In the megalithic post Gemini wrote plotting code; in the March 2024 post ChatGPT itself filtered an uploaded list ("semantically filtering it with ChatGPT") — evidence: data/text/4741876186113216053.txt line 56; data/text/5887352663076911242.txt lines 64, 150.

=== FIX | lessons.md
OLD: [Timeline of megalithic monuments, 2024](https://searchresearch1.blogspot.com/2024/06/answer-timeline-of-megalithic-monuments.html)
NEW: [Timeline of megalithic monuments, 2024](https://searchresearch1.blogspot.com/2024/06/answer-timeline-of-megalithic-monuments.html); [Looking for a term or concept, 2024](https://searchresearch1.blogspot.com/2024/03/answer-when-youre-looking-for-term-or.html)
WHY: [CITATION] The list-filtering example comes from the March 2024 post, which this item did not cite (neither cited post mentions filtering a list). The URL is already in the guide and in data/posts.json — evidence: data/text/5887352663076911242.txt lines 60–64, 150.

=== FIX | lessons.md
OLD: Test the tool before you rely on it for your topic. Run three tests.
NEW: Run three tests.
WHY: [CLARITY] The first sentence repeats the title that stands directly before it ("Test a tool on your topic before relying on it.").

=== FIX | lessons.md
OLD: can change the tool's answer from yes to no about the same person
NEW: can change the tool's answer from no to yes about the same person
WHY: [ERROR] The direction is reversed. ChatGPT first said no, and after the question was reworded said yes — evidence: data/text/8747463708792993426.txt lines 44–47 ("No, there's no such society" ... "The answer completely flipped to "Yes, ...").

=== FIX | lessons.md
OLD: Specify the number and type of sources, and a time window.
NEW: Specify the number and type of sources.
WHY: [ERROR] A time window is not in any of the four cited posts. The prompt pattern gives a topic, a number of sources, a source type and the fields to return; the time window belongs to the scheduled-task prompt in a post this item does not cite ("Turn key queries into alerts" cites it) — evidence: data/text/3988211681620802791.txt (pattern "Generate {n} credible sources ... Prioritize: {BOOKS / ACADEMIC PAPERS / CASE STUDIES}"); data/text/3309859115636460997.txt line 33.

=== FIX | lessons.md
OLD: for example from Google Scholar or archives
NEW: for example from Google Scholar
WHY: [ERROR] "Archives" is an added list item. Both posts name Google Scholar only — evidence: data/text/1830244029713340328.txt ("mostly found by using Google Scholar"); data/text/724162831148401755.txt ("5 papers I found by using regular Google Scholar").

=== FIX | lessons.md
OLD: Poor or duplicated inputs give poor answers.
NEW: Low-quality sources give low-quality answers. Check for duplicates too: in 2025 NotebookLM did not tell Russell that two of his five sources were the same paper.
WHY: [ERROR] Neither post says duplicated inputs give poor answers. One says low-quality content surfaces in the answers; the other says the tool did not report a duplicate — evidence: data/text/1830244029713340328.txt ("If you have low quality content, that will surface in the answers"); data/text/724162831148401755.txt ("It also didn't tell me that source 2 and source 4 are duplicates, which is why there are only 4 sources listed").

=== FIX | lessons.md
OLD: A general prompt like "Describe this photo" leads the model to invent details, such as the wrong currency.
NEW: A general prompt like "Describe this photo" gets a general description, and the description may contain invented details. In Russell's February 2025 test, one chatbot gave the prices on a wine list in British pounds when they were in Swiss francs.
WHY: [ERROR] The post does not say the general prompt causes invention. It says the generic prompt gives a top-level description, that "errors do creep in", and gives one example (Claude, pounds for Swiss francs). [CLARITY] The example did not say who did what — evidence: data/text/5844071075906317215.txt ("somehow thinks the prices are in British pounds"; lessons 1 and 2).

=== FIX | lessons.md
OLD: AI tools rarely say when they are unsure about plants, heraldry or labels.
NEW: In Russell's December 2025 test, most of the AI tools did not say when they could not read the labels in a photo reliably.
WHY: [ERROR] The cited posts support this for labels only, and for "most", in one test. Nothing in either post is about uncertainty over plants or heraldry (the heraldry example is in "To search, or to AI?", which this item does not cite, and it is about location, not uncertainty) — evidence: data/text/213457010008465653.txt Key insight #3 ("Most of the AIs won't tell you that they're having problems scanning the image for labels ... Perplexity and Grokker told me").

=== FIX | lessons.md
OLD: GPT-5 did worse than the older o4-mini-high.
NEW: In the August 2025 test, GPT-5 did worse than the older o4-mini-high.
WHY: [CLARITY] [DATED] The sentence follows one about "the later tests" (2025 and 2026) and does not say which test it reports. The comparison is from the August 2025 article only — evidence: distilled/review3/raw/qai_bc/bc5.txt lines 17–29.

=== FIX | lessons.md
OLD: In a bulk test of about 5,000 composers, one model invented
NEW: In a 2024 bulk test of about 5,000 composers, Gemini invented
WHY: [DATED] A result from one April 2024 test of one model is given without a date or the model's name, next to two dated 2023 examples — evidence: data/text/8747463708792993426.txt lines 15, 33–35 (4,962 composers; "Gemini found that 75% ... had a society or foundation ... I checked around 150 of them--they're all bogus"; "virtually none of them were valid").

=== FIX | lessons.md
OLD: The same question gave different answers a week apart. The AI answer on a search page differed from the chat version of the same product. A stronger tier did a batch task correctly after the default tier got it wrong.
NEW: In 2024 several chatbots gave Russell a wrong figure, and a week later the same chatbots gave the right one. Also in 2024, the AI answer on Google's search page said no where the Gemini chatbot said yes. In 2026 the stronger tiers of two chatbots did a batch task correctly after their default tiers had got it wrong.
WHY: [CLARITY] [DATED] Three examples with no date and no statement of who did what or what happened. All details are in the cited posts — evidence: data/text/7435362308042506854.txt lines 18–22 (18% from Pi, Bard and ChatGPT; "1 week after ... they all get it right"); data/text/2766198750351695047.txt line 91 and the passage quoted in the first pass ("The SERP says "no," but Gemini says "yes""); data/text/937741017494399798.txt (Gemini 3 Thinking and ChatGPT 5.2 Auto failed; Gemini 3 Pro and ChatGPT 5.2 Thinking gave "CORRECT URLs and summaries").

## operators.json

=== FIX | operators.json
OLD: animated_gif, player or summary_large_image. Reportedly covers only the last week.
NEW: animated_gif, player or summary_large_image. Reportedly covers only the last 7 to 8 days.
WHY: [MINOR] The source gives the span, as the first pass did for the reposts row — evidence: distilled/review3/raw/qai_tw/README.md line 137 ("`card_name:` only works for the last 7-8 days").

=== FIX | operators.json
OLD: Every reply in the conversation that started with a post.
NEW: Posts in the conversation that started with a post: direct replies and replies to those.
WHY: [HEDGE] The README does not claim the operator returns every reply — evidence: README.md line 57 ("Tweets that are part of a thread (direct replies and other replies)").

## Notes

=== NOTE
The eight items the first pass checked by targeted search only were read in full here, source by source. Results: "Search in the place's language and on its country domain" (1 fix); "Find documents and files by file type and URL" (1 fix, two unsupported claims); "When stuck, remove terms" (1 fix); "Choose the right tool for the job" (2 fixes); "Use AI to find vocabulary, then search with it" (supported: subtopics prompt and keyword lists from two models in the 2023 post, "what do you call" in the 2024 post, "crosier" from a photo in the March 2025 post); "Give the model documents you have vetted" (2 fixes); "Ask AI specific questions about images, and decide yourself" (2 fixes); tool notes dated 2014-09-17 (Alchemy, 50K chunks, ImportXML, filter by entity type: supported) and 2024-02-08 / 2024-03-28 (Bard stopped accepting pasted Frankenstein "around page 15", ChatGPT4 accepted the upload; URL gave 6 entries, text file worked better: supported).

=== NOTE
"Every few months" outside my slice: line 1608 ("Keep a pruned list of your sources, with a reason for each": "Every few months, check how much time your feeds take and cut the ones that are not worth it"). If that sentence rests on the same 2023 alerts post (data/text/3843919237623711673.txt), the interval is unsupported there too; the post says "After a week" and "prune them as necessary". The owning reviewer should check which source that sentence cites.

=== NOTE
"Find the term of art, then search again with it": two general sentences have no support in the seven SearchReSearch posts and may come from Digital Witness ch. 6 (not available here): "The best keywords are specific to the subject and almost certain to be on the page you want" and "Words from a field also find pages written by people in that field. Medical words find pages by doctors, legal words find pages by lawyers, and local slang finds pages from that region." They sit next to the Digital Witness example, so I left them. Check them when the book is supplied. The other Digital Witness passages in my slice (two captions for one video; material surfacing months or years later, slang terms in alerts) are unverified for the same reason, as in the first pass.

=== NOTE
"Limit the search to the authoritative or local domain": `site:.sy` is the guide's own illustration (no cited post uses it; they use .gov, .de, .nj.gov, ftp.consrv.ca.gov), and "reader comments that rank low in a general search" is not in the four cited posts. Both are harmless method statements; I did not change them. "Compare outlets by running one query on each": the first pass could not find "check the credentials of the analyst"; it is supported by the 2014 Crimea post, where Russell looks up the analyst quoted by Stars and Stripes (Christian Le Mière) and his institute (data/text/7720356989971188052.txt, paragraph beginning "For completeness, I looked up").

=== NOTE
"Never trust AI on facts about named people": the last two sentences ("If a chatbot says it has nothing on someone, that is not evidence that nothing exists. A plain web search may find the person at once.") are only loosely supported: in the 2024 composers post both models missed a real foundation (DoubleA Foundation) that exists. No post in the three cited shows a web search finding a person "at once". Left as method advice; the coordinator may want "at once" removed.

=== NOTE
Worked cases: all six were re-read against the answer posts. I found no errors. The three AI cases keep their hedges ("The post does not say how he found it", "The post gives no figure for Khufu's pyramid", "The post does not give a source for that figure"). In "The magazine's claim about Roman statues" the tool is described as "an AI chat search tool built on GPT-4"; the post calls it "ChatGPT-4", sent by a friend at Microsoft, with footnote links. The description is defensible but "ChatGPT-4" would match the source exactly.

=== NOTE
operators.json: the Google rows and all X rows were re-read against the two saved source documents. Apart from the two fixes above they match, including the eight first-pass fixes now in the file. The JSON stays valid after both fixes (plain text inside existing strings, no quotes or backslashes added).

=== NOTE
Checklist (15 steps): no citations of its own. Each step agrees with the techniques it links, and step 8 now carries the 2023 date for the engines that reuse an index. No change proposed. Chapter introductions (lines 1306 and 1430): general statements that the chapters support; no change.

## Coverage

- Items in slice: 92 in lessons.md (26 Query craft techniques, 22 AI techniques, 6 worked cases, 23 tool notes, 15 checklist steps), and 2 chapter introductions, plus operators.json (16 Google rows, 36 X rows, 2 intros, advanced_page, 2 "gone" lists).
- Checked sentence by sentence against the source: the 8 items the first pass only searched (cited posts read in full); 40 further techniques (each specific claim traced to a passage in a cited source; the passages were located by search and then read in context, and the shorter posts were read whole); 6 cases (answer posts; the deaths case read whole, the other five checked claim by claim against the passages); 23 tool notes (5 re-checked against the post: 2014-09-17, 2024-02-08/03-28, geocode 2017, AI or Not 2023, AROUND 2010; the rest read for consistency with the first-pass evidence); all 52 operator rows.
- Fixes: 27. lessons.md 25: ERROR 15 (two of these also fix a CLARITY point, named in their WHY lines), HEDGE 3, DATED 2, CITATION 2, CLARITY 1, CLARITY+DATED 2. operators.json 2: MINOR 1, HEDGE 1.
- Clarity: every item in the slice was read for the points in the brief. Five fixes fix a clarity point (three tagged CLARITY first, two inside ERROR fixes); other items read clearly after the 2026-12-04 rewrite and were left alone.
- Not verifiable: the three Digital Witness passages and the two general sentences noted above (book not in this container); the currency of any tool or operator (no live tests).
- Not done in full: 15 of the longer SearchReSearch posts behind the 40 techniques were not read end to end; I read the passages that hold each cited claim. A claim placed in a part I did not read would have shown as a missing keyword, and each such miss was followed up (it produced the fixes above).
- Fetches: none.
