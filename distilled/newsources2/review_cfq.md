=== FIX | techniques_cfq.txt
OLD: Reports that repeat a local story from far away often get its details wrong.
NEW: Reports that repeat a local story from far away can get its details wrong.
WHY: The book shows one downstream report with "a bunch of things wrong" (p. 49) and says the facts are more complex than "most of the tertiary coverage" conveys (p. 71); it never says such reports "often" err (pdftotext -f 59, -f 81).

=== FIX | techniques_cfq.txt
OLD: Caulfield notes that before the Iraq war the Knight Ridder news agency was in general far more reliable on faulty intelligence than The New York Times.
NEW: Caulfield notes that in the months before the Iraq war, reporting on faulty intelligence by the Knight Ridder news agency was generally far more reliable than that of The New York Times.
WHY: Paraphrase: the draft ran 10 consecutive words identical to p. 128 ("the Iraq War, the Knight Ridder news agency was in general ..."); the rewording keeps the facts and the hedge "in general" (pdftotext -f 138).

=== FIX | techniques_cfq.txt
OLD: He made one in a couple of minutes to show how easy it is.
NEW: He made one himself as an example.
WHY: p. 149 says "I made this one a couple minutes ago", which is when he made it, not how long it took; the book does not say it took minutes (pdftotext -f 159).

=== FIX | techniques_cfq.txt
OLD: A blog headline said that a European scientific journal had concluded
NEW: A blog article claimed that a European scientific journal had concluded
WHY: p. 108 says the headline is wrong "as is their claim" that a European scientific journal concluded this; the book attributes the claim to the article, not specifically to its headline (pdftotext -f 118).

=== FIX | techniques_cfq.txt
OLD: and that leading journals sometimes publish junk.
NEW: and that leading journals occasionally publish junk.
WHY: Hedge: p. 103 says "occasionally", which is weaker than "sometimes" (pdftotext -f 113).

=== FIX | techniques_cfq.txt
OLD: a block of flats with a lot of wood on the outside.
NEW: a block of flats built with a lot of visible wood.
WHY: The Quiztime post says only that wood has "a very prominent presence in these apartments"; it does not say the wood is on the outside (mq_you-have-been-doing-osint-and-you-didnt-know-it).

=== FIX | techniques_cfq.txt
OLD: Television news can be searched in the same way. In 2017 Caulfield described the Internet Archive's TV News Archive, which searched the captions
NEW: Some television news could be searched in the same way. In 2017 Caulfield described the Internet Archive's TV News Archive, which at that time searched the captions
WHY: Dated tool: the lead-in sentence was in the present tense and so presented a 2017 service as current; its status today was not checked (rescreen_cfq.md). The rest of the passage is already in the past tense and matches pp. 177–179 (pdftotext -f 187 -l 189).

=== FIX | techniques_cfq.txt
OLD: Ask four questions in order. What do I know? What does this mean? What do I need to know? How do I find out? Only the last question is about tools. Write the answers down. When you get stuck
NEW: Ask his four questions in order: "What do I know?", "What does this mean?", "What do I need to know?" and "How do I find out?" Only the last question is about tools. When you get stuck
WHY: Two things. The four questions are Nixintel's exact words (16 consecutive words), so they must be in quotation marks as an attributed quote. "Write the answers down" is in neither cited post (he says only that he "should really set this out in a table"), so it is an added instruction.

=== FIX | techniques_cfq.txt
OLD: as the most trustworthy source of medical consensus and read its position.
NEW: as the body he would most trust to state the medical consensus, and read its position.
WHY: Paraphrase: "the most trustworthy source of medical consensus" is the book's own phrase on p. 119, seven words in a row (pdftotext -f 129).

=== NOTE
All 14 items (6 new techniques, 8 extensions) were checked against the source text. Locations are right: every Caulfield link has #page = printed page + 10 and the printed pages hold the content; the Quiztime, Nixintel and Digital Digging posts match their titles, years and allowlist entries. All 8 OLD: lines are in lessons.md exactly, each NEW: line only inserts whole sentences and appends citations, every `after:` title exists, and both [[...]] links resolve. check_citations.py passes on the file. No item conflicts with the Berkeley Protocol.

=== NOTE
Overlap check (full text of the closest techniques read): no item is already taught, so there are no drops. Nearest neighbours, all judged different in substance: "Prepare your sources before a crisis breaks." and "Trace every claim back to whoever first recorded it." (local outlet); "Rate the source and the information separately." (outlet's record); "Map how your sources relate and who makes the claim." (screenshots, which it mentions only as copies); "Define the question before you search." and "Work out why a search is hard before choosing what next." (four planning questions); "Check the official weather record for the date and place." (the shadows extension uses the record to choose a day, not to test a claimed date).

=== NOTE
One partial overlap for the coordinator: the sentence added to "When image matching fails, describe the image in words." ("When a first match names the area, search again in the local language.") repeats in substance "Search in the place's language and on its country domain." It is acceptable as a worked example in an extension, but a ` See: [[Search in the place's language and on its country domain]].` before the citations would be better than teaching it twice.

=== NOTE
TV News Archive: after the fix above the passage is clearly dated ("In 2017 Caulfield described ... at that time searched", "Caulfield noted that Google did not index such collections"). Nobody checked whether the archive still works or still starts at 2009; if the user wants it as current practice it needs a check and probably a tool note with a status chip.

=== NOTE
Style: the shadows extension adds three separate pieces of advice in one example (weather record to pick the day; measure the bearing in Google Earth; watch for joined Street View runs). All are accurate to the 2019 post, but the technique is now long (about 330 words). The local-outlet technique also carries two full examples. The coordinator may want to trim; I did not propose cuts because nothing is wrong. The Mission Impossible item correctly leaves out the station name, which the post spells "Kelesti".

SUMMARY: 14 items checked, 9 fixes, 0 drops
