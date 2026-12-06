# Inventory: Tactical Tech, *Exposing the Invisible: The Kit* (key `eti`)

Reviewed 2026-12-06. All 37 English chapter pages and the About and Credits pages were downloaded with `curl` to `distilled/newsources/raw/eti/` (HTML plus a text conversion). Nothing was refused. The printable booklet PDF linked from the home page (`cdn.ttc.io/.../The-Kit-booklet-web.pdf`) was not used.

## Source header (applies to every chapter)

- **Title:** Exposing the Invisible: The Kit ("The Kit 1.0 documentation" in page titles).
- **Publisher:** Tactical Tech (Berlin), a project of its Exposing the Invisible (ETI) programme.
- **Home / canonical base:** https://kit.exposingtheinvisible.org/en/ . Each chapter is one HTML page. The home page's table of contents links chapters as `/en/<page>.html`; the pages' own cross-links also use `/en/how/<page>.html` and `/en/what/<page>.html`, and both forms returned 200 on 2026-12-06. Use the `/en/<page>.html` form (listed in the allowlist).
- **Licence as printed** (Credits and Licensing page, https://kit.exposingtheinvisible.org/en/credits.html): "CC BY-SA 4.0 — The Kit is licensed under a Creative Commons Attribution-ShareAlike 4.0 International license". Chapter pages do not repeat it. Some embedded photos carry their own, different licences (e.g. CC BY-NC-ND), so never reuse images. CC BY-SA would allow quoting with attribution, but ShareAlike applies to adaptations; keep to the guide's rule (paraphrase methods in our own words and link).
- **Format:** HTML, one page per chapter, with stable section anchors (e.g. `companies.html#where-to-check-for-beneficial-owners`). No page numbers. **Citable unit:** chapter URL (optionally with a section anchor).
- **Size:** 37 chapters, about 279,000 words in total (largest: Interviews ~17,200; Maps ~17,000; Companies ~10,800).
- **Dates:** each chapter prints its own "Published …" line at the end; two chapters print none (noted below). Authors are printed under each title, except Safety First! and What Makes an Investigation.

### Chapters used (one line each)

| Chapter (page) | Author(s) as printed | Date as printed |
|---|---|---|
| What's in a Company? (`companies.html`) | Brad Murray, Laura Ranca, Jose Felix Farachala Valle | Published April 2020 / Last updated June 2021 |
| Supply Chain and Product Investigations (`supply-chain.html`) | Mario Rautner | Published April 2019 |
| How to See What's Behind a Website (`web.html`) | Brad Murray, Wael Eskandar | Published April 2019 / Updated March 2023 |
| Safety First! (`safety.html`) | not printed | Published August 2020 / Updated in November 2021 |
| Retrieving and Archiving Information from Websites (`web-archive.html`) | Wael Eskandar, Brad Murray | Published April 2019 |
| Using Maps to See Beyond the Obvious (`maps.html`) | Alison Killing | Published April 2019 / Last updated March 2023 |
| Evaluating Evidence and Information Sources (`evaluate-evidence.html`) | Mario Rautner | Published December 2020 |
| Interviews: the Human Element of Your Investigation (`interviews.html`) | Nuria Tesón, Ankita Anand, Jess Lempit, Megha Rajagopalan | Published October 2019 / updated November 2021 |
| OSINT – Diving into an 'Ocean' of Information (`osint-ocean.html`) | "By OSINT researcher" (no name) | Published March 2021 |
| Geolocation Methods: A step by step guide (`geolocation.html`) | "originally authored in Arabic by @M_osint" | not printed (page cites a Wayback capture of 31 May 2023, so 2023 or later) |
| How to Track Online Disinformation Networks (`disinformation.html`) | Nicola Bruno | Published in February 2024 |
| Crowdsourcing Evidence for Investigations (`crowdsourcing.html`) | Tetyana Bohdanova | Published in May 2024 |
| Search Smarter by Dorking (`google-dorking.html`) | Gabi Sobliye | Published April 2019 / Last updated March 2023 |
| Exploring Connections Between Political Parties and Personal Data Brokers in the UK (`elections.html`) | Amber Macintyre | Published April 2019 |
| Away From Your Screen, Out in the Field (`field-research.html`) | Mario Rautner | Published October 2019 (conflict note only) |
| How to Manage Your Sources (`manage-sources.html`) | Nuria Tesón, Ankita Anand, Jess Lempit, Megha Rajagopalan | Published October 2019 / updated November 2021 |
| Signs, Symbols and Other Visual Clues (`signs-symbols.html`) | Marek Tuszynski | Published March 2020 |

Skimmed and rejected (headings plus spot reads): You Are Already an Investigator (Apr 2019), What Makes an Investigation (undated), Data Acquisition for Beginners (Mar 2021), Venmo / Public by Default (Apr 2019), ad.watch (Apr 2020), Investigation is Collaboration (Jun 2021), Get Your Facts Straight (Jun 2021), Navigating Libraries and Archives (Nov 2021), Gathering Visual Evidence (Aug 2020/Nov 2021), Navigating Sensitive Stories (Jun 2025), Thinking Critically About Maps (Oct 2021), Ocean Datasets (Jun 2025), Investigating Climate Change Adaptation (Jun 2023), Bio-investigations (Dec 2020), Anti-biometric campaign (Nov 2022), All the World's a Story (Nov 2022), Eight Breakable Rules of Investigative Writing (Nov 2022). See "Rejected".

---

## Candidate teachings

### A. Companies, property and money (People, organizations & specialized collections → `#### Companies, property and money`)

**A1. Search the registered address, and treat a mass-registration address as a signal, not a finding.**
- **Teaching:** Company filings can list several addresses (registered agent, principal place of business, mailing). Search each one. An address may not be where the firm operates, or may not exist. One two-storey office building in Wilmington, Delaware is on the incorporation papers of more than 300,000 companies, because a formation service works from it. When an address hosts hundreds or thousands of firms, search it in Aleph and OpenCorporates to see whether it has already been linked to other cases.
- **Location:** https://kit.exposingtheinvisible.org/en/companies.html#finding-companies-connected-to-a-person
- **Status:** NEW (no "registered agent", "Delaware", "Wilmington" in lessons.md; nearest is **Read company filings, not just the summary.**, which does not cover addresses).
- **Durability:** durable (Aleph/OpenCorporates are tool-specific, 2020/2021).
- **Where:** new technique **Search every address and phone number in the filings.** (could merge A1 + A4).
- **Draft:** Company filings can list several addresses: the registered agent's, the main place of business and a mailing address. Search each one on the web and in company databases. A listed address may not be where the company works, and it may not exist at all. The Kit notes that one two-storey office building in Wilmington, Delaware, appears on the incorporation papers of more than 300,000 companies, because a company-formation service is based there. So an address shared by many firms tells you who formed the company, not who runs it. Search such an address in OCCRP's Aleph and in OpenCorporates to see whether other investigations have already linked it to a case.

**A2. Reverse-search the registry by officer and address, then repeat across registries.**
- **Teaching:** Registries are filed by company name; search them by officer name and by address instead (a "reverse" search). Start in OpenCorporates; note every other officer and address on the companies you find; then search those names in each national registry that allows officer search, because aggregators lag behind the official registry. Official gazettes can show director changes not yet filed with the registrar. In OpenCorporates (2020), address search needed a free login and was hidden under officer search → advanced options.
- **Location:** https://kit.exposingtheinvisible.org/en/companies.html#finding-companies-connected-to-a-person
- **Status:** OVERLAP with **Read company filings, not just the summary.** (already says "search a director's name to find other companies"). Citation-worthy additions: aggregator data lags the official registry; gazettes; widen to co-officers and addresses but stay on the question.
- **Durability:** durable method; OpenCorporates UI detail tool-specific (2020).
- **Where:** extend **Read company filings, not just the summary.**
- **Draft (addition):** Aggregators such as OpenCorporates collect registry data at intervals, so they can lag behind the official registry. After you find a person's companies in an aggregator, note every other officer and address on them. Then search those names in each official registry that lets you search by officer. Official gazettes can record changes, such as a new director, before they reach the registry. Widen the search only to people and addresses that serve your question.

**A3. Look for the owner in records that a person had to sign.**
- **Teaching:** When the owner hides behind a company, look at other records that need a real person's signature: property deeds and tax bills (note the signatory and the address the tax bill goes to), building permits, licences, tax and regulatory filings. Example: a former Aramark CEO bought a $20.8 million Manhattan condo through an LLC and had a lawyer sign, but the renovation permit named his wife as the unit's owner.
- **Location:** https://kit.exposingtheinvisible.org/en/companies.html#where-to-check-for-beneficial-owners
- **Status:** NEW (no "beneficial", "building permit", "signatory" in lessons.md). Related: **Trace property through the assessor, then the owner's owner.**
- **Durability:** durable.
- **Where:** new technique **Find the hidden owner in papers a person had to sign.** (Companies, property and money).
- **Draft:** The beneficial owner is the person who profits from a company, whoever is named as its legal owner. When an owner hides behind a company, look at records that needed a real person's signature. Examples are property deeds, the address where a property's tax bills are sent, building permits, licences and regulatory filings. The signer may be a lawyer or agent, but their name can lead you closer to the owner. Sometimes the signer is the owner. The Kit gives an example from New York: a former chief executive of the catering firm Aramark bought a $20.8 million condominium through a limited liability company and had a lawyer sign the purchase. A later building permit to renovate the flat named his wife as its owner.

**A4. Search phone, fax numbers and relatives.**
- **Teaching:** Search the phone and fax numbers listed for a company to find other firms that use them. Check companies registered to the subject's spouse, children and close relatives.
- **Location:** https://kit.exposingtheinvisible.org/en/companies.html#what-if-i-run-into-a-post-office-box-address (Tips and Tricks list)
- **Status:** NEW ("spouse", "fax" absent).
- **Durability:** durable.
- **Where:** fold into A1's new technique.
- **Draft:** Search the phone and fax numbers given for the company, to find other companies that use them. Also check companies registered to the person's spouse, children and other close relatives. An official's interests may sit in a relative's name.

**A5. Read politicians' asset and interest declarations.**
- **Teaching:** In many places elected officials, ministers, appointees and candidates must file financial disclosure statements (wealth declarations, "statements of economic interest") listing shares and company interests of the filer and spouse. Check whether your subject, or their spouse, held such a post where declarations were required.
- **Location:** https://kit.exposingtheinvisible.org/en/companies.html#finding-companies-connected-to-a-person (Tip)
- **Status:** NEW (no "wealth declaration", "financial disclosure").
- **Durability:** durable.
- **Where:** new technique **Read officials' declarations of assets and interests.**
- **Draft:** In many countries, elected officials, senior ministers, political appointees and candidates must file statements of their finances. These are called wealth declarations, financial disclosures or statements of economic interest. They list assets, including shares in companies, income and debts, for the filer and their spouse. If your subject holds or held such a post, or is married to someone who did, find out whether declarations were required there and read them.

**A6. Ask the post office who rents a company's PO box (US).**
- **Teaching:** In the United States the post office will disclose the subscriber of a PO box registered to a company; call the local post office and ask for the "box agent", or send an FOI request to the Postmaster. Works less well for private mailbox firms.
- **Location:** https://kit.exposingtheinvisible.org/en/companies.html#what-if-i-run-into-a-post-office-box-address
- **Status:** NEW. **Durability:** jurisdiction-specific, as of 2020/2021; unverified now.
- **Where:** Companies, property and money; or a Tool note (dated 2021) rather than a technique.
- **Draft:** A post office box hides where a company is. In the United States, the Kit says (2020, updated 2021), the post office will tell you the name of a box's subscriber if the box is registered to a company. Call the post office where the box is and ask for the box agent. If that fails, a freedom-of-information request to the Postmaster may work. This works less well for boxes rented from private mailbox companies.

**A7. Check industries and leaks that force ownership disclosure.**
- **Teaching:** Some regulated activities force disclosure of true owners: in the US, liquor licensing and casino regulators often require it; EITI members committed to disclose beneficial owners of oil, gas and mining licence-holders. UK "people with significant control" register at Companies House is free. Check offshore leaks for companies in secrecy jurisdictions.
- **Location:** https://kit.exposingtheinvisible.org/en/companies.html#where-to-check-for-beneficial-owners
- **Status:** NEW detail (no "EITI", "significant control"). OVERLAP with **Read company filings…** for Offshore Leaks.
- **Durability:** durable principle; specific regimes date-bound (2020/2021).
- **Where:** extend **Read company filings, not just the summary.** or the new A3 technique.
- **Draft:** Some industries must disclose who really owns a company. In the United States, liquor licensing authorities and casino regulators often require it. Countries in the Extractive Industries Transparency Initiative (EITI) committed to identify the beneficial owners of companies holding oil, gas or mining licences. In the UK, companies must register their "people with significant control" with Companies House, which is free to search. So ask which regulator your company has to answer to, and what it had to tell that regulator.

**A8. Read the lawsuit for the owner's name.**
- **Teaching:** Former employees, creditors and competitors may name a company's true owner in court. Case: Decagon Holdings LLC (Puerto Rico debt) — Delaware company, no web presence; a Boston address in a bankruptcy filing was a law firm whose partner had worked with the hedge fund Baupost; a phone call to Baupost confirmed Decagon was its subsidiary. US federal filings: PACER (fees; under $15 a quarter waived), free copies of many via RECAP/CourtListener (2021).
- **Location:** https://kit.exposingtheinvisible.org/en/companies.html#where-to-check-for-beneficial-owners
- **Status:** OVERLAP with **Look for the lawsuit.** Citation-worthy addition: the Decagon chain (filing address → law firm → client → confirmation call).
- **Durability:** durable; PACER fee detail tool-specific (2021).
- **Where:** extend **Look for the lawsuit.**
- **Draft (addition):** A former employee, creditor or competitor may name a company's real owner in court papers. Journalists and activists looking into Decagon Holdings, a Delaware company that bought Puerto Rican debt, found a Boston address in a bankruptcy court filing. The address belonged to a law firm. A partner there had worked with a hedge fund, Baupost Group. A phone call to Baupost confirmed that Decagon was its subsidiary.

**A9. A shell or shelf company is a lead, not proof of wrongdoing.**
- **Teaching:** Shelf companies are pre-registered, dormant firms sold ready-made; shell companies hold assets with no real activity; nominee directors stand in for real owners. None is illegal in itself; offshore companies are often legitimate. Follow the suspicion and verify.
- **Location:** https://kit.exposingtheinvisible.org/en/companies.html#from-the-shelf-or-in-the-shell
- **Status:** NEW ("shell compan", "nominee" absent). Fits the guide's caution style (**Describe people and evidence in neutral, exact words.**).
- **Durability:** durable.
- **Where:** new short technique **Treat a shell company as a question, not an answer.**
- **Draft:** Several kinds of company hide who is behind them. A shelf company is registered and then kept unused until someone buys it ready-made. A shell company has no real business, staff or office and exists to hold assets such as money or property. A nominee director is a stand-in who is named as manager on behalf of the real owner. None of these is illegal in itself, and many offshore companies have no hidden purpose. So when you find one, keep investigating, and do not claim wrongdoing on that basis alone.

**A10. Read investor disclosures, analyst reports and staff talk to learn what a firm does.**
- **Teaching:** Understanding the business matters more than linking a name to a company. Sources: the company site (biased but shows self-image); regulatory filings that state risks; analyst reports (for listed firms); employee forums and review sites; archived job postings (projects, places, plans); photos in annual and sustainability reports can show customers. For projects, follow the investors: listed companies must tell investors about projects; PODER found Almaden Minerals had omitted material information about a Mexican mine in annual reports and contacted investors.
- **Location:** https://kit.exposingtheinvisible.org/en/companies.html#collecting-background-information-about-a-company ; https://kit.exposingtheinvisible.org/en/companies.html#formal-and-informal-connections ; https://kit.exposingtheinvisible.org/en/supply-chain.html#the-producer-mining-company
- **Status:** NEW ("annual report", "analyst report", "job post", "investor" absent).
- **Durability:** durable (named sites tool-specific).
- **Where:** new technique **Learn what the company does from what it tells investors and staff.**
- **Draft:** A link between a person and a company is rarely the finding. What the company does is. To learn that, read what it tells investors. Listed companies' filings and annual reports describe their plans and the risks they face. Analyst reports, written for investors, assess larger companies' strengths and weaknesses. Photos in annual and sustainability reports can show customers. Archived job advertisements can show projects, locations and plans. Employees, unions and former staff, including on employee forums and review sites, give biased but useful views. The Mexican research group PODER compared one mining company's annual reports with the facts of its project in Puebla, and reported in 2018 that the company had left material information out.

**A11. NYC deed → signatory → employer (possible worked case; see below).** Covered under Possible worked cases.

### B. Supply chains (new sub-topic; propose `#### Supply chains and trade` inside People, organizations & specialized collections, or within Companies, property and money)

**B1. Pick one link and one entry point; usually follow downstream.**
- **Teaching:** Supply chains are webs; investigations succeed by focusing on one component or one site. Choose an entry point where wrongdoing is suspected and usually follow the product downstream towards the brand; sometimes upstream (a community asking where a plant's inputs come from). Map actor types: producer, initial processor, further processors, importers/exporters/distributors, manufacturer, retailer.
- **Location:** https://kit.exposingtheinvisible.org/en/supply-chain.html#what-makes-a-supply-chain-investigation ; #how-and-where-do-i-start ; #mapping-and-profiling-actors
- **Status:** NEW ("supply chain" absent). Related: **Trace a component down to the firm that made it.** (engineering parts, not commodities).
- **Durability:** durable.
- **Where:** new technique **Pick one link in the supply chain and follow the product from there.**
- **Draft:** A supply chain is the series of companies a product passes through, from raw material to shop. It can involve thousands of links, so focus on one: a single ingredient, or a single factory. Start where you suspect the abuse, and call that your entry point. Usually you then follow the product downstream, towards the brand that sells it. Sometimes you go upstream instead, for example when residents want to know where a new plant's raw materials come from. List the kinds of company you expect along the way: the producer, the first processor, any further processors, the traders and shippers, the manufacturer and the retailer.

**B2. Narrow the candidates by elimination using industry structure and trade statistics.**
- **Teaching:** In the Kit's illustrative (fictional) bauxite case: learn the industry first (aluminium smelters are huge investments, fewer than 150 worldwide); rule out routes (no smelter in the mine's country); use UN Comtrade to see which countries imported the commodity; check transport (rail lines vs deep-water ports) on maps; locate the subsidiary's warehouse at a port linked by rail.
- **Location:** https://kit.exposingtheinvisible.org/en/supply-chain.html#the-initial-processor-aluminium-smelter
- **Status:** NEW (no "Comtrade", "trade data"). Related habit: narrowing by reasoning in geolocation.
- **Durability:** durable method; Comtrade URL has moved (comtrade.un.org returned a site 403 on 2026-12-06; UN now serves "Comtrade Plus" — verify before citing as current).
- **Where:** new technique **Use the industry's bottlenecks to narrow who could be the buyer.**
- **Draft:** Learn how the industry works before you search for the buyer. Some stages pass through only a few plants, and that narrows your search. In the Kit's worked example, which uses invented company names, bauxite from a mine must go to an aluminium smelter, and there are fewer than 150 smelters in the world. The example then rules routes out one by one. There is no smelter in the mine's country. UN trade statistics (Comtrade) show which countries import bauxite from that country. Maps show whether the mine is linked by rail to a deep-water port. The miner's shipping subsidiary has a warehouse at that port. Each step removes candidates before any company records are needed.

**B3. Follow the ship: berth time, track history and draught.**
- **Teaching:** Watch vessels that berth for hours next to the exporter's facility; save their journeys (fleets, port alerts); use several tracking sites because coverage and free data differ; draught (how deep the hull sits) rises when a ship is loaded, which helps tell loading from unloading; ships make several stops. Can buy own AIS receiver; sharing its data with a platform may expose a sensitive investigation.
- **Location:** https://kit.exposingtheinvisible.org/en/supply-chain.html#the-trader-shipping-company
- **Status:** OVERLAP with **Identify a ship by its IMO number, then follow its track.** Citation-worthy additions: draught as loaded/unloaded indicator; berth-next-to-facility heuristic; caution about feeding your own receiver to a platform. ("draught" absent from lessons.md.)
- **Durability:** durable; platform features tool-specific (2019).
- **Where:** extend that technique (Aircraft and ships).
- **Draft (addition):** A ship that stays berthed for several hours next to a company's facility is probably loading or unloading there. To tell which, compare the ship's draught, the depth of its hull below the waterline, before and after the stop. A higher draught means a heavier ship, so cargo was loaded. Ships often make several stops, so check each one. Search more than one tracking site, because their coverage and free data differ. If you set up your own receiver, think before sharing its data with a tracking platform, because that can expose a sensitive investigation.

**B4. Use customs records and HS codes to name importer and exporter.**
- **Teaching:** Customs/shipping-manifest data (sold by commercial vendors for some countries) usually gives importer and exporter names, shipment date (at least month), weight, HS code, ports of loading and discharge; sometimes value, vessel, addresses, notify party. If one country does not sell its data, buy the other side's. You need the HS code (Harmonized System, World Customs Organization: 21 sections, 97 chapters; 6 digits international, 8–10 digits national; revised every few years). Expect false positives and many spellings of one company name; clean before analysis.
- **Location:** https://kit.exposingtheinvisible.org/en/supply-chain.html#the-further-processor-can-producer
- **Status:** NEW (no "HS code", "bill of lading"; "customs" appears only in other senses). Related: **Read a weapon's markings, then trace it in trade records.**
- **Durability:** durable concept; vendor list and "2017 HS edition" tool-specific (2019; HS 2022 is now in force and HS 2028 is scheduled — verify).
- **Where:** new technique **Find who shipped to whom in customs records.**
- **Draft:** Customs records list individual shipments. Depending on the country, they usually give the exporter and importer, the date (at least the month), the weight, the product code and the ports of loading and arrival. Some also give the value, the vessel and the company that was notified when the goods arrived. Several companies sell this data, but only for some countries. If one country's records are not for sale, the other country in the trade may sell the same shipment. To search or buy the data you need the product's HS code. This is the Harmonized System of the World Customs Organization, which groups goods into 21 sections and 97 chapters, with finer national codes below them. The codes are revised every few years. Expect false matches and many spellings of the same company, and clean the data before you count anything.

**B5. Find out where materials are mixed; downstream of mixing every buyer is exposed.**
- **Teaching:** A link to a famous brand needs more than a photo of its cans on a supplier's site (grades differ). Traceability: some products are segregated (identity preserved), e.g. certified goods; most are mixed. Find where mixing happens (company filings, industry magazines, NGO research, expert and company interviews). Downstream of mixing, all buyers are part of the chain, even if one batch cannot be traced. Trade press that is only positive may be sponsored.
- **Location:** https://kit.exposingtheinvisible.org/en/supply-chain.html#the-manufacturer-soft-drink-company ; #data-access
- **Status:** NEW ("traceab" 1 unrelated hit; "mix" hits unrelated).
- **Durability:** durable.
- **Where:** new technique **Find where the material is mixed before you link a brand to it.**
- **Draft:** A supplier's website showing a famous brand's product is not proof that your material reached that brand. Different product lines may use different grades of material. Find out where materials from different sources are mixed. Some products are kept separate all the way, for example many certified products, so they can be traced to a single source. Most are mixed at some stage. After the point of mixing, every buyer is part of the supply chain, even though no single batch can be traced. Company filings, trade magazines, NGO reports and interviews with industry experts can show where mixing happens. Treat trade articles that are only positive with care, because the company you are investigating may have paid for them.

**B6. Expect legal pushback; get advice and don't warn the company early.**
- **Teaching:** Supply-chain research needs a very high standard of proof at every link; companies defend reputations hard; lawsuits, including SLAPPs, are common even when findings are accurate; investigators often get legal advice before publishing. Research the company thoroughly before contacting it, and do not reveal or hint at accusations before you have solid proof. Release findings in stages to cope with PR teams.
- **Location:** https://kit.exposingtheinvisible.org/en/supply-chain.html#legal-issues ; #the-manufacturer-soft-drink-company (Warning box); #risks-and-considerations
- **Status:** NEW (the one case-insensitive "slapp" hit in lessons.md is "slapped" in a case; no "legal advice", "libel", "defam"). Related: **Prepare for attacks once your work is public.** (digital attacks, not lawsuits).
- **Durability:** durable.
- **Where:** Working safely & ethically → `#### Opsec` (or Sensemaking → Keep records and report): new technique **Get legal advice before you name a company.**
- **Draft:** Naming a company as linked to abuse carries legal risk, even when your findings are accurate. Large companies defend their reputations hard. Some file lawsuits meant to intimidate and delay, called SLAPPs (strategic lawsuits against public participation), even when the case has little merit. So every link in your chain needs strong evidence, and investigators often get legal advice before they publish. Before you contact the company, research it thoroughly. Do not reveal or hint at an accusation until you have solid proof.

### C. Websites and infrastructure (People, organizations… → `#### Websites and infrastructure`)

**C1. Read robots.txt and sitemap.xml for unlisted files.**
- **Teaching:** robots.txt lists paths a site asks crawlers to avoid — sometimes the files an admin wanted hidden; each subdomain has its own. sitemap.xml lists pages the site wants indexed, including ones that rarely appear in search. Example: the PCI Security Standards Council's robots.txt listed Word, PDF and spreadsheet files that did not show up in search results (2019).
- **Location:** https://kit.exposingtheinvisible.org/en/web.html#robots-txt ; #sitemap-xml
- **Status:** NEW ("robots.txt", "sitemap" absent). Note boundary with **Stay passive: probing a system is not open-source research.** (which forbids editing URLs "to reach what a site do[es not publish]"). Opening paths a site itself lists in a public file is reading what it publishes, but opening a path listed under "Disallow" is a grey zone: flag for the user. The Kit itself warns such files may contain malware.
- **Durability:** durable.
- **Where:** new technique **Read a site's robots.txt and sitemap.**
- **Draft:** Two public files on most websites list pages that may not appear in search results. The first is robots.txt, found by adding /robots.txt to the domain. It asks search engines and archives not to collect certain pages or files, and sometimes it lists the very files the site's owner wanted to keep out of sight. Each subdomain, such as blog.example.org, has its own robots.txt. The second is sitemap.xml, which lists the pages the site wants search engines to find, including pages that rarely rank. The Kit found that one standards body's robots.txt listed Word, PDF and spreadsheet files that did not turn up in ordinary searches. Treat any file you download this way as possibly unsafe, and open it away from your own computer.

**C2. Check WHOIS on several services, and use history and reverse WHOIS.**
- **Teaching:** Different WHOIS services return different detail for the same domain (usps.com example, 19 Feb 2019). Historical WHOIS can show owners who once failed to hide; in the Carbanak case, a researcher linked hundreds of domains first registered with the same phone number and Yahoo email. Reverse WHOIS lists domains registered with a given email, phone or name. GDPR has redacted much EU registrant data.
- **Location:** https://kit.exposingtheinvisible.org/en/web.html#basic-whois-look-up ; #historic-whois ; #reverse-whois-look-up
- **Status:** OVERLAP with **Check a domain's ownership history, not just its old pages.** (history of registrar/name servers). NEW part: reverse WHOIS by registrant email/phone; querying several WHOIS services.
- **Durability:** durable method; services tool-specific (2019/2023; DomainTools history paid; Whoisology needs account).
- **Where:** new technique **Search for other domains registered with the same email or phone.**
- **Draft:** Registration records for a domain, called WHOIS records, can include the registrant's email address and phone number. A reverse WHOIS search lists other domains registered with the same email, phone or name. Historical records matter too, because an owner who hides now may not have hidden when the domain was first registered. In the Carbanak case, the Kit says, a researcher used historical records to find hundreds of domains first registered with the same phone number and Yahoo email address. Query more than one WHOIS service, because they return different amounts of detail for the same domain. Since the EU's data protection law (GDPR), many records hide personal details.

**C3. Request redacted registrant data through ICANN's RDRS.**
- **Teaching:** Since December 2023 ICANN's Registration Data Request Service lets registered users request non-public registrant data for generic TLDs (.com, .org, .net…), not country-code domains; reasons include "Research (non-security)"; access not guaranteed and does not reach behind privacy/proxy services.
- **Location:** https://kit.exposingtheinvisible.org/en/disinformation.html#discover-who-is-behind-the-website
- **Status:** NEW ("RDRS" absent).
- **Durability:** tool-specific (Feb 2024). Checked https://www.icann.org/rdrs-en on 2026-12-06: the pilot ran 28 Nov 2023 – 30 Nov 2025 and ICANN's Board resolved to continue RDRS for up to two more years while policy work continues → status chip [still works] as a service, but whether research requests are granted is unverified.
- **Where:** Tool note (dated 2024) under People, organizations…; or a sentence in C2.
- **Draft (tool note):** **ICANN Registration Data Request Service (RDRS)** (2024): a form, started in December 2023, for asking registrars to disclose the hidden registrant details of a domain. It covers generic domains such as .com, .org and .net, not country domains such as .fr. You need an ICANN account and must say why you want the data; research is one of the listed reasons. ICANN does not guarantee disclosure, and a privacy or proxy service can still hide the owner. On 6 December 2026 ICANN's page said the service would continue after its pilot ended in November 2025.

**C4. Download the documents a site hosts and read their metadata (safely).**
- **Teaching:** If ownership tools fail, download the site's PDFs, spreadsheets and documents and read their properties (author, dates). Example: Salon (2014) found the PDFs on a policy site run by Campbell Brown were authored by staff of a separate policy group; the Kit replicated it from a Wayback copy (author field: a named staffer). Metadata can be absent, edited, or reflect a different device owner; corroborate. Open untrusted files on a separate offline machine or Tails.
- **Location:** https://kit.exposingtheinvisible.org/en/web.html#metadata-analysis
- **Status:** NEW for websites' document metadata (guide covers image EXIF and leaked-file metadata). **CONFLICT (partial):** the Kit also suggests uploading documents to Google Drive or a free online PDF reader to view metadata. That shares the file with a third party, which the guide's **Know what your tools reveal, and use material lawfully.** and the Protocol's security guidance warn against; keep only the offline route.
- **Durability:** durable.
- **Where:** new technique **Read the author field in the documents a site publishes.**
- **Draft:** Documents that a website hosts, such as PDFs, spreadsheets and Word files, often keep details of who made them. If you cannot find out who runs a site, download its documents and read their properties, such as the author's name and the creation date. In 2014 a writer at Salon looked at the PDFs on an education policy website run by the former broadcaster Campbell Brown. The author fields showed they had been written by staff of a separate right-leaning policy group, a link that had not been known. Metadata can be missing or changed, and it may name whoever owned the computer rather than the writer, so confirm it in other ways. Downloaded files can carry malware, so open them on a separate computer kept offline, or in a system started from a USB stick such as Tails, not on your work computer and not in an online viewer.

**C5. A copied page can carry someone else's tracking ID.**
- **Teaching:** Pages copied from another site keep its analytics ID. Searching the White House's UA- ID returned parody and gaming sites that had copied the source code. So a shared ID is a lead, not proof; check each match.
- **Location:** https://kit.exposingtheinvisible.org/en/web.html#finding-connections-with-reverse-google-analytics-id
- **Status:** OVERLAP with **Link anonymous sites through shared tracking IDs.** Citation-worthy addition (the copying caveat is not in the guide). The Kit also notes AdSense `ca-pub-` IDs (disinformation chapter, 2024) and that UA- IDs were deactivated on 1 July 2023 (already in guide).
- **Durability:** durable.
- **Where:** extend that technique.
- **Draft (addition):** A shared ID is a lead, not proof. Someone who copies a page's code also copies its tracking ID. When the Kit searched the White House website's analytics ID, the results included parody and gaming sites that had copied its code without removing the ID. Advertising IDs, such as Google AdSense codes that begin `ca-pub-`, can link sites in the same way.

**C6. Reverse IP and shared hosting: weak link only.**
- **Teaching:** Sites on the same IP may share an owner, but unrelated sites often share servers; Bing `IP:` operator lists pages on an IP; BuiltWith shows shared technology.
- **Location:** https://kit.exposingtheinvisible.org/en/web.html#finding-information-with-shared-hosting-and-reverse-ip-search
- **Status:** OVERLAP with **Find copies of a fake site by shared technical fingerprints.** (already warns that on cloud hosts most co-hosted domains are unrelated). No citation-worthy addition except Bing `ip:` (tool-specific, 2019, unverified; check operators reference).
- **Durability:** tool-specific.
- **Where:** possibly an operators-reference row for Bing `ip:` (mark unverified).

**C7. Read HTML comments in page source.** Comments (`<!-- -->`) can name maintainers, addresses or notes. OVERLAP-ish (guide uses page source for IDs and TikTok fields). Low value; reject unless a technique on page source is written. Location: https://kit.exposingtheinvisible.org/en/web.html#discovering-useful-information-in-a-webpages-source-code

**C8. Find disinformation sites from fact-check databases on a "data void".**
- **Teaching:** Start from a polarising topic or "data void" (a term with little reliable content, so manipulators fill results), search fact-check aggregators (Google Fact Check Explorer, EDMO repository, IFCN databases), take the sites they name as entry points, then WHOIS, ad/analytics IDs, amplification.
- **Location:** https://kit.exposingtheinvisible.org/en/disinformation.html#identify-a-disinformation-website
- **Status:** OVERLAP: the Verification tool note "Searching fact-checkers directly" (2020) already covers searching fact-checkers; Fact Check Explorer is named there. "data void" absent. Moderate value.
- **Durability:** method durable; databases tool-specific (Feb 2024).
- **Where:** Verification → `#### Check the claim` or Searching with AI…; low priority.

### D. Archives (Archives & the past / Collecting & preserving)

**D1. Archived copies can be removed; keep your own.**
- **Teaching:** Site owners can get Wayback Machine copies removed by asking the Internet Archive or by changing robots.txt; in 2018 a journalist's blog changed its robots.txt and the archive then removed the blog's captures. EU "right to be forgotten" requests can remove search results. archive.today ignores robots.txt. So keep your own copy as well as a public archive.
- **Location:** https://kit.exposingtheinvisible.org/en/web-archive.html#limitations-of-the-wayback-machine ; #archive-today
- **Status:** OVERLAP with **Save a copy before the page disappears.** / **Archive a post when you first see it.** Citation-worthy addition: public archive copies themselves can disappear at the owner's request.
- **Durability:** durable. (Wayback policy on robots.txt has changed over time; the Kit itself notes it "does not always comply". Verify current practice before stating it.)
- **Where:** extend **Archive a post when you first see it.**
- **Draft (addition):** A public archive copy can also disappear. A site's owner can ask the Internet Archive to remove copies, or block its crawler in the site's robots.txt file. In 2018, the Kit reports, the blog of a US journalist changed its robots.txt after a dispute, and the Wayback Machine then removed the blog's archived copies. So keep your own copy as well as the public one.

**D2. Read the capture time from the Wayback URL; list every archived page of a domain.**
- **Teaching:** The 14-digit number in a Wayback URL is the capture time (YYYYMMDDhhmmss); `web.archive.org/*/domain/*` lists all captured pages under a domain; calendar dot colours (blue = full capture, green = redirect, orange/red = error).
- **Location:** https://kit.exposingtheinvisible.org/en/web-archive.html#looking-up-pages-with-wayback-machine ; #quick-look-up-techniques-using-your-browser
- **Status:** check: lessons.md has no Wayback URL-timestamp explanation (grep "timestamp" hits are unrelated). NEW but small; better as a Tool note (2019, verify dot colours).
- **Durability:** tool-specific (2019).
- **Where:** Tool notes in Archives & the past.
- **Draft (tool note):** **Wayback Machine URLs** (2019): the 14-digit number in an archived page's address is the time of capture, written year, month, day, hour, minute, second. Adding `*/` before a domain, and `*` after it, lists every archived page under that domain.

**D3. Tool status from this chapter.** Google Cache: the Kit (2019) recommends it; Google removed cached-page links in 2024 (not re-checked here) → [gone]. WebCite: on 2026-12-06 its home page said "We are currently not accepting archiving requests" (old snapshots still viewable) → [gone] for new captures. Visualping / ChangeTower free-tier limits are 2019 figures → [unverified]. Wayback Machine Downloader (Ruby script) → [unverified].

### E. Land and property records (People, organizations… → `#### Companies, property and money`)

**E1. Read building permit and planning applications.**
- **Teaching:** Permit applications held by local government usually contain site plans, floor plans, sections and elevations, materials, proposed use, whether approved and conditions; many councils let you search by keyword, reference, address or postcode and show applications on a map (Croydon example). Combine with A3 (permits can name the owner).
- **Location:** https://kit.exposingtheinvisible.org/en/maps.html#building-permit-applications ; https://kit.exposingtheinvisible.org/en/companies.html#where-to-check-for-beneficial-owners
- **Status:** OVERLAP with **Read the paperwork that projects are required to file.** (RFQs, contract awards, EIS). NEW detail: planning/building permit applications and what they contain.
- **Durability:** durable.
- **Where:** extend **Read the paperwork that projects are required to file.**
- **Draft (addition):** Applications for building permits are often public at the local council. They usually include drawings of the site and the buildings, the materials, the planned use, and whether the permit was granted and on what conditions. Many councils let you search applications by address, postcode or reference number, and show them on a map. An application can also name the owner when other records name only a company.

**E2. Use the cadastre and zoning maps; expect fees.**
- **Teaching:** A cadastre is the official register of land parcels and their owners; held nationally or locally; some online (Switzerland, Czech Republic), often for a fee; not all land is registered. Zoning maps show permitted uses. Resource-rich countries publish mining cadastres (Mozambique portal) with licences and contracts.
- **Location:** https://kit.exposingtheinvisible.org/en/maps.html#cadaster-land-ownership-and-boundaries ; #zoning-maps ; #mining-and-resources (and #mining-and-resource-maps)
- **Status:** NEW ("cadast", "zoning" absent). Guide's property technique is US-assessor-centred.
- **Durability:** durable; named portals tool-specific (2019/2023).
- **Where:** extend **Trace property through the assessor, then the owner's owner.** or new technique **Outside the US, look for the cadastre.**
- **Draft:** Outside the United States, land ownership is usually recorded in a cadastre, the official register of land parcels, their boundaries and their owners. It may be kept by the national or the local government. A few countries, such as Switzerland and the Czech Republic, have interactive cadastral maps online, but most charge a fee, and not all land is registered. Some resource-rich countries publish mining cadastres that list exploration and extraction licences and contracts. Zoning maps, which show what each area may be used for, can tell you what a site is allowed to become.

### F. Evidence and reasoning (Sensemaking & the research process → `#### Weigh the evidence`; Verification → `#### Check the claim`)

**F1. Weigh a statement by whether it goes against the speaker's interest.**
- **Teaching:** The same source can be weak for one statement and strong for another. A company spokesperson's denial of pollution is weak; an admission by the same company (or a company-commissioned study finding pollution) is strong. Assess motivation relative to each specific claim. A denial is direct evidence that the company denies it, but only indirect evidence about the pollution.
- **Location:** https://kit.exposingtheinvisible.org/en/evaluate-evidence.html#strength-accuracy-of-sources ; #direct-vs-indirect-evidence
- **Status:** OVERLAP with **Rate the source and the information separately.** Citation-worthy addition: strength depends on the claim's direction relative to the source's interest.
- **Durability:** durable.
- **Where:** extend **Rate the source and the information separately.** (or new technique **Give more weight to a statement that costs its speaker.**)
- **Draft:** A source is not simply strong or weak. Its strength depends on what it says and whether that suits it. In the Kit's example about a river, a company spokesperson who says the company is not polluting the river gives weak evidence, because the company has a reason to deny it. If a study the company paid for finds that it is polluting the river, that is strong evidence, because the finding goes against the company's interest. The denial is still direct evidence of one thing: that the company denies it.

**F2. Fill a table of evidence against competing hypotheses.**
- **Teaching:** Analysis of competing hypotheses (ACH): list rival explanations; for each item mark consistent or inconsistent with each. In the Kit's river table most items (pipeline, dead fish, lab result, scientist) fit both "company X caused it" and "something else caused it"; only the mayor's statement, the CEO recording and effluent samples separated them. Expect some evidence inconsistent with the best hypothesis; explain it. If strong evidence contradicts your hypothesis, drop or revise it; e.g. a storm washing organic matter in could explain fish deaths — verify with weather records or experts.
- **Location:** https://kit.exposingtheinvisible.org/en/evaluate-evidence.html#analysing-competing-hypotheses
- **Status:** OVERLAP with **Look for the competing explanation.** Citation-worthy addition: the matrix method and the point that most evidence fits both explanations.
- **Durability:** durable.
- **Where:** extend **Look for the competing explanation.**
- **Draft (addition):** One way to do this is a table. Write the rival explanations across the top and your evidence down the side, and mark each item as consistent or inconsistent with each explanation. In the Kit's example about a polluted river, most items, such as photos of dead fish and a laboratory result, fitted both "company X caused it" and "something else caused it". Only three items told the two apart: the mayor's statement, a recording of the chief executive, and samples taken from the company's own outflow pipe. Items that fit every explanation do not help you choose between them.

**F3. Write a private, fully footnoted version of your findings.** Footnote every statement to its evidence, so nothing unsupported slips in and evidence is quick to find. Location: https://kit.exposingtheinvisible.org/en/evaluate-evidence.html#analysing-competing-hypotheses (Tip). Status: OVERLAP with **Write a short summary before you conclude.** / **Grade your confidence and keep records.** Minor; add one sentence only if desired. Durable.

**F4. Do not republish data you bought.**
- **Teaching:** Commercial providers of registry, trade or land data usually forbid republishing; avoid republishing purchased material, but referring to it and quoting key parts is normally possible under fair use / fair dealing, which differs by country.
- **Location:** https://kit.exposingtheinvisible.org/en/evaluate-evidence.html#use-of-commercial-information
- **Status:** NEW.
- **Durability:** durable (legal detail jurisdiction-dependent).
- **Where:** Sensemaking → `#### Keep records and report`, or Working safely & ethically → Ethics and privacy (pairs with B4 customs data).
- **Draft:** Data bought from commercial providers, such as company, trade or land records, usually comes with terms that forbid you to republish it. Do not publish the purchased records themselves. You can normally describe them and quote key parts, under the copyright exceptions called fair use or fair dealing. These rules differ from country to country, so check the law where you work.

**F5. Check crowdsourced reports against when and where they could have come from.**
- **Teaching:** Decide in advance how much verification is "enough"; vet unverifiable submissions: do they look like expected data, arrive at an expected time (no voting-violation report before polls open) and from an expected place; mark unverified items; crowdsourcing is open to deliberate corruption (bots, organised users); crowdsourced data is usually not representative; combine with satellite imagery or field checks (Golos "Karta Narusheniy" published unverified with disclaimer and sent field teams for serious incidents).
- **Location:** https://kit.exposingtheinvisible.org/en/crowdsourcing.html#develop-a-verification-protocol ; #define-audience-scope-and-duration
- **Status:** NEW ("crowdsourc" 1 hit, unrelated: **Identify unlabelled sites with crowd-sourced maps and signs.**).
- **Durability:** durable.
- **Where:** Verification → `#### Prepare and report`, new technique **Set the verification rules before you crowdsource.**
- **Draft:** If you ask the public to send reports, decide before you start how much checking a report needs before you publish it. Reports you cannot verify can still be screened. Ask whether a report looks like what you expected, whether it arrived at a possible time and whether it came from a possible place. For example, a report of a voting violation cannot come in before the polls opened. Mark unverified reports clearly if you publish them. Opponents can flood a project with false reports, using bots or organised users, so watch for signs of that. Crowdsourced reports are usually not a representative sample of the population. Some projects check serious reports with field teams or satellite imagery.

### G. Working safely & ethically (`#### Opsec`, `#### Ethics and privacy`)

**G1. Risk passes between you and the people you work with.**
- **Teaching:** "Risk is inherited": interviewing someone at high risk raises your risk before and after the meeting, and at publication; investigating powerful people raises it for longer if they learn of it. Equally, your ordinary habits (e.g. using a mobile phone on the network) can endanger contacts in high-risk areas. Order your work: background research and low-risk interviews first; reassess as you go.
- **Location:** https://kit.exposingtheinvisible.org/en/safety.html#field-safety
- **Status:** OVERLAP with **List everyone your work could put at risk.** (Protocol-based). Citation-worthy additions: the two-way transfer of risk; timing (risk rises around the meeting and at publication); sequencing low-risk steps first. ("inherit" absent.)
- **Durability:** durable. No conflict with the Protocol.
- **Where:** extend **List everyone your work could put at risk.**
- **Draft (addition):** Risk passes in both directions. If you interview someone who is at high risk, some of their risk passes to you, before and after the meeting and again when you publish. If the powerful people you investigate learn of your work, your risk can stay high for a long time. Your own habits can also put others at risk. Using a mobile phone may be harmless where you live and dangerous for a contact in a high-risk area. Do background research and lower-risk interviews first, and reassess the risks as you learn more.

**G2. Score each threat by likelihood and impact.** Threat matrix from Tactical Tech's Holistic Security: risk rises with likelihood and with impact; plan prevention, response and recovery; revisit during the work. Location: https://kit.exposingtheinvisible.org/en/safety.html#risk-assessment-and-risk-mitigation. Status: OVERLAP with **Plan opsec from a threat model; keep identities apart.** ("likelihood" absent). Small citation-worthy addition. Durable.
- **Draft (addition):** For each threat, judge how likely it is and how much harm it would do. The higher either one is, the higher the risk. Plan how you would prevent each serious threat, respond to it and recover from it, and review the list as the work goes on.

**G3. A rarely visited page shows the owner who is looking.**
- **Teaching:** Repeated visits from one location to a low-traffic page, such as a company's board-of-directors page, can tell the company it is being researched.
- **Location:** https://kit.exposingtheinvisible.org/en/safety.html#virtual-private-networks-vpns ; https://kit.exposingtheinvisible.org/en/web.html (VPN section)
- **Status:** OVERLAP with **Vary your sources and your search patterns.** and **Don't let your research alert the subject.** Good concrete example to add.
- **Durability:** durable.
- **Draft (addition):** A page that few people visit, such as a company's list of board members, makes your visits stand out. If you return to it again and again from the same place, the company may notice that someone is researching it.

**G4. CONFLICT — VPN overclaim.** Safety and Web chapters say that with a VPN "neither the web browser, your internet service provider nor the site you visit will see your IP or be able to identify you". The guide (**Hide your connection, and know what that does not hide.**, Bellingcat/Protocol-aligned) says a VPN moves trust to the VPN company and does not make you anonymous. The Kit also lists browser fingerprinting and WebRTC leaks, which contradict its own claim. Resolution: follow the guide/Protocol; do not cite the Kit's VPN paragraph. Location: https://kit.exposingtheinvisible.org/en/safety.html#virtual-private-networks-vpns

**G5. Browser fingerprinting and leak tests.**
- **Teaching:** Sites can identify a browser from its settings even when you are not logged in (fingerprinting); test your research browser with EFF's Cover Your Tracks or BrowserLeaks, including WebRTC and DNS leaks, which can reveal your real IP even with a VPN.
- **Location:** https://kit.exposingtheinvisible.org/en/safety.html#browsers ; https://kit.exposingtheinvisible.org/en/web.html#web-host (Safety first box)
- **Status:** NEW (fingerprint hits in lessons.md are TLS/favicon, not browser). 
- **Durability:** concept durable; test sites tool-specific (2021/2023).
- **Where:** extend **Hide your connection, and know what that does not hide.**
- **Draft (addition):** Hiding your IP address is not enough. Sites can recognise a browser from its settings, such as screen size and installed fonts, even when you are not logged in. This is called fingerprinting. Before you rely on a research browser, test it with a service such as the Electronic Frontier Foundation's Cover Your Tracks. Also check for WebRTC and DNS leaks, which can reveal your real address or the sites you visit even when you use a VPN.

**G6. Phones are always locatable; carry only what you must.**
- **Teaching:** Every mobile phone can be located by the network operator; GPS, Wi-Fi and Bluetooth make it more precise and expose it to more parties. Decide what devices to bring; don't take risks on others' behalf ("a device might take you safely to a meeting and back - but it might expose your source forever"). Consider a disposable phone. Live location sharing helps a safety contact but can expose you; on sensitive work avoid sharing or storing location without encryption.
- **Location:** https://kit.exposingtheinvisible.org/en/safety.html#communication ; #keeping-your-location-safe
- **Status:** NEW for field/phone opsec (guide's opsec is online; **Treat a location track as sensitive personal data.** is about others' tracks). Out of the Protocol's online scope but not in conflict.
- **Durability:** durable.
- **Where:** Working safely & ethically → `#### Opsec`, new technique **Decide which devices to carry; every phone can be located.**
- **Draft:** The mobile network can always tell where a phone is, because that is how mobile networks work. GPS, Wi-Fi and Bluetooth make the position more precise and let more companies and apps see it. Before you travel to meet someone, decide which devices to take. A smartphone is useful, but it is also a tracking device, and it can expose the person you meet as well as you. If you think your phone may be watched, consider a separate phone that is not linked to you. Sharing your live location with a colleague can help keep you safe, but anyone who gains access to that data can follow you too.

**G7. Encrypted email still exposes who wrote to whom.** PGP encrypts content, not sender, recipient, subject line or time. Check that encryption is legal where you work. Location: https://kit.exposingtheinvisible.org/en/safety.html#communication ; #online-safety. Status: NEW ("PGP" absent; "encrypt" 1 hit). Durable. Where: Opsec.
- **Draft:** Encrypting an email with PGP hides its content, but not who sent it, who received it, its subject line or when it was sent. Those details alone can expose a source. Some countries restrict the use of encryption, so check the law before you rely on it.

**G8. Search for your own exposed data, and don't use what you find in others'.**
- **Teaching:** "Defensive dorking": search your own name/organisation with `filetype:` and `site:` to find exposed documents. Every query is logged by the search engine, so do not type secrets (e.g. ID numbers) into it. If you come across exposed passwords: don't share them, encrypt any file you saved, never test or use them, tell the site's administrator (the Kit notified a school whose password list it found).
- **Location:** https://kit.exposingtheinvisible.org/en/google-dorking.html#defensive-dorking ; #looking-for-sensitive-information ; #to-dork-or-not-to-dork
- **Status:** OVERLAP with **Stay passive: probing a system is not open-source research.** and **Know what your tools reveal…**; NEW: the handling rule for credentials found by search, and self-audit. Consistent with the Protocol (lawful, passive). The Kit's note that downloading files from public servers can be prosecutable under the US CFAA (2019) supports caution.
- **Durability:** durable.
- **Where:** Opsec, new technique **Search for what is exposed about you, and leave others' secrets alone.**
- **Draft:** Use search operators to check what the web exposes about you or your organisation. Search your name or your organisation's domain with `filetype:pdf`, `filetype:xlsx` and similar. Do not search for secrets such as an identity number, because the search engine records every query. You may come across passwords or other credentials that someone has exposed by mistake. Do not use them, test them or share them. Encrypt any file that contains them, and tell the administrator of the site. Tactical Tech found real passwords for a North American high school this way and told the school, which removed the list.

**G9. Right of reply.**
- **Teaching:** Before publishing allegations, give the subject a chance to respond (a legal duty in some countries; ethical everywhere). Usually do it after most of the work is done; send a polite written list of questions about the allegations. Time it carefully: contact can expose you and your sources; sources may then be threatened, deny earlier statements or withdraw.
- **Location:** https://kit.exposingtheinvisible.org/en/interviews.html#right-of-reply
- **Status:** NEW ("right of reply" absent).
- **Durability:** durable.
- **Where:** Verification → `#### Prepare and report` or Sensemaking → `#### Keep records and report`: new technique **Give the people you accuse a chance to reply.**
- **Draft:** If you plan to publish that someone did wrong, give them a chance to respond first. Some countries' libel laws require this, and it is fair everywhere. It also lets you correct anything you misunderstood. Contact them near the end of the work and send a written list of questions about each allegation. Time this with care. Once the subject knows, they may interfere, and your sources may be threatened, may deny what they told you or may ask you not to use it.

**G10. Removing a name may not anonymise a source.** Employer, exact place, age, history or family can identify someone; e.g. a Syrian woman in a small Norwegian town may be one of very few. Location: https://kit.exposingtheinvisible.org/en/interviews.html#anonymous. Status: OVERLAP with **Cover a face completely, and hide every other route to the person.** / **Treat public data as private when it can be combined.** Adds a clear example; optional.

**G11. A trusted source can change.** Re-check a source's reliability at each meeting; warning sign: sudden questions about where you live, your partner, who gave you evidence (they may have been threatened). Location: https://kit.exposingtheinvisible.org/en/manage-sources.html#is-your-source-compromised. Status: NEW, but about human sources; low priority for a search guide. Durable.

**G12. CONFLICT — cover stories and backed-up personas.** Field Research says investigators may use cover stories, up to "entire persona[s]… confirmed by your online persona if someone attempts to research you" (not recommended for beginners). The guide (**Weigh a research identity against the rules and honesty.**) follows the Protocol: research identities only for security and passive viewing; misrepresentation to draw information out of people falls outside open-source work and can taint evidence. Resolution: do not add; the Protocol governs. Location: https://kit.exposingtheinvisible.org/en/field-research.html#create-cover-stories

**G13. CONFLICT (minor) — third-party services for sensitive files.** Web chapter suggests Google Drive or an online PDF reader to inspect downloaded documents; Supply Chain suggests GitHub/Bitbucket to track team files. Both place investigation material with third parties, against the guide's **Know what your tools reveal…** and the Protocol's security advice. Resolution: do not cite these suggestions.

**G14. CONFLICT (minor) — PDF copies as backups.** Web-archive chapter (2019) suggests saving "HTML or PDF copies" of key pages. Under the Protocol/guide, PDF is for working notes only because it strips metadata. Resolution: cite the Kit only for D1, not for its capture advice.

**G15. Single-use research identities and compartmentalised accounts.** Safety and Web chapters: separate email (Proton/Tutanota), separate browser for research, separate social accounts, single-use identity per investigation, separate email for each tool sign-up. Status: OVERLAP with **Plan opsec from a threat model; keep identities apart.** and **Weigh a research identity…**; no conflict if kept to passive use. No citation-worthy addition.

### H. Other

**H1. Use election regulators' published spending records.** UK Electoral Commission publishes verified campaign spending invoices, donations, loans for parties, campaigners and referendum participants since 2001; filter, then export CSV for analysis. Many countries have similar bodies. Location: https://kit.exposingtheinvisible.org/en/elections.html#data-from-uk-regulators-political-spending-in-the-uk. Status: NEW ("Electoral Commission", "campaign finance" absent). Durability: durable principle; UK portal 2019 (search.electoralcommission.org.uk returned a site 403 to curl on 2026-12-06: inconclusive). Where: Records and registries; new technique **Read what campaigns must report to the election regulator.**
- **Draft:** Many countries require political parties and campaigns to report donations, loans and spending to an election regulator, which may publish the records. In the UK, the Electoral Commission publishes this data for parties, campaigners and referendum participants back to 2001, including the invoices behind spending returns. Filter the search to the election and the type of record you need, then export the results as a spreadsheet file so that you can sort and total them.

**H2. CVs reveal code names.** People who work on secret programmes still list skills and programme names in CVs; ICWATCH (2015) collected about 27,000 LinkedIn CVs of apparent intelligence-sector workers. Location: https://kit.exposingtheinvisible.org/en/signs-symbols.html#what-s-in-a-code-name. Status: partly OVERLAP (**Separate a person from other people with the same name.** uses CVs). Ethics concern (bulk profiling of individuals; Protocol proportionality, **Collect only what the question needs.**). Do not add as a technique; at most a cross-reference.

**H3. Geolocation four-phase loop; fixed vs movable clues.** Collect everything, rank clues (a shop sign stays put; a number plate moves), search the fixed one, check, and loop back using the next clue (plate region → narrow shop search). Location: https://kit.exposingtheinvisible.org/en/geolocation.html#how-can-geographic-location-be-determined. Status: OVERLAP with **Before geolocating an image, check it has hard anchors.** and **Collect all readable text, then search the rarest in quotes.** No citation-worthy addition beyond the worked case below.

---

## Possible worked cases

**Case 1. Did Egyptian armoured vehicles reach Tobruk? (geolocation, 2020)**
- Location: https://kit.exposingtheinvisible.org/en/geolocation.html#case-study-2-average-level-did-the-egyptian-armored-vehicles-go-to-tobruk (author @M_osint; page undated).
- Question: a June 2020 Facebook video of Egyptian military vehicles on a highway was captioned as heading to Tobruk, Libya — was it filmed in Libya?
- Obvious approach: accept the caption, or search the video for a famous landmark (there is none; footage is low quality).
- Steps: (1) list clues: Egyptian flags, wide highway, a Toyota, a petrol station with a distinctive blue sign; (2) choose the petrol station as the fixed anchor; (3) **Key step:** match the sign's logo to a chain by browsing Google Maps photos for Egyptian petrol stations → Al Taawun (Co-op); (4) search that chain along the north-west coastal road towards Libya, in Arabic and English → about 12 stations; (5) check each against the sequence in the video (a building before the station, one under construction after it, then empty land) → match near Ras Hajjaj.
- Answer: filmed about 250 km inside Egypt from the Libyan border, in the area of Egypt's western army camps; the location contradicts the claim that the vehicles were in Libya or Tobruk.
- Lesson: a brand sign narrows a search when the name is unreadable; and a correct location tests the claim only for the moment filmed (pairs with **A correct location does not prove the event.**).
- Cautions: the Kit's own steps are brief; the claim "contradicts" rests on one video, and direction of travel was westward. Tool used: Google Maps photos (2020–2023).

**Case 2. Who bought the $240 million Manhattan flat? (property and companies, 2019)**
- Location: https://kit.exposingtheinvisible.org/en/osint-ocean.html#example-1-nyc-building-ownership (anonymous "OSINT researcher", March 2021).
- Question: who is behind NYCP LLC, recorded in 2019 as buyer of a unit at 220 Central Park South for $239,958,220?
- Obvious approach: search the state company registry for NYCP LLC (no result; New York companies need not list officers) or OpenCorporates (too many similar names).
- Steps: (1) search NYC Department of Finance records (ACRIS) by party name → the 23 January 2019 deed, Block 1030 Lot 1026; (2) **Key step:** read the whole deed — page 5 names the buyer's sole member, K.P. Holdings LLC, and its authorised signatory; (3) state registry and OpenCorporates searches for both companies and the signatory fail; (4) the signatory's public LinkedIn shows years in the CEO's office at Citadel LLC; (5) Citadel's CEO is Kenneth Griffin; media reports and Citadel later confirmed he was the buyer.
- Answer: the signatory linked the shell company to Griffin's office — a strong lead, which media reports and Citadel confirmed.
- Lesson: read every page of a deed for the signatory, then trace the signatory's employer; a signatory is a lead, not proof.
- Cautions: the Kit says the example "is a bit of a cheat" because media had already reported the buyer. Naming the signatory, a private employee, in our case would raise the guide's own ethics rules (**Treat public data as private when it can be combined.**); refer to "an authorised signatory" without her name. ACRIS returned a bandwidth-policy redirect to curl on 2026-12-06 (inconclusive).

(The Kit's supply-chain bauxite story is explicitly fictional — not usable as a worked case. The Decagon Holdings example (A8) is too brief for five fields.)

---

## Best candidates (NEW, ranked)

1. **B4** Customs records and HS codes to name importer and exporter (supply chains — a gap).
2. **B5** Find where material is mixed before linking a brand (supply chains — a gap).
3. **A3** Find the hidden owner in papers a person had to sign (beneficial ownership — a gap).
4. **B2** Use industry bottlenecks and trade statistics to narrow buyers.
5. **G9** Give the people you accuse a chance to reply.
6. **C2** Reverse WHOIS by registrant email/phone, with historical records.
7. **C1** Read robots.txt and sitemap.xml (flag the passive-research boundary for the user).
8. **A5** Read officials' declarations of assets and interests.
9. **E2** Cadastres and zoning maps outside the US (with E1 extension on building permits).
10. **C4** Read the author field in documents a site publishes (offline route only).
11. **A1 + A4** Search every address and phone number in the filings (mass-registration address as signal).
12. **G6** Decide which devices to carry; every phone can be located.

Strong OVERLAP additions worth making: C5 (copied tracking IDs), B3 (draught), F1 (statements against interest), F2 (ACH table), G1 (risk passes both ways), D1 (archived copies can be removed), A8 (Decagon chain), E1 (building permits).

## Rejected

- **Tool lists and step-by-step tool tutorials** (map platforms, WHOIS sites, VPN and browser picks, Tor bridges, Visualping/ChangeTower, Wayback Downloader, DorkDorkGo, dorking operator table as of March 2019): tool-specific and dated 2019–2023; the guide's operators reference and opsec items already cover the durable parts.
- **Google Cache and WebCite advice** (Web archive chapter): Google removed its cache links in 2024 (widely reported; not re-checked in this session); WebCite stopped accepting archive requests (checked 2026-12-06).
- **VPN, cover stories, third-party document viewers, GitHub for team files, PDF backups:** conflict with the Protocol and guide (G4, G12–G14).
- **Field research, environmental sampling, bio-investigations, ocean datasets, climate adaptation:** physical fieldwork and science methods outside the guide's search/OSINT scope.
- **Interviews and source management (most of it):** journalistic practice for human sources; only right of reply (G9) and anonymity (G10) are kept. The Protocol covers online material.
- **Collaboration, investigative storytelling, world-story, anti-biometric campaign, critical maps, preamble/concepts:** advocacy, writing craft or personal essays; no search method.
- **Data acquisition (Google Sheets IMPORTHTML, APIs, PDF wrangling), Venmo public API, ad.watch:** tool-specific (2019–2021) or platform APIs that have since changed; the guide already covers ad libraries and data joins. Venmo/ICWATCH-style bulk collection of individuals' data also conflicts with **Collect only what the question needs.**
- **Fact-checking basics, visual evidence (photography composition), signs and symbols essay, navigating libraries:** overlap existing chapters (Verification, Images, Archives) without citation-worthy new detail.
- **Disinformation chapter beyond C3/C5/C8:** WHOIS, tracking IDs and amplification steps already in the guide (Bellingcat/OSINTme items).
- **Megaproject power-mapping and corporate-profile checklist:** overlap **Map the actors before you draw conclusions.**; the profile list is generic.
- **Kherson geolocation case (Case Study 3):** too few documented steps and partly overlaps existing Ukraine material; Case 1 is the better case.
- **Supply-chain "insurance files" and Shamir key-splitting:** the Kit itself calls it out of scope; specialised.
