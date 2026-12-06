=== FIX | techniques_caulfield.txt
OLD: News sites often show wire stories for a few weeks and then remove them.
NEW: Caulfield says the Times shows AP stories for only a few weeks and then removes them.
WHY: p. 36 describes only the New York Times and Associated Press ("displayed on the site for a few weeks, then roll off"); it does not say news sites in general often do this (pdftotext -f 46).

=== FIX | techniques_caulfield.txt
OLD: Content that stirs strong emotion spreads fastest, and people who want to mislead use this. Anger, delight or the wish to share at once tells you nothing about whether the claim is true.
NEW: Researchers have found that content which stirs strong emotion spreads fastest. Caulfield says activists and advocates use this to get past readers' guard. People tend to skip checking when they react strongly to a claim.
WHY: pp. 8–9 attribute the spread finding to researchers and name "savvy activists and advocates", not people who want to mislead; the "tells you nothing" sentence is not in the book or in SIFT, while p. 8 does say people tend to ignore verification when they react strongly (pdftotext -f 18 -l 19). Also splits a 28-word sentence.

=== FIX | techniques_caulfield.txt
OLD: The archived copies showed the same story dated March, then June, then September, then November.
NEW: The live page was dated 11 November. Archived copies of the same story were dated 24 March, then 16 June, then 11 September.
WHY: pp. 160–161: November 11 is the date on the live page, not on an archived copy; the Wayback copies show March 24, June 16 and September 11 (pdftotext -f 170 -l 171).

=== FIX | techniques_caulfield.txt
OLD: The site had changed the date so that the story kept looking like breaking news.
NEW: Caulfield says hoax sites often move the date forward like this, because people share a story more readily when it looks like breaking news.
WHY: p. 161 gives the motive as a general, hedged statement about hoax sites ("often do this ... to increase the share rate"), not as an established fact about this site (pdftotext -f 171).

=== FIX | techniques_caulfield.txt
OLD: Caulfield searched an archive for a 1973 Los Angeles Times headline, "Nixon Sees 'Witch-Hunt'". The archive's text read "Nixon sees witch-hunt Sears insiders say", because it had run on into a Sears advert beside the story. The page image showed what was printed.
NEW: Caulfield searched three newspaper archives through Google for a 1973 Los Angeles Times headline, "Nixon Sees 'Witch-Hunt'". The search result read "Nixon sees witch-hunt Sears insiders say". Caulfield concluded that the software had run the headline on into a Sears advert beside the story. The free page image was blurry, but it was enough to show the real headline.
WHY: p. 211 is one Google query with site: across three archives, and the garbled text is the search result; p. 213 says the text "must have included the Sears ad" (his inference) and that the free image is a blurry thumbnail, enough to spot the headline (pdftotext -f 221 -l 224).

=== FIX | techniques_caulfield.txt
OLD: Treat the direct answer that a search engine shows above the results as one more result. Caulfield describes three ways it fails.
NEW: Treat the direct answer that Google shows above the results as one more result. In 2017 Caulfield described three ways it can fail.
WHY: pp. 181–189 are only about Google's answer panel as it behaved in 2017, and say it "malfunctions frequently enough", not always; the draft generalised to all search engines and presented dated behaviour as current (pdftotext -f 191 -l 199).

=== NOTE
ABCNews.com.co (date technique): the draft's spelling is kept. The book's running text on p. 159 says "ABCNews.co", but the URL it prints on p. 162 is abcnews.com.co, so the draft matches the address the source itself gives.

=== NOTE
Snippets extension: the book names "two major problems" on p. 183 but then sets out three under separate headings (False Simplicity, Misleading Highlights, Blatant Misinformation), so "three ways" is kept. The Ku Klux Klan example (five presidents, sourced to a Nigerian newspaper "of uncertain stature") is on p. 185–186 and is accurate.

=== NOTE
All page links check out: printed 7–9, 29–31, 35–37, 159–161, 181–189 and 211–214 are PDF pages 17, 39, 45, 169, 191 and 221 (printed + 10). The SIFT "Stop" move supports "find out what the item is ... before you use or share it". Both extensions only insert whole sentences and append one citation; all three OLD lines match `lessons.md` exactly; chapter names, `after:` titles and both `[[...]]` links resolve; `check_citations.py` passes on both files; no run of 8 or more words is copied from any source.

=== NOTE
Digital Digging: both items match the free posts (dated 23 April 2025 and 20 November 2025) and need no fix. The SynthID sentences keep the source's hedge ("probably by an editing tool" for Gemini's "usually indicates ... a tool like Magic Editor") and are dated in the text. The post was written on the day Google launched the feature, so Gemini's behaviour may have changed since; the extension is worded as a dated observation, which is right. `@SynthID` is in backticks but is not a row in `operators.json`, so the build should leave it as plain code.

=== NOTE
Nothing in either file conflicts with the Berkeley Protocol or with the guide's Protocol-based advice.

SUMMARY: 7 items checked, 6 fixes, 0 drops
