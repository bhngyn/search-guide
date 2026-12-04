# Verify: Digital Witness ch. 11–13 (slug dw_11-13), 2026-12-04

Every page below was checked with `pdftotext -f N -l N -layout "guides/Digital Witness.pdf"` on the PDF itself.

## 1. Pages cited in the existing drafts (`techniques_dw_11-13.txt`)

### Extension: Reduce the impact of graphic material (ch. 12)
- PDF p. 479 — OK. Give your freshest hours to the worst material; plan an enjoyable activity right after exposure.
- PDF p. 480 — OK. Surprise makes footage worse; think about what an item may show before opening it.
- PDF p. 482 — OK. Watch muted first; isolate the useful audio; transcribe; work where others cannot hear.
- Missing page: "mix other tasks, such as writing and admin, into the day" starts at the foot of **PDF p. 478** (the bullet runs on to 479). Suggest adding a p. 478 link.

### Extension: Make resilience a team practice (ch. 12)
- PDF p. 481 — OK. Warn and ask before sharing; warn even if it did not upset you; no unlabelled links by email or chat; label distressing items when archiving.
- PDF p. 484 — OK. Monitor helplessness; connect with people working for change; share good news; define success by what you control.
- PDF p. 485 — OK. Only 38 per cent felt their workplace culture would let them comfortably ask for help (also stated on PDF p. 467).
- Missing page: "Feeling helpless raises the risk of trauma" is on **PDF p. 483** (section 4.7). Suggest adding p. 483.

### Extension: List everyone your work could put at risk (ch. 11)
- PDF p. 439 — OK. Investigators can take their name off a report, others in the chain cannot; contacting sources creates new risk; risk changes as conflict progresses (continues onto p. 440).
- PDF p. 440 — OK (end of the "risk changes" passage; investigators acting on behalf of people with less agency).
- Missing page: "the witness, the person filming and the uploader face the most risk and have the least say" is at the foot of **PDF p. 438** (section 2.3 opens there). Suggest adding p. 438.

### Extension: Plan your opsec from a threat model (ch. 11, ch. 13)
- ch. 11 PDF p. 444 — OK. Using Tor can itself alert authorities; security measures should follow the threat.
- ch. 13 PDF p. 507 — OK for the list (victims' and witnesses' details, coordinates, timelines, raw footage, internal working notes). The point that this store is valuable to adversaries is at the top of **PDF p. 508**; suggest adding p. 508.
- ch. 13 PDF p. 530 — OK. Variation in workflows enlarges the attack surface; reliance on personal laptops and phones.

### New technique: Handle leaked and breached data with extra care (ch. 11)
- PDF p. 432 — OK. Leave out an unverified dataset from an anonymous source, since one false item can undermine the investigation.
- PDF p. 448 — OK. Ask about the intent and means of whoever released it; verify transparently; redact before publishing; a trusted gatekeeper institution; explain provenance and limits.
- Optional: "the people in a leak did not choose to publish it" is on PDF p. 447.
- Duplicate check: `lessons.md` has "Validate leaked files against themselves and each other" (Verification & provenance), which is about technical checks on file metadata. The draft is about the ethics of using leaks, so it is not a duplicate. Consider a cross-reference sentence.

### Page-number note in notes file
The notes' "page-number problem" is settled: the user chose "PDF p. N" on 2026-12-04, and all citations here use it.

## 2. New drafts (`techniques_dw_11-13_new.txt`): 8 extensions, 1 new technique, 0 tool notes, 0 cases

