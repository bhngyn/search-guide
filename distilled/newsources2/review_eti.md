=== FIX | techniques_eti.txt
OLD: Then check for companies registered to the person's spouse, children or other close relatives.
NEW: If you are researching a person, also check for companies registered to that person's spouse, children or other close relatives.
WHY: Loose reference: the item is about a company's filings and no person has been introduced; companies.txt l. 764 gives this tip for "your person of interest" (STYLE_BRIEF point 4).

=== FIX | techniques_eti.txt
OLD: After these steps, far fewer ships and buyers are left to check.
NEW: The example does not name the buyer at this stage. The country has four bauxite mines, so the trade figures alone could not show which of the six countries this mine supplied.
WHY: Added claim: supply-chain.txt ll. 565–587 says only that the few smelters give "a relatively narrow field of inquiry" and that with four mines "you can't yet determine which country is supplied"; it never says far fewer ships and buyers are left.

=== FIX | techniques_eti.txt
OLD: This holds even when a single batch cannot be traced.
NEW: In the Kit's example the mixing happens at the smelter, so any product made with that smelter's aluminium is potentially linked to the mine.
WHY: The sentence is not in the source; supply-chain.txt ll. 888–895 says products from the smelter are "potentially contaminated" with the controversial bauxite, and that hedge was missing.

=== FIX | techniques_eti.txt
OLD: A researcher went through historical WHOIS records and found hundreds of domains that were first registered with the same phone number and Yahoo email address.
NEW: A researcher went through historical WHOIS records. The records showed that hundreds of domains had first been registered using one phone number and one Yahoo email address.
WHY: Paraphrase: 10 consecutive words identical to web.txt ll. 445–446 ("registered with the same phone number and Yahoo email address").

=== FIX | techniques_eti.txt
OLD: They can include the author's name, or the name of the person who owns the computer, and the dates when the file was created and changed.
NEW: They can include the name of the author or of the computer's owner, and the dates when the file was created and changed.
WHY: Paraphrase: 10 consecutive words identical to web.txt ll. 828–829 ("or the name of the person who owns the computer").

=== FIX | techniques_eti.txt
OLD: A source is not strong or weak in itself. Its strength depends on what it says.
NEW: A source is often not strong or weak in itself. Its strength often depends on what it says.
WHY: Hedge: evaluate-evidence.txt ll. 707–710 says the strength of a source "is often dependent on" the information, rather than being inherently strong or weak "all the time".

=== FIX | techniques_eti.txt
OLD: Such companies value their reputation highly and respond strongly when it is threatened.
NEW: Such companies value their reputation highly and often respond strongly when it is threatened.
WHY: Hedge: supply-chain.txt ll. 1001–1002 says "they often respond strongly".

=== FIX | techniques_eti.txt
OLD: A search like this can also turn up passwords that someone has left in a public file. The Kit's authors set themselves four rules for that case. Do not share the passwords. Encrypt any file you download. Never test or use the passwords. Tell the administrator of the site. Their own test search found real usernames and passwords for two institutions, one of them a North American high school. They told the school, and the list has since been removed.
NEW: Passwords are sometimes left in public documents on a web server. The Kit says to search for them only on a site that you manage, or one whose manager has given you permission. If you still come across a list of passwords, follow the four rules the Kit's authors set themselves. Do not share the passwords. Encrypt any file you download. Never test or use the passwords. Tell the administrator of the site.
WHY: The draft left out the Kit's limit (google-dorking.txt ll. 739–741: restrict password searches to a site you manage or have permission for) and wrongly tied the find to a name search; the authors' find came from a password search of the whole web without `site:` (ll. 748–769), which the guide should not present as a model next to "Stay passive".

=== FIX | techniques_eti.txt
OLD: The address was that of a law firm, and a partner there had worked with a hedge fund called Baupost Group. A phone call to Baupost confirmed that Decagon was its subsidiary.
NEW: The address was that of a law firm, and a partner there had worked with Baupost Group, a hedge fund. Baupost then confirmed by phone that Decagon was its subsidiary.
WHY: Paraphrase: 13 consecutive words identical to companies.txt ll. 1033–1034 ("hedge fund called Baupost Group. A phone call to Baupost confirmed that Decagon").

=== FIX | techniques_eti.txt
OLD: the beneficial owners of companies with oil, gas or mining licences or contracts in their countries.
NEW: the beneficial owners of companies that hold licences or contracts for oil, gas or mining in their countries.
WHY: Paraphrase: 9 consecutive words identical to companies.txt l. 1041 ("beneficial owners of companies with oil, gas, or mining").

=== FIX | techniques_eti.txt
OLD: In 2018 a US journalist's blog changed its robots.txt file
NEW: In 2018 a journalist's blog changed its robots.txt file
WHY: web-archive.txt ll. 506–519 says "journalist Joy-Ann Reid" and gives no nationality; "US" is added.

