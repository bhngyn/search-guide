# Prose audit report: rw_query

applied 21, unchanged 4, flagged 0, cut proposals 0

### APPLIED tech-963 (Find the term of art, then search again with it.)

**Old:** A term of art is the word specialists use for something. Begin with a plain description of what you see or suspect. Then scan the snippets, the URLs and the first good pages for unfamiliar words. Russell calls this scanning anti-reading. Search again with the expert's term (for example "H pile", "progression map", "rights-of-way"). This step solves more stuck searches than any operator does. The term often turns up in a weak source or a foreign-language URL. In a library database, open the full record of a good hit and reuse the subject terms assigned to it. A librarian searching PsycInfo for unintended consequences found subject terms such as Intention and Social Processes to combine with the phrase. The best keywords are specific to the subject and almost certain to be on the page you want. To find a list of Syrian officers accused over chemical attacks, the names of two suspects together work better than Syria plus chemical weapons, because few other pages would name both. Medical words find pages by doctors, legal words pages by lawyers, and local slang pages from that region.

**New:** A term of art is the word that specialists use for something. Searching with it solves more stuck searches than any operator does. Begin with a plain description of what you see or suspect. Then scan the snippets, the URLs and the first good pages of results for words you do not know. Russell calls this kind of scanning anti-reading. Search again with the specialists' term, for example "H pile", "progression map" or "rights-of-way". The term often turns up in a weak source or in a foreign-language URL. A library database is another place to find such terms. Open the full record of a good result and reuse the subject terms that the database assigned to it. For example, a librarian searching the PsycInfo database for unintended consequences found subject terms such as Intention and Social Processes, which the librarian could then combine with that phrase. The best keywords are specific to the subject and almost certain to be on the page you want. For example, to find a list of Syrian officers accused over chemical attacks, search for the names of two suspects together. This works better than searching for Syria plus chemical weapons, because few other pages would name both suspects. Words from a field also find pages written by people in that field. Medical words find pages by doctors, legal words find pages by lawyers, and local slang finds pages from that region.

### APPLIED tech-965 (Search every name a place, person or thing has had.)

**Old:** Places have historical, colloquial, official and transliterated names. Each name finds a different set of sources. Keep a running list of every variant you meet. Run the same query once per name. For older material, use the vocabulary of the period. This includes dated or offensive terms, because archives indexed material under them. Organizations change names too. A university's Department of Hygiene became a Division of Hygiene in 1927 and part of a Department of Public Health in 1941, so a person's old department may survive only under a later name.

**New:** A place can have historical, colloquial, official and transliterated names. Each name finds a different set of sources. Keep a running list of every variant you meet, and run the same query once for each name. For older material, use the vocabulary of the period, including dated or offensive terms, because archives indexed material under those terms. Organizations change names too. For example, a university's Department of Hygiene became a Division of Hygiene in 1927 and part of a Department of Public Health in 1941. So you may find a person's old department only under one of its later names.

### APPLIED tech-967 (Fill in the blank with a quoted phrase plus `*`.)

**Old:** Take a standard sentence from a known document, one that recurs with small changes. Quote it, and replace the part that changes with `*`. This finds the next edition of a recurring report, other instances of the same phenomenon, or other people quoted on a topic.

**New:** Some sentences recur in many documents with only small changes, such as a standard sentence in a regular report. Take such a sentence from a document you know. Put it in quotation marks, and replace the part that changes with `*`, the wildcard operator, which stands for any missing words. This search finds the next edition of a recurring report, other cases of the same kind of event, or other people quoted on a topic.

### APPLIED tech-969 (Limit the search to the authoritative or local domain.)

**Old:** Use `site:` with an agency host (`site:cdc.gov`), a whole TLD (`site:.gov`, `site:.sy`), a city or county site, or one newspaper. A TLD, or top-level domain, is the last part of a web address. This finds technical reports, local records and reader comments that rank low in a general search. `site:` needs a real hostname or TLD. US states have no TLD of their own. Before you trust a search with zero results, check that the domain really is `nj.gov`, for example.

**New:** Use `site:` to limit a search to one website or one group of websites. You can give it an agency's host name (`site:cdc.gov`), a whole TLD (`site:.gov`, `site:.sy`), a city or county site, or one newspaper. A TLD, or top-level domain, is the last part of a web address. Searching this way finds technical reports, local records and reader comments that rank low in a general search. `site:` needs a real hostname (the name of a website) or a real TLD. US states have no TLD of their own. So before you trust a search that gives zero results, check that the domain is correct, for example that the state's domain really is `nj.gov`.