| Draft | Pages cited and what each supports |
|---|---|
| EXT Know the warning signs of vicarious trauma | 468 (being upset is not by itself harm; most people are resilient); 469 (repeated exposure is the risk; thoughts of harm call for immediate support; prior trauma begins); 471 (perfectionism; minimising your own harm compared with victims); 475 (Dart Center signs: intrusive images, numbness, life meaningless, self-medication incl. overwork); 477 (CBT, EMDR, prolonged exposure; untreated PTSD worse); 483 (personal link to the material); 489 (2015 Twitter autoplay of the killing of two journalists) |
| EXT Make resilience a team practice (separate from the existing draft: organisational duties) | 485–486 (Antares principles: written policy, pre-assignment training, ongoing monitoring, support after incidents and at end of assignment); 487 (mental health in risk assessments; check-ins; raise it at job interviews and induction); 488 (peer support linked to better outcomes). Merge script will combine it with the existing extension of the same line (dry run confirmed). |
| EXT Weigh a research identity against platform rules and honesty | 431 (pseudonymous profile to join closed groups not justified, even if secret); 434 (breaking terms or law may invalidate what is gathered); 445 (no subterfuge toward victims, per Amnesty; asking a perpetrator for consent alerts them; capture full post before deletion). Matches the Berkeley Protocol. |
| EXT Test whether what you publish gives away a private place | 453–454 (blurring may be undone in future). Mosaic point not repeated: the line "Treat public data as private" already has it. |
| EXT Treat public data as private when it can be combined | 522 (real-time data on asylum seekers' routes in the Horn of Africa could aid smugglers and traffickers); 523 (mosaic effect; demographically identifiable information); 524 (the analysis is more sensitive than its public parts) |
| EXT Describe people and evidence in neutral, exact words | 429–430 ("Racists Getting Fired" named a woman whose profile was faked by her ex-boyfriend; investigations at employer and university before retraction) |
| EXT Keep your own phone, accounts and habits out of the research | 529 (volunteers hard to hold to procedures; mobility, travel to repressive home countries); 530 (personal devices); 534 (security baseline for all stakeholders) |
| EXT Treat "not found" as weak evidence (Sensemaking) | 442 (crowd-sourced flight and marine tracking thin in some regions); 443 (open government data uneven) |
| NEW Prepare for attacks on you and your team once your work is public (after "Check a suspicious pop-up…") | 437–438 (fake accounts impersonating a Bellingcat researcher, at least twelve in 2018); 509 (spear-phishing attachments, remote-access trojan recording keystrokes, camera, microphone, files); 513 (Facebook changed photo settings so friends-only photos became public); 516 (investigators become political targets); 518 (Citizen Lab "tainted leaks"); 519 (Bellingcat and DFRLab staff doxxed and trolled); 531 (platforms lack protective defaults such as 2FA and tagging limits) |

Gap check for the new technique: `lessons.md` has 0 hits for "harass", "doxx", "two-factor", "2FA", "tainted". Phishing is covered as a lure to check ("Check a suspicious pop-up…", Dekens case), not as a threat aimed at the investigator after publication. Two sentences are practical advice inferred from the chapter rather than stated in it: "check what is online about you and your family" (inferred from the doxxing passage) and "keep the originals of your files and reports" (inferred from the tainted-leaks passage). Remove them if only stated advice is wanted.

## 3. Candidates from the notes: drafted or skipped

| Candidate | Result |
|---|---|
| Future de-anonymisation (ch. 11, 453–454) | Drafted: extension of "Test whether what you publish…" (de-blurring only; mosaic already covered). |
| No deception toward victims; perpetrator consent and capture (ch. 11, 445) | Drafted: extension of "Weigh a research identity…". |
| Breaking terms of service (ch. 11, 430–435) | Drafted: one sentence plus citations, in the same extension. |
| Crowdsourcing and gamification (ch. 11, 440–441, 448–449) | Skipped. Advice for organisations running open crowd investigations or game-style tasking; niche for this guide's readers, and the chapter itself says the evidence is thin (2018 views). |
| Uneven data coverage (ch. 11, 442–444) | Drafted: one sentence in "Treat 'not found' as weak evidence". The Facebook/Twitter API comparison (444) is out of date (2018) and left out. Overlap check: the ch. 14 slice drafts "Ask what never gets posted online", which is about posting behaviour; this point is about data-source coverage. |
| Doxxing risk (ch. 11, 428–430) | Drafted: extension of "Describe people and evidence…" (verify before naming). The dual-use point (a how-to can help an abuser) is left out as general framing. |
| Personal links to the material (ch. 12, 482–483) | Drafted: in the "Know the warning signs…" extension. |
| Volunteers and students (ch. 13, 528–529) | Drafted: extension of "Keep your own phone, accounts and habits…" (the opsec line was already extended by the existing drafts). |
| Platforms not built for at-risk users (ch. 13, 531–532) | Drafted: in the new technique (2FA, tagging, re-check privacy settings). |

## 4. Newly read sections: what else was skipped and why

- Ch. 12 PDF 466–468 (DSM definition of PTSD, 2013 DSM change on work-related exposure through media): clinical background, not a technique. Survey figures (19.4% PTSD, 2015) skipped as statistics without action.
- Ch. 12 PDF 470–471 (family history, education level, social support, non-trauma stress, marginalised communities, poor working conditions): only the risk factors an individual can act on or watch for were kept.
- Ch. 12 PDF 476–477 (grounding, attention switching, telling colleagues and managers): partly covered by the existing "step back, talk to colleagues" text; grounding exercises left out as clinical self-help.
- Ch. 12 PDF 489–490 (designing trauma-aware tools: default mute, auto-blur, break prompts): advice for tool builders. Kept only the user-side autoplay point; labelling in archives is already in the existing draft.
- Ch. 12 PDF 491–498: conclusion and endnotes. Nothing to add.
- Ch. 13 PDF 509–510 (FireEye 2015 report on hacked Syrian opposition Skype chats): example only; the spyware mechanism is used in the new technique.
- Ch. 13 PDF 511, 514–515 (students' social media exposure; device fingerprinting defeats ad-blockers): duplicates of the existing opsec line (fingerprint, separate personal accounts).
- Ch. 13 PDF 513 (perpetrators infiltrating activist groups by posing as activists): skipped; mainly relevant to activists running groups, not to researchers.
- Ch. 13 PDF 517–518, 519 (disinformation against the White Helmets; Assam and Rakhine rumours): context for the threat; covered elsewhere in verification chapters.
- Ch. 13 PDF 526–527 (data experimentation, Ebola call-records): aimed at humanitarian technology projects; out of scope.
- Ch. 13 PDF 532–534 (visibility vs anonymity; closing remarks): the baseline-security recommendation is cited in the volunteers extension.

## 5. Outdated or conflicting
- Ch. 11 PDF 444 Facebook API restriction and Twitter API comparison (2018): out of date, not used.
- Ch. 11 PDF 454 GDPR worries and deepfake outlook (2018–19): not used.
- The 2015 Twitter autoplay example is dated in the text; autoplay settings exist on most platforms but their names change, so the advice is phrased generally.
- No conflicts with the Berkeley Protocol found. Ch. 11's stand on false profiles and terms of service matches Protocol pp. 28–29 and 41.
