# Inventory: legal and evidentiary guidance (key `legal`), 2026-12-06

Two documents were read in full where relevant. Both downloaded cleanly; copies and `pdftotext` output are in `distilled/newsources/raw/legal/`.

## Source documents

### 1. Eurojust / Genocide Network / ICC OTP: guidelines for civil society organisations

- **Title (as printed on the cover and in the PDF metadata):** *Documenting international crimes and human rights violations for accountability purposes: Guidelines for civil society organisations*. Eurojust's publication page gives a slightly different title: *Documenting International Crimes and Human Rights Violations for Criminal Accountability Purposes: Guidelines for Civil Society Organisations*.
- **Canonical URL (PDF):** https://www.eurojust.europa.eu/sites/default/files/assets/files/eurojust-icc-csos-guidelines.pdf
  - Landing page: https://www.eurojust.europa.eu/publication/documenting-international-crimes-and-human-rights-violations
  - The older PDF path, without `/files/` (`…/assets/eurojust-icc-csos-guidelines.pdf`), now returns 404. The copy on the EU's European Judicial Network site (`ejn-crimjust.europa.eu/ejnupload/CMT/Partners/eurojust-icc-csos-guidelines.pdf`) is byte-identical to the current Eurojust file. Same size (2,828,568 bytes), same PDF dates, and the extracted text is identical.
- **Authors/publishers:** Eurojust; the EU Network for investigation and prosecution of genocide, crimes against humanity and war crimes ("Genocide Network"); and the Office of the Prosecutor of the International Criminal Court. The foreword is signed by Karim A. A. Khan (ICC Prosecutor) and Ladislav Hamran (President of Eurojust).
- **Date and edition:** the landing page says "21 September 2022 | AVAILABLE IN 5 LANGUAGES" (EN, ES, FR, UK, AR). The back cover prints "2022", ISBN 978-92-9490-807-0, doi:10.2812/022603 and catalogue number QP-07-22-681-EN-C. The file's PDF metadata says it was created on 12 June 2023 and modified on 16 June 2023 (InDesign 18.3), so the file now served appears to be a 2023 re-export. It still carries the 2022 ISBN and date, and no edition statement or list of changes. I could not compare it with the original September 2022 file because that URL now returns 404. **No newer edition was found.** Web searches (Eurojust, ICC, eucrim) found only the 2022 edition. The document calls itself "a dynamic document that will be updated" (PDF p. 6 / printed p. 4). According to a web-search summary (I did not open the page itself), Eurojust's 2025 annual report mentions gathering feedback on the guidelines from more than 250 civil society organisations. That suggests a revision may be in progress, but none has been published. **Edition used: the 2022 edition (English), as served on 6 December 2026 (file dated June 2023).**
- **Format:** PDF, 64 pages, 2.8 MB, about 24,800 words.
- **Licence as printed:** the back cover (PDF p. 64) reads "© Eurojust, International Criminal Court" and "2022". No reuse licence is stated. Photos carry separate credits (© Shutterstock, © International Criminal Court, © Marcus Bleasdale, © Adobe Stock, © Equipo Argentino de Antropologia Forense / Columbia Law School Human Rights Clinic). **Treat as all rights reserved: paraphrase only.** Do not copy the Annex 1 consent template, the Annex 2 chain-of-custody template or the Annex 3 checklist.
- **Citable unit:** printed page numbers, which are present from the foreword (printed p. 2) onwards. **Offset: PDF page = printed page + 2.** I confirmed this with `pdftotext -f N -l N` on PDF pp. 7, 8, 9, 10, 12, 16, 17, 28, 29, 33, 34, 39, 40, 41, 49, 51 and 56, which show printed pp. 5, 6, 7, 8, 10, 14, 15, 26, 27, 31, 32, 37, 38, 39, 47, 49 and 54. Suggested citation form: `[Eurojust and ICC OTP, Documenting international crimes … Guidelines for civil society organisations, 2022, p. N](https://www.eurojust.europa.eu/sites/default/files/assets/files/eurojust-icc-csos-guidelines.pdf#page=N+2)`.
- **Relation to the Berkeley Protocol:** Section 9 (Online investigations) cites the Berkeley Protocol in its "Advanced version, 2020" (printed p. 32, fn 1). Its minimum capture set is the Protocol's. No conflict was found. One error should be flagged: on printed p. 32 the text says collection should include "the assignment of a hashtag", and fn 2 says tools "hashtag the information". The surrounding text and the checklist ("Calculate and record the hash value", p. 54) show that **hash** is meant. Never quote the word "hashtag" from this page. The same page also misspells "HTML" as "HTLM".

### 2. The Leiden Guidelines on the Use of Digitally Derived Evidence

