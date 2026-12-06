=== FIX | techniques_vh.txt
OLD: A file said to list every project since 1947 held 6,352 of more than 15,000.
NEW: In December 2014 a file said to list every project since 1947 held 6,352 of more than 15,000. The Bank later corrected it.
WHY: Source dates the file (version of 7 Dec 2014) and notes the Bank corrected it by 12 Feb 2015 (16,215 records); the draft dropped that limit (raw/vh12/txt/p39.txt, "1. Is the data complete?").

=== FIX | techniques_vh.txt
OLD: Seventeen projects approved between 1986 and 1989 were still marked active.
NEW: Seventeen projects approved in 1986, 1987 and 1989 were still marked active.
WHY: Source says "17 projects approved in 1986, 1987 and 1989"; "between 1986 and 1989" wrongly includes 1988 (p39.txt, "4. Assessing data integrity").

=== FIX | techniques_vh.txt
OLD: In 2014 Bellingcat did this for the Buk missile launcher linked to the downing of flight MH17. The searches found posts by people with no link to one another who had seen the convoy pass.
NEW: Bellingcat did this for the Buk missile launcher tied to the shooting down of flight MH17 in July 2014. The searches found videos of a convoy carrying the same launcher through Russia towards the Ukrainian border. The videos were on social media accounts and websites that belonged to different people.
WHY: Source dates the downing (17 July 2014), not the research; it says the finds were videos of a convoy in Russia on accounts and sites "which belonged to different individuals", not posts by unlinked people who saw it pass; also removes a 9-word run shared with the source (p40.txt, last section).

=== FIX | techniques_vh.txt
OLD: In November 2019 the BBC found that pro-Boris Johnson Facebook accounts that looked like bots were run by people pretending to be bots.
NEW: The BBC found that accounts posting similar pro-Boris Johnson messages on Facebook in November 2019 were run by people pretending to be bots.
WHY: In the source November 2019 is when the messages were posted, not when the BBC reported; the source says the accounts posted similar messages, not that they "looked like bots" (vh3 chapter 3 .body, "How to recognize bots").

=== FIX | techniques_vh.txt
OLD: So read the account by hand before you rely on any tool's score, and report which signals you found.
NEW: So read the account by hand before you rely on any tool's score, and list every signal that makes the account suspicious.
WHY: The chapter says to check accounts manually first and to catalogue and weigh all the factors that make an account suspicious (Ole Pütz); it gives no instruction to report the signals (vh3 chapter 3 .body, "Steps to investigate" and final section).

=== FIX | techniques_vh.txt
OLD: If you cannot, describe what the accounts did and say what you do not know.
NEW: If you cannot answer with confidence, do not make the accusation.
WHY: Nimmo says a researcher who cannot answer the question with confidence "should steer clear of making the accusation"; the advice to describe behaviour and state unknowns is not in either cited chapter (vh3 chapter 11 .body, last paragraph).

=== FIX | techniques_vh.txt
OLD: Choose a sentence from the third or fourth paragraph or later, as Ben Nimmo of Graphika advises. Operations that copy an article often rewrite the headline and the opening, but rarely the rest.
NEW: In a longer text, choose a sentence from the third or fourth paragraph or later, as Ben Nimmo of Graphika advises. Operations that copy an article have been known to rewrite the headline and the opening, and are less likely to change the rest.
WHY: Source hedges: "especially with longer texts", operations "have been known to" edit headlines and ledes and are "less likely" to edit the body; "often ... but rarely" is stronger (vh3 chapter 11 .body, content clues).

=== FIX | techniques_vh.txt
OLD: The reporters then phoned him.
NEW: The reporters then phoned him, and he confirmed that he ran the account.
WHY: The example did not say what the call showed; source: "He confirmed that he was behind the ShamiWitness account" (raw/vh12/txt/p34.txt).

=== FIX | techniques_vh.txt
OLD: That answered the claim that the men in uniform were impostors.
NEW: That ruled out the reply Amnesty expected from the authorities, that the men were impostors using stolen equipment.
WHY: Source calls the impostor line "the predictable response by Nigerian authorities", an expected reply, not a claim it says was made (raw/vh12/txt/p41.txt).

=== FIX | cases_westpapua.md
OLD: Four domains had been registered with a fake name and a dummy email address, but with a real phone number.
NEW: Four domains had been registered under a false name and a throwaway email address. The phone number, though, was real.
WHY: Copied: 13 consecutive words match the source ("a fake name and a dummy email address, but with a real phone number", vh3 chapter 11b .body).

=== FIX | cases_westpapua.md
OLD: One employee had used a YouTube account in their own name to host a campaign video, which was embedded on one of the campaign's news sites.
NEW: One employee had opened a YouTube account under their own name and uploaded a campaign video to it. The video was embedded on one of the campaign's news sites.
WHY: Copied: 10 consecutive words match the source ("a YouTube account in their own name to host a", vh3 chapter 11b .body).

=== FIX | cases_westpapua.md
OLD: InsightID's co-founder had used his company email address to register 14 domains in one day.
NEW: InsightID's co-founder had registered 14 domains in one day with his company email address.
WHY: Copied: 9 consecutive words match the source ("used his company email address to register 14 domains", vh3 chapter 11b .body).

=== FIX | cases_westpapua.md
OLD: It later acknowledged the work in a social media post.
NEW: It later acknowledged the work in a social media post. The researchers could not identify the client who hired it.
WHY: The answer to "who ran them?" dropped the source's limit: "We were not able to identify the client who hired InsightID" (vh3 chapter 11b .body).

=== NOTE
Jacksonville example (extension to "Record an account's numeric ID, not only its username"): the year "2018" is not in the chapter text (vh3 chapter 10 names no date for the shooting). It comes from inventory_vh3.md item A10. I believe it is correct (August 2018) but could not confirm it from the downloaded source; keep it only if the coordinator accepts that, otherwise change "After a shooting in Jacksonville in 2018," to "After a shooting at a video game tournament in Jacksonville,".

=== NOTE
La Nación example: the draft says "More than 10,000 fathers owned expensive property or vehicles." The source sentence is ambiguous ("the fathers of roughly 75 students had monthly wages of more than US$2,000 ... and that over 10,000 of them owned expensive properties or vehicles"); "them" most likely means the fathers, so I left it. The draft's 53%, 6,352 and 167,000 figures all match p39.txt.

=== NOTE
Protocol: no conflict found. One point for the coordinator: the West Papua key step (entering a subject's phone number into WhatsApp) can expose the investigator's own number and contacts. The source does not discuss this, so I added nothing; the guide's existing Protocol-based advice on research identities applies, and a `See:` link from the case could be considered.

=== NOTE
Checks run: all four EXTENSION OLD lines occur exactly in distilled/lessons.md and each NEW only inserts whole sentences and appends citations; all [[...]] titles resolve (two to techniques added in techniques_vh.txt); scripts/check_citations.py passes on both files; every URL, title and year matches allowlist_vh12.json / allowlist_vh3.json (VH2 = 2015, VH3 = 2020). The handbooks are web chapters, so there are no page numbers to confirm; each item was checked against the chapter text in raw/vh12/txt/ and raw/vh3/*.body. The case has six steps and one Key step. No tool is presented as current.

SUMMARY: 10 items checked, 13 fixes, 0 drops