=== FIX | techniques_eti.txt
OLD: The site's access log records the archive's visit, and an attentive administrator may realise that someone is archiving the page.
NEW: Most websites keep an access log, which records the archive's visit, and an attentive administrator may realise that someone is archiving the page.
WHY: Hedge: web-archive.txt l. 193 says an access log is something "that most websites keep", not every site.

=== FIX | techniques_eti.txt
OLD: Using a mobile phone on a mobile network may be safe where you live and dangerous for a contact in a high-risk area.
NEW: A call or message over an ordinary mobile network may be safe where you live and dangerous for a contact in a high-risk area.
WHY: Paraphrase: 11 consecutive words identical to safety.txt ll. 876–877 ("using a mobile phone on a mobile network may be safe").

=== FIX | techniques_eti.txt
OLD: Repeated visits to that page from one location might make the company aware of your research.
NEW: Repeated visits to that page from one location might alert the company to your research.
WHY: Paraphrase: 9 consecutive words identical to safety.txt ll. 730–731 ("location might make the company aware of your research").

=== NOTE
Overlap check: for all 14 new techniques and 2 tool notes I read the full text of the closest existing techniques in lessons.md (Read company filings; Trace property through the assessor; Find the hidden owner; Trace a component; Find who shipped to whom; Look for the lawsuit; Find the office required to keep the record; Check a domain's ownership history; Link anonymous sites through shared tracking IDs; Find copies of a fake site; Rate the source and the information separately; Grade your confidence; Give the people you accuse a chance to reply; Plan opsec; Hide your connection; Keep your own phone and accounts out; Vary your sources; Don't let your research alert the subject; Check what your own files reveal; Handle leaked and breached data). None already gives the same instruction, so nothing is dropped for overlap. lessons.md has no text on registered agents, wealth declarations, cadastres, Comtrade, mixing points, election regulators, reverse WHOIS by registrant contact, document author fields on a subject's site, libel or SLAPPs, PGP metadata, or vetting crowdsourced reports.

=== NOTE
Protocol: no item conflicts with the Berkeley Protocol. The VPN extension cites the Kit only for WebRTC and DNS leaks and leak-test sites (web.txt ll. 288–293, 1236–1238), not for the Kit's claim that a VPN stops sites identifying you, so the guide's Protocol position (p. 39–40) is unchanged. The author-field item gives only the offline route and warns about online viewers; it does not repeat the Kit's Google Drive suggestion. No persona advice is added.

=== NOTE
Defensive dorking (**Search for what the web exposes about you and your organisation.**): kept with the FIX above, which removes the authors' open-web password search and restores the Kit's "own site or with permission" limit. The remaining text is about your own name and your own organisation only and links to "Stay passive". If the user wants no dorking item at all in the safety chapter, drop it; nothing else depends on it.

=== NOTE
**Give more weight to a statement that goes against the speaker's interest.** The title and the sentence "In both cases the statement that does not suit the company gets the higher rating" are the drafter's reading of the Kit's two tables, not the Kit's words. The Kit says only that a source's strength often depends on the information, and that the source's motivation matters (evaluate-evidence.txt ll. 703–711). The four ratings quoted are correct. In the same tables the local council report also rises from medium to strong, and the anonymous letter and the politician's tweet stay weak both ways, so interest is not the only factor. The coordinator may prefer to say "The Kit's tables suggest" in that sentence.

=== NOTE
RDRS tool note, chip `[still works]`: I fetched icann.org/rdrs-en again on 2026-12-06 (HTTP 200). The page says the ICANN Board directed that RDRS keep operating for up to two more years after the pilot ended in November 2025, and it lists a usage report for July–September 2026. So the chip is honest for "the service is running"; the note already says that the success of research requests was not tested. ICANN's page also says requests go only to registrars that take part in the service. That limit is not in the Kit, so I did not add it; the coordinator may wish to.

=== NOTE
Wayback tool note, chip `[unverified]`: correct, nothing was tested. The page is dated "Published April 2019" only, but its calendar example carries an editor's note "as of July 2023", so parts of it were touched later; the allowlist year 2019 is kept.

=== NOTE
Minor points left unchanged. (1) The author-field item dates the Campbell Brown article to 2014 from the Salon link's address (2014/07/23); the Kit's text gives no year. (2) "Search every address and phone number in a company's filings" holds three checks (addresses, phone and fax numbers, relatives); it reads clearly but is more than one instruction. (3) "a two-storey office building in Wilmington, Delaware" and "not yet filed with the registrar, such as" each match the Kit for 8 words, at the limit and mostly names or set terms. (4) All `[[...]]` links and `after:` titles resolve; every EXTENSION OLD: line is in lessons.md exactly, and each NEW: line only inserts whole sentences and appends citations; check_citations.py reports 0 links outside the allowlists. I did not run the apply_additions dry run, because it writes a preview file into this folder.

SUMMARY: 26 items checked, 14 fixes, 0 drops