- **Title:** *Leiden Guidelines on the Use of Digitally Derived Evidence in International Criminal Courts and Tribunals* ("DDE" = digitally derived evidence).
- **Canonical URL (PDF):** https://leiden-guidelines.com/assets/Leiden%20Guidelines%20on%20the%20Use%20of%20DDE%20in%20ICCTs%2020220404.pdf, linked from https://leiden-guidelines.com/resources/leiden-guidelines-english/. The same text is on the website in one page per section, with a stable anchor per guideline, for example https://leiden-guidelines.com/guidelines/a-videos/#a6-videos-can-be-admitted-into-evidence-if-relevance-and-prima-facie-authenticity-is-demonstrated-by-providing-information-about-the-date-the-location-the-events-depicted-the-author-the-source-andor-the-chain-of-custody. The anchors are very long, so I recommend citing the PDF.
- **Authors/publisher:** Kalshoven-Gieskes Forum on International Humanitarian Law (KGF), Leiden University. Authors: Sofia Aalto-Setälä, Luca Caroli, Julia Freytag, Maria F. Jaramillo Gomez and Joshua Lim. Supervisor: Sabrina K. Rewald. General coordination: Robert Heinsch. The project was started in 2019 by Emma Irving and Robert Heinsch and is funded by the Swiss FDFA (website).
- **Date:** no publication date is printed in the document. The file name contains "20220404", and the PDF metadata says it was created on 5 April 2022. Footnotes cite sources accessed up to January 2022. Cite it as **2022**. An Arabic translation is also posted. No later English edition was found on the site.
- **Format:** PDF, 55 pages, 1.1 MB, about 23,000 words, most of them in case-law footnotes.
- **Licence as printed:** the title page (PDF p. 1) says: "The research product delivered by the Kalshoven-Gieskes Forum on International Humanitarian Law presents intellectual property of the Forum and enjoys protection under the "Copyright Act" (Auteurswet) of the Kingdom of the Netherlands and the respective international and European". The sentence is cut off at that point in the PDF; the line is truncated on the page. The website states no licence. **Treat as all rights reserved: paraphrase only.**
- **Citable unit:** guideline numbers (A.1–A.8 videos, B.1–B.4 photographs, C.1–C.6 aerial/satellite images, D.1–D.9 intercepts, E.1–E.5 call data records, F.1–F.5 audio recordings) **plus printed page numbers**. **Offset: PDF page = printed page + 1.** I confirmed this with `pdftotext -f N -l N` on PDF pp. 11, 12, 15–20, 22–24, 27–29 and 51–55, which show printed pp. 10, 11, 14–19, 21–23, 26–28 and 50–54. Suggested citation form: `[Leiden Guidelines on the Use of Digitally Derived Evidence, 2022, guideline A.6, p. 16](…20220404.pdf#page=17)`.
- **Nature and limits:** it is a summary of case law from the ICC, ICTY, ICTR, IRMCT, SCSL and STL, with some national cases. It is written for lawyers putting evidence before a court, not for collectors. Each guideline states how judges have treated a type of material, so the practice lessons below are inferences for investigators. Draft text should say "judges at the ICC/ICTY …", not "you must". It does **not** cover social media posts or emails, because the authors found no authoritative guidance on them (printed pp. 8–9). Its case examples are mostly 2008–2019 decisions about broadcast media and Prosecution-held material. Where it cites a national case (Sakhanh, Sweden), it is a secondary source, and the guide may also want the judgment.

---

## Candidate teachings

Status check: `distilled/lessons.md` was grepped for each item's key terms. Technique titles are quoted exactly. Chapter names: "Collecting & preserving" (no `####` groups), "Working safely & ethically" (groups "Ethics and privacy", "Opsec", "Wellbeing"), "People, organizations & specialized collections" ("Asking people"), "Sensemaking & the research process" ("Frame the question", "Weigh the evidence", "Keep records and report"), "Verification & provenance" ("Trace the source", "Check the claim", "Check images, video and files"), "Geolocation & maps" ("Satellite and historical imagery", "Sun and shadow"), "Images & video" ("Video and audio").

### A. Eurojust / ICC OTP guidelines (2022)

**EJ-1. When a witness reaches you, record what they could speak about and how to reach them, not their full story.**
- **Teaching:** If the work is meant to support a future criminal case, a civil society group should not take detailed accounts. It should note which topics a person could speak about and record their contact details, so that the authorities can interview them later. Each extra detailed account risks harm to the person and inconsistencies that weaken their later evidence. Groups help most by identifying and locating victims and witnesses and mapping what happened, then passing that on early.
- **Location:** printed p. 5 (PDF 7), "Do no harm"; printed p. 14 (PDF 16), principles 1, 2 and 5.
- **Status:** NEW. The guide has no technique on contacting witnesses for accountability work. "Call or write to the person who knows." is about officials and experts. "List everyone your work could put at risk." mentions that contacting a filmer can endanger them, but does not cover how much to ask.
- **Durability:** durable.
- **Where:** People, organizations & specialized collections → `#### Asking people`. New technique: **"When a witness contacts you, note what they know, not their full account."**
- **Draft:** If your work may support a criminal case, do not take a detailed account from a witness. Each detailed retelling can harm the person, and differences between versions can weaken their evidence in court. Instead, write down which topics the person could speak about and how to reach them, and pass this to the investigating authorities. Eurojust and the ICC Prosecutor's office say this is how civil society groups help most: find and locate victims and witnesses, and map what happened, so that trained investigators can interview each person once.

**EJ-2. Ask whether a person has already been questioned, and do not question them again.**
- **Teaching:** Before taking any account, ask whether the person has already been questioned on the same facts, by your group, another group or the authorities. If so, do not question them again. Repeated accounts often lead to re-traumatisation, inconsistent accounts, fatigue, unwillingness to cooperate with official investigators, and more exposure to risk. Keep in regular contact with people who have given an account, because they may be sought years later.
- **Location:** printed p. 15 (PDF 17), "Re-questioning" and "Continuous contact"; checklist printed p. 47 (PDF 49).
- **Status:** NEW (grep for questioned / re-traumati / interview once found nothing relevant).
- **Durability:** durable.
- **Where:** `#### Asking people`. Merge into EJ-1 as a second paragraph, or make it a separate technique: **"Ask whether someone has already been questioned before you ask anything."**
- **Draft:** Before you ask a witness about events, ask whether anyone has already questioned them about the same events. This could be your own group, another group or the authorities. If someone has, do not question them again on those facts. Eurojust and the ICC Prosecutor's office list what repeated questioning often causes: renewed trauma, accounts that contradict each other, weariness, unwillingness to help official investigators, and more risk to the person. Stay in touch with people who have spoken to you, because investigators may look for them years later.