### APPLIED tech-971 (Search in the language and on the country domain of the place.)

**Old:** Searching in English misses most sources about events abroad. Find the local term of art. Direct translation is risky because of loan words and false cognates, which are words that look alike in two languages but mean different things. Combine the term with the ccTLD (the country's domain ending). Read the results through translation.

**New:** Searching in English misses most sources about events abroad. Find the local term of art, the word that specialists in that place use. Direct translation is risky because of loan words, which are words taken from another language, and false cognates, which are words that look alike in two languages but mean different things. Combine the local term with the ccTLD (the country's domain ending, the last part of web addresses in that country). Read the results through translation.

### APPLIED tech-973 (Compare perspectives by running one query across named outlets.)

**Old:** For a contested event, run the same terms with `site:` restricted to several outlets in turn. Include national, state-aligned and local-language outlets. Then check the credentials of the analyst each outlet cites.

**New:** When an event is contested, different outlets may describe it differently. Run the same search terms on several outlets in turn, using `site:` to limit each search to one outlet. Include national outlets, state-aligned outlets (outlets that follow the government's line) and outlets in the local language. Then check the credentials of the analyst that each outlet cites.

### APPLIED tech-975 (Use proximity to find connections between two entities.) (forced)

**Old:** Google's undocumented `AROUND(n)` operator asks for two names within n words of each other. It behaves inconsistently, so check the snippets and do not assume it worked. Scan the snippets for the connection. Skip the travel ads and other irrelevant results. The operator works for two people, two places, or a claim and its subject. You can also search from both ends: research each entity separately and look for a person, place or group that appears in both. Check any link found this way. In the blog's own example, the shared link later turned out to be wrong and the post was corrected.

**New:** There are two ways to find a connection between two names. First, use Google's `AROUND(n)` operator, which Google does not document. It asks for two names within n words of each other. It works for two people, two places, or a claim and its subject. Scan the snippets for the connection, and skip the travel ads and other irrelevant results. The operator behaves inconsistently, so check the snippets and do not assume it worked. Second, search from both ends. Research each name separately, and look for a person, place or group that appears in both sets of results. Check any connection you find this way. In the blog's own example, the shared connection later turned out to be wrong, and the post was corrected.

### APPLIED tech-977 (Exclude unwanted results, but sparingly.)

**Old:** Sometimes a famous near-match or one dominant site fills the results. Remove it with `-term` or `-site:`. Choose a short word that is unlikely to appear in the true answer. Stop before the exclusions start to remove good pages too.

**New:** Sometimes the results are filled by one dominant site, or by something famous whose name closely matches your words. Remove it with `-term` or `-site:`. The minus sign tells the engine to leave out pages with that word or from that site. Choose a short word that is unlikely to appear in the true answer. Use few exclusions, and stop before they start to remove good pages too.

### APPLIED tech-979 (Keep your assumptions out of the first query.)

**Old:** Leave out your hypothesis, the specific numbers in the claim, and locations you have assumed. Search neutral words ("behavior", not "aggressive"). Read the whole results page to test the premise before you narrow the search. This matters even more with LLM search (AI chatbot search), which tends to repeat a biased premise back to you. The people who post about an event describe it in their own terms. One may caption a video as soldiers massacring protesters, another as police repelling a terrorist attack. Search with the words each side would use, as well as neutral ones.

**New:** Leave three things out of your first query: your hypothesis, the specific numbers in the claim, and any locations you have assumed. Search with neutral words, for example "behavior", not "aggressive". Read the whole results page to test your premise, the idea you started with, before you narrow the search. This matters even more with LLM search (search through an AI chatbot), because it tends to repeat a biased premise back to you. There is a second point. The people who post about an event describe it in their own terms. One person may caption a video as soldiers massacring protesters, and another may caption it as police repelling a terrorist attack. So search with the words each side would use, as well as with neutral words.

### APPLIED tech-981 (Don't take the top result as the answer.) (forced)

**Old:** Ranking is not a check on truth. A student searching for the capital of the Belgian Congo in 1923 copied Kinshasa from the first result. That was the capital of a later country. Boma was the capital until 1926. A search about Holocaust crematoria returned revisionist sites in the top three places. Open the pages and read past the first few results, especially on topics you know little about.

**New:** A high ranking does not show that a result is true. For example, a student searching for the capital of the Belgian Congo in 1923 copied Kinshasa from the first result. But Kinshasa was the capital of a later country. Boma was the capital until 1926, so Boma was the right answer for 1923. In another example, a search about Holocaust crematoria returned revisionist sites in the top three places. Open the pages and read past the first few results, especially on topics you know little about.

### APPLIED tech-983 (See results without personalization in a private window.)

**Old:** In 2021 Google News tailored its stories to your past activity on Google and YouTube and to topics you follow. To see the generic stream, open a private (incognito) browser window. Compare it with your usual results when you need to know what other people are likely to see.

**New:** In 2021 Google News chose stories for you based on your past activity on Google and YouTube and on topics you follow. To see the stories it shows to everyone, open a private (incognito) browser window. Compare those results with your usual results when you need to know what other people are likely to see.

### APPLIED tech-985 (Quote only the reliable fragment.)

**Old:** Memory, OCR (software that turns scanned pages into text) and retellings all change the wording. Quote a short, distinctive fragment instead of the whole sentence. Keep details you trust, such as an author's name. Drop details you might be misremembering. Then read the context to see who is actually being quoted.

**New:** Memory, OCR (software that turns scanned pages into text) and retellings all change the wording of a quotation. So search for a short, distinctive fragment of the quotation instead of the whole sentence. Keep details you trust, such as an author's name. Drop details you might be misremembering. Then read the text around each match to see who is actually being quoted.

### APPLIED tech-987 (Force literal matching when the engine changes your query.)

**Old:** Search engines substitute synonyms, correct spellings and localize results without telling you. This can ruin searches for rare surnames, transliterations and codes. Put the single word in quotes or switch to Verbatim, Google's exact-match mode. Supply your own synonyms with `OR` and do not rely on the engine's.

**New:** Search engines change your query without telling you. They substitute synonyms, correct spellings and adjust results to your location. These changes can ruin searches for rare surnames, transliterations and codes. Put the single word in quotes, or switch to Verbatim, Google's exact-match mode. Supply your own synonyms with `OR` and do not rely on the engine's.

### APPLIED tech-989 (Log where and how you searched, and rerun the decisive queries.)

**Old:** Results depend on the engine, your location and the date. Rankings change from week to week. The same query can give local results in one country and different results in another. A browser address bar can treat some queries differently from the search engine's own box. Each tool also has its own syntax: quotation marks that work in Google made a desktop file search fail. For each key query, log the engine, the country, the date and whether you were signed in. Before you treat a ranking or a missing result as evidence, rerun the query in another engine or with another region setting. A private window helps here too.

**New:** Search results depend on the engine, your location and the date. Rankings change from week to week. The same query can give local results in one country and different results in another. A browser's address bar can treat some queries differently from the search engine's own search box. Each tool also has its own syntax. For example, quotation marks that work in Google made a desktop file search (a search of the files on a computer) fail. For each key query, write down the engine, the country, the date and whether you were signed in. Before you treat a ranking or a missing result as evidence, run the query again in another engine or with another region setting. Running it in a private window helps too.

### APPLIED tech-991 (Find documents and files by file type and URL.)

**Old:** `filetype:pdf` plus an exact title finds reports. It also finds legitimate preprint copies of paywalled papers. A preprint is an author's version posted before journal publication. `inurl:` with a filename, product code or directory pattern finds pages that have moved. It also finds other sites that reuse the same file. Read how a site arranges its paths, such as year folders or page numbers in filenames. Then you can point `site:` at a single directory.

**New:** Two operators help you find documents and files. First, `filetype:pdf` plus an exact title finds reports. It also finds legitimate preprint copies of paywalled papers, which you would otherwise have to pay to read. A preprint is an author's version of a paper, posted before journal publication. Second, `inurl:` with a filename, product code or directory pattern finds pages that have moved. It also finds other sites that reuse the same file. It also helps to read how a site arranges its paths (the part of a web address after the site name), such as folders for each year or page numbers in filenames. Then you can point `site:` at a single directory.

### APPLIED tech-993 (Limit by time.)

**Old:** Use date filters or `before:`/`after:` to find the current version of rules or figures that change fast. In image search, move the date window forward step by step. This finds the earliest appearance of a picture or meme and shows how it changed.

**New:** Limiting a search by time has two uses. First, use date filters or `before:`/`after:` to find the current version of rules or figures that change fast. Second, in image search, move the date window forward step by step. This finds the earliest appearance of a picture or meme and shows how it changed.

### APPLIED tech-995 (Turn key queries into alerts.)

**Old:** An alert runs a search for you repeatedly and emails you new results. Build each alert from `site:` plus the exact form of the name that the source uses. Set up one alert per synonym phrase, so you can see which phrases produce results. Some chatbots can also run a search on a schedule and email a summary (ChatGPT and Gemini offered this in 2025). Write the task as a standing brief: what to search, the time window, the kinds of sources you want and the format of the summary. Keep sensitive case details out of these tasks, because they run on someone else's service. Every few months, review your feeds and drop the ones you no longer read. Material about an event can surface months or years later, so keep searches running for the life of an investigation.

**New:** An alert runs a search for you repeatedly and emails you new results. Build each alert from `site:` plus the exact form of the name that the source uses. Set up a separate alert for each synonym phrase, so you can see which phrases produce results. Some chatbots can also run a search on a schedule and email you a summary. ChatGPT and Gemini offered this in 2025. Write such a task as a standing brief, a set of instructions it follows each time: what to search, the time window, the kinds of sources you want and the format of the summary. Keep sensitive case details out of these tasks, because they run on someone else's service. Every few months, review your feeds and drop the ones you no longer read. Material about an event can surface months or years later, so keep these searches running for as long as the investigation lasts.

### APPLIED tech-999 (Search a platform's own search differently from a web engine.)

**Old:** A site's built-in search can be stricter than a web search engine. A long query of remembered words failed on Facebook, although every word was in the post. One rare word that was certainly in the post found it in fifth place. Start a platform search with the single rarest word you are sure of, then add terms. Web search engines cannot see most posts inside platforms such as Facebook. If the item was also published on an open website, search that site with `site:` and a quoted phrase, and use the wildcard operator for words you are unsure of.

**New:** A site's built-in search can be stricter than a web search engine. For example, a search on Facebook with a long query of remembered words failed to find a post, although every word was in the post. A search for one rare word that was certainly in the post found it in fifth place. So start a platform search with the single rarest word you are sure of, then add more words. Web search engines cannot see most posts inside platforms such as Facebook. But if the item was also published on an open website, search that site with `site:` and a quoted phrase. Use the wildcard operator, which stands for any missing words, in place of words you are unsure of.

### APPLIED tech-1001 (Look for words that mix two alphabets.)

**Old:** In Kyrgyzstan, officials hid at least 72 tenders (invitations to bid for government contracts) from ordinary searches. They did it by typing Latin letters that look like Cyrillic ones. To catch this, scrape the procurement listings, which means collecting them with a program. Then flag words that mix the two alphabets. Words written entirely in Latin letters mean little, since tender titles often include brand names.

**New:** In Kyrgyzstan, officials hid at least 72 tenders (invitations to bid for government contracts) from ordinary searches. They did it by typing Latin letters that look like Cyrillic ones, so searches in Cyrillic did not match those words. To catch this, scrape the procurement listings, which means collecting them with a program. Then flag words that mix the two alphabets. Words written entirely in Latin letters mean little, because tender titles often include brand names.

### APPLIED tech-1003 (In a language you don't read, build a glossary first.)

**Old:** Start with an overview of the main actors, factions and places. Translate their names into the original script and search with them. Then switch to the spellings the groups themselves use, since machine translation can get names wrong. Use text recognition (OCR) on text in images and releases, and expect to fix its errors.

**New:** Before you search in a language you don't read, build a glossary, a list of the key names and terms. Start with an overview of the main actors, factions and places. Translate their names into the original script and search with those names. Then switch to the spellings that the groups themselves use, because machine translation can get names wrong. Use text recognition (OCR) to read text in images and releases, and expect to fix its errors.

### APPLIED tool-1062 (A search engine limited to a list of sites)

**Old:** Google Custom Search Engine is now called Programmable Search Engine. You can still restrict it to sites you list. Whole-web search is being phased out.

**New:** Google Custom Search Engine is now called Programmable Search Engine. You can still restrict it to sites you list. Its option to search the whole web is being phased out.
