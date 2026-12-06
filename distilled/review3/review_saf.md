# Review: Working safely & ethically (key `saf`, lessons.md lines 1707–1845)

=== FIX | lessons.md
OLD: Know what your own devices record: location history can be turned on or off for each device, and it is one way a phone adds GPS coordinates to photos.
NEW: Know what your own devices record. On Android in 2014, Russell showed that location history could be turned on or off for each device, and that the phone's location reporting was how his photos got their GPS coordinates.
WHY: [DATED] A 2014 Android settings walk-through is presented as a current, general fact, and it merges two separate settings — evidence: data/text/8786240737702140369.txt, lesson 6: "To change the tracking behavior on Android… turn Location Reporting on/off. (This is how your photos get the Lat/Long EXIF data.)… activate 'Location History' on a device-by-device basis".

=== FIX | lessons.md
OLD: In 2018 Dutch journalists traced 23 incidents
NEW: In an investigation published in 2018, Dutch journalists traced 23 incidents
WHY: [MINOR] The work was done in 2017 (the case in the same chapter says "In 2017"); 2018 is the publication date — evidence: distilled/review3/raw/saf/dutch-police-social-media-activity-raise-privacy-concerns.txt: "On April 12, 2017, we met…", "spent the last six months investigating", article dated February 10, 2018.

=== FIX | lessons.md
OLD: This meant that the officer's profile was being suggested to those criminals.
NEW: This most likely meant that the officer's profile was being suggested to those criminals.
WHY: [HEDGE] The source hedges this inference — evidence: distilled/rescreen2/raw/osint/osintme/text/2022_01_17_examples-of-opsec-and-privacy-fails-when-doing-osint.txt, "Unwanted friends": "their own profile is most likely being suggested to all those people".

=== FIX | lessons.md
OLD: One file name named the species, and another named the island group.
NEW: In the 2015 quiz a file name gave the animal's common name. Of the 2017 quiz Russell wrote that the saved files' names showed all the identifying information.
WHY: [ERROR] Neither cited post says a file name named the island group. The 2015 post says the file name "had the animal name" (Honeycomb Cowfish); the 2017 post says only that the filenames showed "all of the identifying information" — evidence: data/text/40177948090909368.txt line 11; data/text/6264382590037760488.txt line 41.

=== FIX | lessons.md
OLD: three apps fetched link previews from the sender's own IP address: Slack, WhatsApp, and Apple Messages on a computer.
NEW: four apps fetched link previews from the sender's own IP address: Slack, WhatsApp, Wire, and Apple Messages on a computer.
WHY: [MINOR] The source's tests found the same for Wire; leaving it out of a list headed by a count reads as if Wire did not expose the sender (the case in this chapter mentions Wire only for its missing headers) — evidence: distilled/review3/raw/saf/how-to-blow-your-online-cover-with-url-previews.txt, "Wire": "When you post a URL from the app both on desktop and on your mobile phone your public IP address will show up in the logs."

=== FIX | lessons.md
OLD: It notes that playing ten minutes of the video game Tetris has been shown to have this effect in laboratory settings.
NEW: It notes that in laboratory studies ten minutes of the video game Tetris did the same.
WHY: [COPY] Run of eight words taken from the source without quotation marks — evidence: distilled/newsources/raw/wellbeing/gcjt_handling-traumatic-imagery-developing-standard-operating-procedure.txt line 148: "Playing ten-minutes of Tetris… has been shown to have this effect in lab settings".

=== FIX | lessons.md
OLD: Bellingcat gives its staff sessions with trauma psychologists, and its volunteers are free to skip graphic material.
NEW: Bellingcat gives its staff sessions with trauma psychologists. One of its volunteers said he is happy to leave the more graphic material to the professionals, and the article reminds volunteers that they can stop at any moment.
WHY: [MINOR] The article does not state a policy that volunteers may skip graphic material; it reports one volunteer's view and a reminder — evidence: distilled/review3/raw/saf/how-to-maintain-mental-hygiene-as-an-open-source-researcher.txt: "he is happy to 'let the professionals' work with the more graphic content"; "try to keep in mind that you are able to stop doing this work at any moment"; "one-one-one sessions with clinical psychologists who are experts in trauma".