**EJ-3. Find out who else is already documenting the same events, and coordinate.**
- **Teaching:** When several groups document the same events with different methods, people get questioned repeatedly and evidence gets worse ("over-documentation"). Map other initiatives working in the same area, build relationships with them, find out what they have already collected, and focus on what is missing.
- **Location:** printed p. 4 (PDF 6), introduction; printed p. 8 (PDF 10), "Coordinate".
- **Status:** NEW. The guide's "duplicat…" hits are about duplicate files and hashes. "Archive whole sources, and decide what matters later." mentions Syrian Archive but not checking what others hold.
- **Durability:** durable.
- **Where:** Sensemaking & the research process → `#### Frame the question`, next to "List what you must prove, what you hold and what is missing." New technique: **"Find out who else is documenting the same events before you start."**
- **Draft:** Before you start collecting, find out which other groups are documenting the same events. Eurojust and the ICC Prosecutor's office warn that when many groups work in the same place with different methods, the same people get questioned again and again, and the evidence suffers. Contact those groups, learn what they have already collected, and focus your work on what is missing.

**EJ-4. Get consent to hand information to investigators, explain what that means, and promise nothing.**
- **Teaching:** Consent must be informed, current, voluntary and recorded. When asking for consent, also ask separately for consent to share the information with national or international investigators. Explain that the authorities' confidentiality rules vary by country, and that the information may be disclosed to the parties in a trial, including the defence. Explain that the authorities may never contact the person, and do not promise outcomes or benefits. Consent to sharing can be withdrawn until the information is actually shared. Record any conditions the person sets. If you share with more than one jurisdiction, tell each of them.
- **Location:** printed p. 6 (PDF 8).
- **Status:** NEW for consent to hand-over. OVERLAP only in part with "Ask for consent before you republish footage of people.", which covers republishing, not passing material to investigators. "informed consent" has 0 hits in lessons.md.
- **Durability:** durable.
- **Where:** Working safely & ethically → `#### Ethics and privacy`. New technique: **"Ask for consent to share with investigators, and promise nothing."**
- **Draft:** If someone gives you information or footage that may go to investigators, ask for their consent to share it, separately from any other consent. Explain that the information may be shown to all parties in a trial, including the defence. Explain that confidentiality rules depend on which country's authorities handle it. Tell them that the authorities may never contact them, and do not promise any result or benefit. They can withdraw consent to sharing at any time until you have shared the information. Record their consent and any conditions they set. If you share with authorities in more than one country, tell each of them.

**EJ-5. Never pay for information; record any expenses you cover.**
- **Teaching:** Never pay or offer anything in exchange for information. Decide in advance when you will cover a person's costs (transport, food at meetings, security), and keep a record of every payment and its reason.
- **Location:** printed p. 7 (PDF 9); printed p. 15 (PDF 17).
- **Status:** NEW (no hits for remuneration or paying sources).
- **Durability:** durable.
- **Where:** `#### Ethics and privacy`, or `#### Asking people`. New technique: **"Never pay for information, and log any expenses you cover."**
- **Draft:** Never pay or offer anything in return for information or an account. Payment gives the other side a reason to say that a witness was bought. You may cover real costs, such as transport, food during a meeting or security measures. Decide in advance when you will cover them, and record each payment and why it was made.
  - *Note:* the sentence "Payment gives the other side a reason …" is an inference. The source says only that payment should never be offered, so cut that sentence unless a supporting source is added.

**EJ-6. Keep legal labels out of your factual questions and records.**
- **Teaching:** When gathering facts, do not apply legal assessments, for example by asking whether an attack was "indiscriminate". Consider incriminating and exculpatory information equally, keep several hypotheses open, and avoid leading questions.
- **Location:** printed p. 7 (PDF 9), "Objectivity".
- **Status:** OVERLAP. "Look for the competing explanation." already says to collect exculpatory evidence (Digital Witness). "Test footage of force against the rules that applied." says "leave legal conclusions to lawyers". "Describe people and evidence in neutral, exact words." covers neutral wording. Citation-worthy detail: the specific rule not to put legal characterisations into fact-gathering, with the "indiscriminate" example.
- **Durability:** durable.
- **Where:** extend "Describe people and evidence in neutral, exact words." (Working safely & ethically → Ethics and privacy).
- **Draft:** Keep legal judgements out of the facts you gather. For example, do not ask a witness whether an attack was "indiscriminate", and do not write that word in your notes. Record what happened, and leave the legal assessment to lawyers and courts.

**EJ-7. Expect to be called as a witness, with no immunity.**
- **Teaching:** Members of civil society groups have no immunity or privilege of the kind official mechanisms have. They do not act for those mechanisms. They may be liable under local law, and they may be called to testify about the information they collected.
- **Location:** printed p. 7 (PDF 9), "Accountability and legality".
- **Status:** OVERLAP in part with "Show your methods and authors if a report may go to court." (name one person who can answer for every stage). NEW detail: no immunity, and possible liability under local law.
- **Durability:** durable.
- **Where:** extend "Show your methods and authors if a report may go to court." (Sensemaking → Keep records and report), or "Know what your tools reveal, and use material lawfully." (Opsec).
- **Draft:** If you pass material to a court or investigator, you may be called to testify about how you collected it. Eurojust and the ICC Prosecutor's office remind civil society groups that they have none of the immunity an official investigator may have, and that they remain liable under the law of the country where they work.

