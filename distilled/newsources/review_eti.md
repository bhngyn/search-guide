=== FIX | techniques_eti.txt
OLD: A beneficial owner is the person who profits from a company or property, whoever the legal owner is.
NEW: A beneficial owner is the person who profits from a company, whoever the legal owner is.
WHY: companies.html defines the term for a company only ("the person who financially benefits from a company", companies.txt l. 864-866); "or property" is added.

=== FIX | techniques_eti.txt
OLD: Other papers still need a human signature or a real address.
NEW: Other papers often still need a person to sign them, or give a real address.
WHY: Hedge dropped: source says these dealings "often" require a real human to sign for the company (companies.txt l. 999-1002).

=== FIX | techniques_eti.txt
OLD: It gives the date, at least to the month, the weight, the product code and the ports.
NEW: It usually also gives the date, at least to the month, the weight, the product code and the ports.
WHY: Source says the details vary by country and the data "usually includes" these fields (supply-chain.txt l. 755-773); the draft states them as always present.

=== FIX | techniques_eti.txt
OLD: If one country does not publish them, try the country at the other end of the trade.
NEW: If one country's records are not for sale, try the country at the other end of the trade.
WHY: Source speaks of a country not making customs data "available for purchase", not of publishing it (supply-chain.txt l. 696-699).

=== FIX | techniques_eti.txt
OLD: Its first six digits are international, and countries add digits to make eight or ten.
NEW: Codes often run to eight or ten digits, and at that length each country usually sets its own classification.
WHY: The chapter never says the first six digits are international; it says codes are "often" defined to eight or 10 digits and at those levels are "usually" set by countries, not the WCO (supply-chain.txt l. 736-739).

=== FIX | techniques_eti.txt
OLD: The codes are revised every few years.
NEW: The codes are reviewed, and sometimes changed, every few years.
WHY: Source: codes are "reviewed and sometimes adjusted every few years" (supply-chain.txt l. 739-741); the draft drops "sometimes".

=== FIX | techniques_eti.txt
OLD: Do it near the end, when most of the work is done. Send a polite written list of questions about the allegations.
NEW: It is usually easiest to do it near the end, when most of the work is done. One easy way is to make contact politely, then send a written list of questions about the allegations.
WHY: Hedges dropped: source says "Generally speaking, it's easiest" after most of the work, and calls the written questions "One easy way" (interviews.txt l. 2126-2132).

=== FIX | techniques_eti.txt
OLD: Contact tells the subject what you know. It can expose you and your sources, who may then be threatened, deny what they said or withdraw.
NEW: Contact can sometimes expose you, your work and your sources to interference. Your sources may then be threatened, deny what they said, or ask you not to use their interview.
WHY: "tells the subject what you know" is not in the source; it says contact "will sometimes expose" you, your work and sources "to interference", and sources may "ask you not to use the interview", not withdraw (interviews.txt l. 2134-2140). Also removes the loose "It".

=== FIX | techniques_eti.txt
OLD: To link a ship to a factory, mine or port facility, look for ships that berth beside it for hours.
NEW: To link a ship to a company's port facility, look for ships that stay berthed right beside it for several hours.
WHY: Source describes only ships berthed "several hours" right next to a company's facility in the port (supply-chain.txt l. 660-662); "factory, mine" is added.

=== FIX | techniques_eti.txt
OLD: A change in reported draught can therefore tell loading from unloading.
NEW: A change in reported draught can therefore help to tell loading from unloading.
WHY: Source calls draught "another indicator" and says it is "not always clear" whether a ship is loading or unloading (supply-chain.txt l. 683-684); the draft is too firm.

=== FIX | techniques_eti.txt
OLD: Only three items separated the two: a mayor's statement, a recording of the chief executive, and samples of the company's effluent.
NEW: Only three items separated the two: a mayor's statement, a recording of the chief executive, and samples of the waste water from the company's pipeline.
WHY: Style: "effluent" is unexplained jargon; source row is "Water samples of the effluent of the pipeline" (evaluate-evidence.txt l. 872).

=== FIX | cases_manhattan_deed.md
OLD: The Kit calls this a reasonable lead that Griffin's money was behind the purchase, and says it is not proof.
NEW: The Kit calls this a reasonable lead that Griffin's money might be behind the purchase, and says it is not proof.
WHY: Hedge dropped: source says "a reasonable lead that Griffin's money might be behind the purchase" (osint-ocean.txt, paragraph after the Citadel CEO search).

=== NOTE
All six Kit URLs are in data/tacticaltech_sources.json (check_citations.py: 0 not in allowlist). Citation titles match the page headings. Years follow the last-updated year: companies.html is "Published April 2020 / Last updated June 2021" (cited 2021) and interviews.html is "Published October 2019 / updated November 2021" (cited 2021); supply-chain 2019, evaluate-evidence 2020, osint-ocean 2021 and web 2023 match their pages. If the coordinator prefers first-published years, companies and interviews would change.

=== NOTE
All three OLD: lines match distilled/lessons.md exactly, the three `after:` techniques are in the named chapters, and every [[...]] title resolves (the case's first link resolves only once the new technique in techniques_eti.txt is applied). No copied wording found: a 6-word n-gram comparison against the six source pages matched only names, figures and the quoted "a bit of a cheat".

=== NOTE
Case order differs from the source. The Kit's author searched the New York State register and OpenCorporates after reading the deed, for NYCP LLC and K.P. Holdings together. The draft puts the NYCP LLC register searches in "The obvious approach" as if tried first. The facts are right; only the order is rearranged. Left unchanged.

=== NOTE
Three sentences are inferences from the source, not statements in it. I left them because each follows directly from the cited text, but the coordinator may want to cut them: (1) "Evidence that fits every explanation does not help you choose between them." (the Kit's table shows this but does not say it); (2) "Compare several tracking sites, because their coverage differs." (the Kit says each service tends to run its own receiver network with a coverage map, and that other services may help); (3) the case lesson "A shell company cannot sign a deed, so a person must." (the companies chapter says such papers "often" need a real human to sign).

=== NOTE
The Kit names the signatory on the deed and the wife of the former Aramark chief executive. Both drafts leave these names out, which suits the guide's privacy advice; keep it that way. The Berkeley Protocol text has nothing on a right of reply, and I found no conflict with the Protocol in any item. The case's first sentence in "The question" is 31 words; it is clear, so I did not change it.

SUMMARY: 7 items checked, 12 fixes, 0 drops