=== NOTE
Digital Witness is not available in this container, so every claim that rests on it is unverified here (internal consistency only; nothing found inconsistent). Items in this slice that cite it, with the claims I could not trace to any other cited source:
- "Handle leaked and breached data with extra care." — the whole item (its only citation is Digital Witness ch. 11).
- "List everyone your work could put at risk." — the sentences on who has least say, taking your name off a report, and contact itself creating danger.
- "Treat public data as private when it can be combined." — group data, the Horn of Africa example, and "your own analysis can be more sensitive".
- "Test whether what you publish gives away a private place." — "Future tools may undo blurring…" and the last three sentences.
- "Ask for consent before you republish footage of people." — the 2009 Iran example, the four questions, and "Set a stricter bar for children, minorities and disabled people" (none of these is in the Protocol p. 14 or the WITNESS field guide pp. 173, 181).
- "Describe people and evidence in neutral, exact words." — the site that reported racist posts to employers and the faked profile.
- "Plan opsec from a threat model; keep identities apart." — Tor drawing the authorities' attention; the team's files as a target.
- "Weigh a research identity against the rules and honesty." — Amnesty International's guidelines, the suspected-perpetrator exception, and the two points from the ethics chapter.
- "Keep your own phone and accounts out of the research." — the closing sentences on volunteers and students.
- "Don't let your research alert the subject." — "Do not like, follow or comment…" and "A public statement, a published finding, or even a query…".
- "Prepare for attacks once your work is public." — everything before the WITNESS tip sheet (doxxing, twelve fake accounts in 2018, spyware attachments, tainted leaks, privacy settings changing).
- "Reduce the impact of graphic material." — surprise, working where others cannot hear, partial screenshots, and other details not in Dekens, Dart Center, Eyewitness Media Hub or Al Jazeera.
- "Know the warning signs of vicarious trauma, and act on them." — most of the item, including CBT and EMDR, the risk factors, thoughts of self-harm, and the 2015 on-air killing shown by autoplay.
- "Make resilience a team practice." and "If you manage a team, make asking for help normal." — the parts not in the Protocol pp. 47–49, Bellingcat, Dart Center or the Eyewitness Media Hub report (for example "peer support, which is linked to fewer symptoms", and defining success by what you control).

=== NOTE
"Don't let your research alert the subject." says "Do not like, follow or comment on the accounts you are studying." One of the item's own cited sources, Bellingcat's 2022 TikTok guide, tells researchers to follow accounts from the research account ("Follow valuable accounts, inspect their followers/following…", distilled/review3/raw/saf/how-to-investigate-tiktok-using-tiktok-ukraine-research.txt line 118). The "do not follow" advice presumably comes from Digital Witness ch. 5 p. 186, which I cannot open. No fix proposed; the coordinator may want to check the book, or soften the sentence to "Do not like or comment on, and think before you follow, …".

=== NOTE
Page-number convention for WITNESS PDFs. For "Community-based Approaches to Verification" (pp. 25–26) and the C2PA report (pp. 11–12), the cited numbers are PDF page numbers; the numbers printed on those pages are one lower and one higher respectively (community.pdf PDF 25–26 print "24", "25"; c2pa PDF 11–12 print "12", "13"). The claims are on the cited PDF pages, so I made no change; this is only a flag in case the guide's rule for WITNESS documents is printed pages. For "Archiving Video for Human Rights", "Video as Evidence Field Guide" and "7 Digital safety tips", PDF and cited numbers agree with the content (pp. 52, 71, 156–157, 160; 173, 178, 181–183, 185; 3–4, 10).

=== NOTE
Sources fetched for this review and saved under distilled/review3/raw/saf/: fourteen Bellingcat articles and the Ukrainian Archive Kherson page (from the citation URLs), and two WITNESS PDFs reached from the cited library.witness.org product pages: the C2PA report (the product page's own S3 link) and "Concealing Identity" (the library's S3 bucket; the product page itself links only a MediaFire copy, which I did not use). Both PDFs support the claims cited to them. I could not confirm the year 2014 for "Concealing Identity" (the sheet is marked V 1.0 with no date).

=== NOTE
Currency. The tool note "Link previews in messaging apps" (2019) and the case "The chat app that visited a new server" are dated and the note ends "Apps change, so test the ones you use", so no fix. I did not test whether Skype, Wire's and Skype's preview settings, Genymotion, or Polar's explore feature exist today; the four tool notes carry [unverified], which matches distilled/newsources/toolnotes_status.md (entries 151–153: "not in toolkit"; Polar "keep"). The fourth note (Isolated research browsers, 2026) is supported by the OSINTme post, including "five", the $1,500 figure and the on-premises warning (which the post makes about Ericom Shield).

## Coverage

- Items in slice: 44 (37 techniques, 3 worked cases, 4 tool notes), plus the chapter introduction.
- Checked against the source text: 43. Every non–Digital Witness citation was opened and read at the cited page or post (Berkeley Protocol by PDF page, Eurojust/ICC, Murad Code and its Practitioner's Guide, Eyewitness Media Hub, Dart Center, Al Jazeera handbook, WITNESS PDFs, Exposing the Invisible, OSINTme, Dutch OSINT Guy, SearchReSearch, Bellingcat, Ukrainian Archive).
- Fully supported by the sources I could open: 36 items (including all three worked cases and three of four tool notes). All citation titles, years, URLs and page anchors checked were correct (Protocol anchors = printed page + 13; Eurojust + 2).
- Fixes: 7 — ERROR 1, HEDGE 1, DATED 1, COPY 1, MINOR 3. No CITATION or CONFLICT fixes; no conflict with the Berkeley Protocol found.
- Could not verify:
  - "Handle leaked and breached data with extra care." — cites only Digital Witness (not in this container).
  - The Digital Witness-only sentences in 14 other techniques, listed in the first NOTE. Their other citations were checked and support the rest of each item.
  - The year of WITNESS's "Concealing Identity" tip sheet (2014).