**EJ-8. Add the item's history before it reached you, the source's motive and every access to the custody record.**
- **Teaching:** The custody record for each item should include what is known about who had access to it from its creation until it reached you, and why the source shared it. It should also include where the item was stored at every moment and who was responsible for it, and a log of every access: start and end time, where it was accessed, and the purpose. Ideally an item is consulted where it is stored.
- **Location:** printed p. 37 (PDF 39).
- **Status:** OVERLAP with "Keep a chain-of-custody log for every item.", which covers who, what, where found, how, hash and storage, plus a row for every later event with who, when and why. NEW and citation-worthy: (a) the history before you received the item and **the source's motivation for sharing**, and (b) **start and end times and purpose** for each access. No hits for "motivation" or "access log".
- **Durability:** durable.
- **Where:** extend "Keep a chain-of-custody log for every item." (Collecting & preserving).
- **Draft:** For material someone gives you, also record what you know of its history before it reached you: who had it, and why the source chose to share it. For every later access, record when it started and ended, where the item was opened and for what purpose.

**EJ-9. Keep the names of sources apart from the material.**
- **Teaching:** Give external sources code names, and keep the key to the codes safe and separate. Keep highly sensitive records apart from the main log, with stronger security. Share information on a need-to-know basis.
- **Location:** printed p. 10 (PDF 12), "Confidentiality"; printed pp. 37–38 (PDF 39–40).
- **Status:** NEW for the code-name practice. "need to know" has 7 hits, but they are in other contexts. "code name/pseudonym" has 0 relevant hits. OVERLAP in part with "Collect only what the question needs." (encrypted storage).
- **Durability:** durable.
- **Where:** Working safely & ethically → `#### Opsec`, or Collecting & preserving. New technique: **"Refer to sources by code, and keep the key elsewhere."**
- **Draft:** In your logs and notes, refer to people who gave you material by a code, not by name. Keep the list that links codes to names separately, with stronger protection, and let only the people who need it see it. Then a leaked log or a seized laptop does not expose your sources.
  - *Note:* the last sentence is an inference. The source gives the practice but not this reason. Keep it only if the brief allows "explanation that follows directly".

**EJ-10. Plan in advance what to do if your data is at risk, and do not destroy it unless you must.**
- **Teaching:** Prepare an emergency security plan for when information is at risk. Do not destroy information unless there is a tangible risk. Back up regularly, and check that you can actually restore from the backup.
- **Location:** printed p. 38 (PDF 40).
- **Status:** NEW (no emergency-plan or test-restore advice found; "destroy" hits are about re-encoding and explosives).
- **Durability:** durable.
- **Where:** Collecting & preserving, extending "Keep one untouched original and work only on copies.", or Opsec → "Prepare for attacks once your work is public."
- **Draft:** Back up your material regularly, and test that you can restore it from the backup. Also plan in advance what you will do if your material is put at risk, for example by a raid or a breach. Eurojust and the ICC Prosecutor's office advise against destroying information unless the risk is real.

**EJ-11. Keep your analysis separate from the factual record, and record the reasons for each judgement.**
- **Teaching:** Record analysis separately from the records of the facts you collected. Analysis must not affect the integrity or custody of the material. When you judge a source's credibility, record the facts and reasons behind the judgement, not only the conclusion. Reference the materials and method used, so that others can reconstruct your reasoning.
- **Location:** printed p. 39 (PDF 41); checklist printed p. 57 (PDF 59).
- **Status:** OVERLAP with "Show your methods and authors if a report may go to court." and "Rate the source and the information separately." NEW detail: separate records for facts and analysis, and record the reasons behind a source rating. Related: the written record of an account should contain no opinions or analysis (printed p. 49).
- **Durability:** durable.
- **Where:** extend "Rate the source and the information separately." (Verification → Trace the source), or "Keep a running research log and save finds at once." (Sensemaking → Keep records and report).
- **Draft:** Keep your analysis in a separate record from the facts you collected, so that a reader can always tell what you saw from what you concluded. When you rate a source, write down the facts and reasons behind the rating, not only the rating.

**EJ-12. Pass material to the authorities early.**
- **Teaching:** Preserve material with a view to handing it to the competent authorities, such as the ICC Prosecutor's office, at the earliest opportunity. If the risk of collecting more is too high, collect what you safely can and pass it on. The authorities will always run their own independent analysis.
- **Location:** printed p. 5 (PDF 7); printed p. 6 (PDF 8); printed p. 10 (PDF 12); printed p. 39 (PDF 41).
- **Status:** NEW. "Handing over" appears only as a chain-of-custody hand-over. The guide does not say when to pass material to investigators. "Recognise sexual violence in material; handle it lawfully." mentions sharing with prosecutors for one material type only.
- **Durability:** durable.
- **Where:** Sensemaking → `#### Keep records and report`. New technique: **"Pass material to investigators early."** Could be combined with EJ-4's point about informing each jurisdiction.
- **Draft:** If your material may serve a criminal case, plan from the start to pass it to the authorities who can use it, such as national prosecutors or the ICC Prosecutor's office, and do so as early as you can. Those authorities will analyse it again themselves. If going further would put people at too much risk, stop, and pass on what you have.

**EJ-13. Online capture minimum set: confirms the Protocol, with two additions.**
- **Teaching:** For online content that may have value as evidence, a screenshot or PDF is for working use only. Download or record the content in its native format. Capture at least the URL, the HTML source and a screenshot or video of the page showing the collector's system date and time. Also collect each embedded media file individually, the metadata, the context and the collection data: collector, IP address, **start and end time stamps**. Sync the clock to an NTP server, and consider capturing network traffic. Hash each item, and store it on new or clean media.
- **Location:** printed p. 32 (PDF 34), fn 3 (NTP); checklist printed p. 54 (PDF 56).
- **Status:** OVERLAP. "Capture everything you would need to prove what you saw." already has the full set (from Berkeley Protocol pp. 58–59), including the internet time server and native format. Additions worth one clause: record **start and end times** of the capture, and store collected items on **new or clean media**. The network-traffic capture ("TCP dump") is tool-specific and niche, so reject it for the guide. No conflict with the Protocol: this section explicitly follows it, and it treats PDF as working-only, as the guide does. Do not cite the "hashtag" wording (see header).
- **Durability:** durable (the NTP and TCP dump details are tool-level).
- **Where:** extend "Capture everything you would need to prove what you saw."
- **Draft:** Record when each capture started and when it ended. Save what you collect onto new or freshly cleaned storage.

**EJ-14. If someone hands you a device, do not explore it.**
- **Teaching:** Digital data changes easily. Devices should be handled only by forensic experts. If a device is off, do not switch it on. If it is on and you lack the password or key, photograph the screen, consider cutting it off from networks, and take it, still powered, to a forensic expert. Do not browse its contents. With the owner's documented consent, record passwords and linked cloud accounts. Photograph the device with its cables and accessories. Only as a last resort, and with a forensic expert, make a "master copy" extraction and work from a working copy.
- **Location:** printed p. 31 (PDF 33).
- **Status:** NEW. The guide covers online capture, not physical devices.
- **Durability:** durable.
- **Where:** Collecting & preserving. New technique: **"If someone gives you a phone or laptop, do not look through it."** This is lower priority because it is outside online research, but investigators are sometimes handed devices.
- **Draft:** If a source gives you a phone or laptop, do not look through it, because browsing changes the data on it. If it is off, leave it off. If it is on and locked, photograph the screen, consider disconnecting it from networks, and take it, still switched on, to a digital forensics expert. With the owner's recorded consent, write down passwords and any cloud accounts linked to the device.

**EJ-15. Other overlaps (no new detail worth citing)**
- Online security: assess risks first, avoid personal equipment, consider a virtual machine, assume you are watched and stay non-attributable (printed p. 32). Overlaps "Keep your own phone and accounts out of the research." and "Plan opsec from a threat model; keep identities apart."
- Risk assessment, and dropping an activity whose residual risk is too high (printed pp. 8–10). Overlaps "List everyone your work could put at risk."
- Vicarious trauma (printed p. 10). Overlaps "Know the warning signs of vicarious trauma, and act on them."
- Hash originals and work on copies (printed p. 27). Overlaps "Keep one untouched original and work only on copies." and "Hash each file when you collect it, and recheck it later."
- Filming guidance: wide, mid and close shots, a ruler for scale, saying the place, date and time aloud, a 360° view (printed pp. 26–27). Overlaps the WITNESS filming technique in Images & video (lessons.md line 281).
- Record your methods and procedures (printed p. 7). Overlaps "Keep a running research log and save finds at once."
- Legal risk of holding secret or personal-data documents (printed p. 30). Overlaps "Handle leaked and breached data with extra care." and "Collect only what the question needs." (GDPR).

### B. Leiden Guidelines (2022)

**LG-1. Keep the whole recording, and record who cut any clip.**
- **Teaching:** Courts prefer complete videos and audio recordings to excerpts, because the full recording gives context. If a party tenders excerpts, it should say whether the full footage was available and who extracted the segments. In Ntaganda, the ICC admitted a full broadcast rather than only the defence's excerpts. In Bemba, the ICC refused an audio monologue because it was "clearly an excerpt". An excerpt of a radio broadcast was admissible only with enough information to show that it really came from the broadcaster.
- **Location:** guideline A.1, printed pp. 10–11 (PDF 11–12); F.1, printed p. 50 (PDF 51).
- **Status:** NEW. "Archive whole sources, and decide what matters later." is about whole channels. "Download a video with the platform's metadata…" is about quality and metadata, not about clips. No hits for excerpt or entire recording in the preservation chapter.
- **Durability:** durable.
- **Where:** Collecting & preserving. New technique: **"Keep the whole recording, not just the clip that matters."**
- **Draft:** Save the full video or audio recording, not only the part that matters to you. Judges want the full recording for context. At the ICC, judges in the Ntaganda case admitted a whole broadcast, not just the excerpts the defence had chosen. In the Bemba case, judges refused an audio recording because it was clearly only part of an interview. If you must work with a clip, record whether the full recording exists, where it is, and who cut the clip.

**LG-2. Claim only what the footage clearly shows.**
- **Teaching:** Judges rely on a video or photo only as far as it lets them reach a definite finding. A subject seen too briefly may support no finding. In Lubanga, children who might have been under 15 appeared for about two seconds, too briefly for a finding. The Trial Chamber relied on the video only where children were clearly under 15. A video does not legally need corroboration to be relied on, as the Lubanga appeal shows.
- **Location:** A.5, printed pp. 14–15 (PDF 15–16); B.1, printed p. 20 (PDF 21).
- **Status:** NEW. "Don't let a map or chart claim more than your data." is the nearest technique, but it is about data visualisation. Nothing on brief appearances in footage.
- **Durability:** durable.
- **Where:** Sensemaking → `#### Weigh the evidence`, or Images & video → `#### Read what is in the frame`. New technique: **"Claim only what the footage clearly shows."**
- **Draft:** State only what a video or photo shows clearly enough that others would agree. In the Lubanga case at the ICC, judges had to decide whether videos showed child soldiers under the age of 15. Some children appeared for about two seconds, too briefly for the judges to decide their age. The judges relied on the videos only where the children were clearly under 15. Where a frame is unclear or brief, say so, and look for other evidence.

**LG-3. Establish when footage was filmed, not only when it was broadcast or posted.**
- **Teaching:** A video's relevance depends on when and where it was recorded, which should be stated as precisely as possible. In Ntaganda, the ICC declined to admit a video because the Prosecution could give only the date it was broadcast, not the date it was filmed.
- **Location:** A.6, printed pp. 16–17 (PDF 17–18).
- **Status:** OVERLAP with "A correct location does not prove the event." ("Date the footage as well") and "Convert upload times to the time where the event happened." Citation-worthy: a court refused footage on exactly this point.
- **Durability:** durable.
- **Where:** extend "A correct location does not prove the event." (Verification → Check images, video and files).
- **Draft:** A broadcast or upload date is not the date of filming. At the ICC, judges in the Ntaganda case refused to admit a video because the prosecution could show only when it was broadcast, not when it was shot.

**LG-4. Courts have accepted dating a video from the sun, shadows and posting time.**
- **Teaching:** In the Sakhanh case, the Stockholm District Court and the Svea Court of Appeal in Sweden worked out when a video was filmed from that day's sunrise and sunset times, the length of visible shadows, and when the video was published online. The Leiden authors point practitioners to the Berkeley Protocol and Bellingcat guides for these methods.
- **Location:** A.6, printed p. 16 (PDF 17), fn 72.
- **Status:** NEW as a court example. The Sun and shadow techniques ("Work out date and time from shadows; expect two answers.", "Get the time from shadow length divided by object height.") cite only SearchReSearch. "Sakhanh" has 0 hits.
- **Durability:** durable.
- **Where:** extend "Work out date and time from shadows; expect two answers." (Geolocation & maps → Sun and shadow).
- **Draft:** Courts have accepted this method. In a Swedish war-crimes case against Haisam Omar Sakhanh, the Stockholm District Court and the Svea Court of Appeal worked out when a video was filmed. They used the times of sunrise and sunset on that day, the length of the shadows in the video, and the time it was published online.
  - *Note:* the footnote is brief. If this is used, consider also citing the judgment (Svea Court of Appeal B 2259-17, 31 May 2017), which would need the user's approval as a source.

**LG-5. For broadcast clips, look for the outlet's markers and the outlet's own copy.**
- **Teaching:** For open-source videos of media broadcasts, ICC judges treated the broadcast date, the programme's logo and the images or voices of interviewees as signs of reliability. These signs carry more weight when they are visible throughout the video without a break. If the video comes from a well-known international news outlet, its presence on the outlet's official website indicates reliability. Also record where the video can be found or, if it is gone, when and where you got it. For audio of an undated interview with no questions, the party must identify the voice and confirm the date, circumstances and context (Bemba).
- **Location:** A.6, printed p. 17 (PDF 18); F.4, printed pp. 52–53 (PDF 53–54).
- **Status:** NEW. "Find the first uploader, not the aggregator." and "Trace a reused image, map or film to its original version." are about origin in general, not broadcast markers.
- **Durability:** durable.
- **Where:** Verification & provenance → `#### Trace the source`. New technique: **"Check a broadcast clip against the broadcaster's own copy."**
- **Draft:** When a clip comes from a TV or radio broadcast, find the broadcaster's own copy, for example on the outlet's official website. ICC judges have treated a copy on a well-known outlet's own site as a sign of reliability. They also gave more weight to clips that showed the broadcast date, the programme logo, and the faces or voices of the people interviewed, without a break. If the clip no longer exists online, record when and where you obtained it. For an undated audio clip, find out whose voice it is and when, where and why it was recorded. Without that information, ICC judges in the Bemba case gave an audio recording no weight.

**LG-6. Treat interviews recorded by one side in a conflict with caution.**
- **Teaching:** Interviews filmed during an armed conflict *by* a party to the conflict may not be objective or reliable, because interviewees may speak out of fear even without visible coercion. In Bemba, the ICC Pre-Trial Chamber gave low weight to an interview produced by the MLC while the Central African Republic was still under attack. The same caution applies to such interviews whoever tenders them.
- **Location:** A.7, printed p. 18 (PDF 19).
- **Status:** NEW. "Rate the source and the information separately." covers first-hand vs second-hand, not interviews recorded under one side's control.
- **Durability:** durable.
- **Where:** Verification & provenance → `#### Check the claim`, or extend "Rate the source and the information separately."
- **Draft:** Be cautious with an interview filmed by one side in a conflict, such as a captive or a resident questioned by an armed group. People may say what that side wants because they are afraid, even when nothing in the video shows pressure. At the ICC, judges in the Bemba case gave little weight to an interview produced by the armed group MLC while the Central African Republic was still under attack.

**LG-7. Pin down ambiguous dates.**
- **Teaching:** Undated photos cannot be shown to be relevant. Dated photos need evidence that the date is right and falls in the period at issue. In Ntaganda, photos dated ambiguously ("08/07 2003" could be 8 July or 7 August) or by a range ("January–February 2003") could not be admitted without further reliable information on date, place and events. In Karemera, the ICTR found a photo's origin doubtful because it had no stamp, signature, seal or date, no corroboration, no custody record and no author information.
- **Location:** B.2, printed pp. 21–22 (PDF 22–23).
- **Status:** NEW (no hits for date-format ambiguity).
- **Durability:** durable.
- **Where:** Verification & provenance → `#### Check images, video and files`, or extend "Look for evidence from the time, and say if there is none." New technique: **"Resolve ambiguous dates before you rely on them."**
- **Draft:** A written date can be read in more than one way. "08/07 2003" can mean 8 July or 7 August, depending on the country's date format. At the ICC, judges in the Ntaganda case could not admit photos dated like this, or dated only "January–February 2003", because nothing else fixed when, where and what they showed. Undated photos could not be linked to the case at all. Find independent evidence of the date, and record which date format the source used.

**LG-8. An image corrected with editing software lost its value.**
- **Teaching:** In Mladić, the ICTY rejected a defence expert's conclusions drawn from photos of a shell crater. The later photos did not show the same crater or floor tiles as the original. The expert had also used editing software to straighten the photos and remove perspective distortion, so they were no longer in their original form, which undermined their reliability. Separately, poor photos can be supported by consistent testimony from credible witnesses who were present (Ntaganda, seven witnesses, aftermath of a massacre).
- **Location:** B.3, printed pp. 22–23 (PDF 23–24).
- **Status:** OVERLAP with "Keep one untouched original and work only on copies." Citation-worthy court example. The witness-corroboration point overlaps "Confirm a fact through independent routes." (not needed).
- **Durability:** durable.
- **Where:** extend "Keep one untouched original and work only on copies."
- **Draft:** Courts notice edits. At the ICTY in the Mladić case, a defence expert drew conclusions from photos of a shell crater that had been straightened with editing software to remove the distortion caused by the camera angle. The judges found the conclusions unreliable, partly because the photos were no longer in their original form. The photos also turned out not to show the same crater.

**LG-9. Use satellite images taken as close to the event as possible.**
- **Teaching:** Satellite and aerial images should be close in time to the events they are meant to show. In Ntaganda, the ICC found images taken more than a month after an attack of limited use for showing whether, and how, destruction happened during the events charged, especially when a witness accepted that things could have changed in between.
- **Location:** C.3, printed p. 26 (PDF 27).
- **Status:** NEW. "Use dated imagery to find when something changed." has the opposite example (an image taken hours after the Benghazi executions) but no warning about the time gap.
- **Durability:** durable.
- **Where:** extend "Use dated imagery to find when something changed." (Geolocation & maps → Satellite and historical imagery), or "Choose satellite imagery for what you need to see and when."
- **Draft:** The longer the gap between an event and a satellite image, the less the image proves about that event, because other things may have happened in between. At the ICC, judges in the Ntaganda case found images taken more than a month after an attack of limited use for showing whether, and how, buildings were destroyed in that attack. Look for the image taken closest after the event, and one shortly before it.
  - *Note:* the last sentence ("and one shortly before it") goes beyond C.3. Drop it, or support it from the guide's existing sources.

**LG-10. Missing dates on satellite images lower their weight; experts and witnesses can restore it.**
- **Teaching:** At the ICTY (Popović), aerial images whose dates had been removed or overwritten were still admitted. Such defects went to weight, not admissibility. Expert reports that locate the places shown, and witness or expert testimony explaining why dates were added or removed, supported their reliability. For example, expert identification and forensic analysis of aerial images of graves after Srebrenica supported a finding that bodies had been moved to secondary sites (Blagojević and Jokić, Krstić).
- **Location:** C.4–C.6, printed pp. 27–28 (PDF 28–29).
- **Status:** OVERLAP in part with "Check a satellite image's date against dated imagery." (ask a remote-sensing expert) and "Treat online material as one piece of the puzzle." NEW detail: when an image's provenance is incomplete, document why, and pair it with expert or witness corroboration. **Caution:** "goes to weight, not admissibility" must not be read as permission to skip authentication. The Berkeley Protocol requires verification. No conflict, but the draft should not suggest unauthenticated images are fine.
- **Durability:** durable.
- **Where:** extend "Check a satellite image's date against dated imagery."
- **Draft:** If an image's date or markings are missing or have been changed, record what is missing and find someone who can explain it. At the ICTY, judges in the Popović case still gave weight to aerial images whose dates had been removed, because experts identified the places shown and explained the images.

**LG-11. Separate what a recording shows from what the narrator says.**
- **Teaching:** In Karemera, the ICTR admitted videos of violence in Rwanda but disregarded journalists' comments in them. In Taylor, the SCSL admitted a BBC audio report on about 3,000 refugees but excluded the parts that were the reporter's own opinion. Accounts of people interviewed in broadcasts may be used for limited purposes, such as corroboration (Bemba).
- **Location:** A.5, printed pp. 14–15 (PDF 15–16); F.3, printed pp. 51–52 (PDF 52–53).
- **Status:** NEW. "Separate a borrowed image from the claim it illustrates." is about misattributed images, not narration. "Strip a statement down to its core claim." is related but not about recordings.
- **Durability:** durable.
- **Where:** Verification & provenance → `#### Check the claim`, or Images & video → `#### Video and audio`. New technique: **"Separate what a recording shows from what its narrator says."**
- **Draft:** Treat the commentary in a video or broadcast as a separate claim from the pictures or sounds it accompanies. Courts make this split. The tribunal for Rwanda admitted videos of killings but set aside the journalists' comments in them. The Special Court for Sierra Leone admitted a BBC radio report about refugees but left out the parts that were the reporter's own opinion. Verify what the recording shows, and check the narrator's claims on their own.

**LG-12. Have a working translation checked by an independent translator.**
- **Teaching:** Counsel may first translate and transcribe a video themselves, if accurately, but it should later be translated by a third party, such as an impartial translator. In Mladić, the ICTY found that a video whose original sound was too poor for reliable translation lacked sufficient probative value. A video and its transcripts and translations are treated as parts of the same evidence.
- **Location:** A.2–A.3, printed pp. 11–13 (PDF 12–14).
- **Status:** OVERLAP in part with "Show your methods and authors if a report may go to court." ("was the translation checked?") and "Read unfamiliar scripts and symbols with recognition tools." NEW detail: your own translation is a working translation, and poor audio can sink a clip.
- **Durability:** durable.
- **Where:** extend "Show your methods and authors if a report may go to court.", or `#### Video and audio`.
- **Draft:** Treat your own translation of a recording as a working draft. Before it goes into a report or to a court, have it checked by an impartial translator, and keep the transcript and translation with the original file. At the ICTY in the Mladić case, the judges found that a video whose sound was too poor to translate reliably did not have enough value as evidence to be admitted.

**LG-13. Background: how courts weigh digital evidence, and what was still open in 2022.**
- **Teaching:** The ICC admits an item if it is relevant, has probative value, and its value outweighs any prejudice to a fair trial. Admission says nothing about the item's final weight, which is decided at the end of the case. Authentication is part of reliability. Evidence obtained in breach of the Rome Statute or of human rights may be excluded. As of 2022, international courts had set out no specific admissibility rules for social media posts or emails, although they had admitted social media screenshots (Bemba et al.) and relied on posts (the Al-Werfalli arrest warrant).
- **Location:** Introduction, printed pp. 6–9 (PDF 7–10).
- **Status:** NEW as an explanation. Al-Werfalli and the Bemba et al. screenshots already appear in the guide (8 hits for Werfalli; "Capture everything…").
- **Durability:** durable framework. The "no rules yet for social media" point is time-bound (2022).
- **Where:** optional one-paragraph explainer in Collecting & preserving (chapter intro), or a dated note. Low priority.
- **Draft:** At the ICC, judges first decide whether an item can be admitted: it must be relevant, it must have some value as proof, and that value must outweigh any unfairness to the accused. How much weight the item carries is decided only at the end of the trial. A 2022 review of the case law found that the international courts had not yet set specific rules for social media posts or emails, although they had admitted screenshots of social media profiles.

**LG-14. Consent for identifiable people in images: overlap.**
- A.8 and B.4 (printed pp. 18–19, 23): images of witnesses and others should be circulated only with their consent. Consult them before disclosure about risks. Use images that identify people only when no other investigative approach will do. OVERLAP with "Ask for consent before you republish footage of people." and "Cover a face completely, and hide every other route to the person." The source adds nothing worth citing beyond the court's endorsement.

---

## Possible worked cases

None in the five-field format. Neither document walks through an investigation step by step. Leiden gives one-sentence case outcomes (Ntaganda, Lubanga, Bemba, Mladić, Popović, Sakhanh), and Eurojust has no cases. The Sakhanh dating (LG-4) could become a case only from the Swedish judgments themselves, which are not an approved source.

---

## Best candidates (NEW, ranked)

1. **EJ-1 + EJ-2:** note what a witness could speak about instead of taking their account, and never re-question someone already questioned (Asking people). This is the clearest gap in the guide, and the Protocol does not cover it.
2. **LG-9:** satellite images taken more than a month after an attack were of limited use (Ntaganda). A short, concrete court rule for the imagery group.
3. **LG-3 + LG-4:** a court refused footage that had only a broadcast date, and Swedish courts accepted dating by sun, shadows and posting time. Both are court examples for existing techniques.
4. **LG-1:** keep the whole recording, and record who cut any clip.
5. **LG-2:** claim only what the footage clearly shows (Lubanga, two seconds).
6. **EJ-4:** consent to hand material to investigators: the defence may see it, promise nothing, and consent can be withdrawn until shared.
7. **LG-11:** separate what a recording shows from what its narrator says.
8. **EJ-8:** in the custody log, record the history before the item reached you, the source's motive, and every access with start and end times and purpose.
9. **LG-7:** resolve ambiguous dates ("08/07 2003").
10. **EJ-3 + EJ-12:** find out who else is documenting, and pass material to investigators early.
11. **LG-5 + LG-6:** check broadcast clips against the outlet's own copy, and be wary of interviews filmed by a party to the conflict.
12. **EJ-5:** never pay for information.

Lower priority: EJ-6, EJ-7, EJ-9, EJ-10, EJ-11, EJ-14, LG-8, LG-10, LG-12, LG-13.

## Conflicts with the Berkeley Protocol or the guide

- **None of substance.** Eurojust's online section is built on the Protocol (it cites the 2020 "Advanced version"; the guide cites the 2022 edition). It keeps screenshots and PDFs for working use only, as the guide does. Where page wording differs, cite the Protocol for the capture set and Eurojust only for its additions (EJ-13).
- **Eurojust error:** "assignment of a hashtag" and "hashtag the information" (printed p. 32 and fn 2) should say hash. The checklist (p. 54) has it right. Do not quote these lines.
- **Leiden "goes to weight, not admissibility" (C.5, F.5):** this is not a conflict, but it is easy to misread as "authentication is optional". The Protocol's verification requirements govern. Present it only as "missing information lowers weight; explain or corroborate it".
- **Scope caution:** Eurojust is addressed to civil society groups supporting *criminal* accountability. Its "do not take detailed accounts" rule is framed for that purpose (its fn 2 on p. 14 notes that legal representatives may need detailed accounts). Draft text should keep that condition ("if your work may support a criminal case").

## Rejected

- **Eurojust sections 4–5 on interviewing technique in detail** (free narrative, question types, demeanour, interpreters, SGBC victims, children; printed pp. 11–25, checklist pp. 46–53): field interviewing, not search or OSINT. Only the do-not-re-question and do-not-take-detailed-accounts principles are kept.
- **Eurojust sections 7, 10 and 11** (physical items, physical injuries, crime scenes, burial sites; packaging, sealing and labelling of physical items, pp. 28–29, 33–36, 37–38): physical evidence handling, out of scope.
- **Eurojust Annexes 1–3** (consent template, chain-of-custody template, checklist): all rights reserved templates. The checklist repeats the main text.
- **Eurojust digital storage tips** (AxCrypt, BitLocker, GnuPG, VPN, antivirus; p. 38): generic security advice without dates. The guide's Opsec chapter covers this.
- **Eurojust "capture network traffic (e.g. TCP dump)"** (p. 32): niche and tool-level, with no guidance on how.
- **Leiden D (intercepts) and E (call data records)** (pp. 28–49): state-collected material, not open source, and largely about privacy law and disclosure obligations.
- **Leiden procedural guidelines** (A.3 time limits, A.4 tendering through witnesses, C.1–C.2 expert reports and former testimony, F.2 relevance window, F.5 SCSL Rule 92 bis): courtroom procedure for lawyers, with no effect on collection practice.
- **Leiden background research PDFs** (case summaries, national courts, fact-finding missions, DDE in ICL): not read in full. They are outside this task and would need their own inventory.
