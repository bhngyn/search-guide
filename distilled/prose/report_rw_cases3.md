# Prose audit report: rw_cases3

applied 74, unchanged 45, flagged 0, cut proposals 0

### APPLIED case25-717 (step 1 (key step))

**Old:** Part 1. Russell asked what could differ between now and 1918. Horses were still called horses, so it had to be the measurement. A 1918 advertisement would not give a height in metres, so a metric query cannot match it. He converted the number into the unit the field used. He searched [horse measurement]. Height is given in hands. One hand is 4 inches (101.6 mm), so 2 metres is about 19.7 hands.

**New:** Part 1. Russell asked what could be different between now and 1918. Horses were still called horses, so the difference had to be in the measurement. A 1918 advertisement would not give a height in metres, so a query in metres cannot match it. He needed to convert the number into the unit used for horses. He searched [horse measurement] and learned that a horse's height is given in hands. One hand is 4 inches (101.6 mm), so 2 metres is about 19.7 hands.

### APPLIED case25-718 (step 2)

**Old:** Part 1. One query asking for any height from 19 to 20 hands found little in the newspaper archive or in Google Books. He then stepped down one number at a time in that archive. [1918 horse sale "20 hands"], "19 hands" and "18 hands" returned nothing. [1918 horse sale "17 hands"] returned a hit.

**New:** Part 1. He first ran one query for any height from 19 to 20 hands. It found little in the newspaper archive or in Google Books. He then searched the newspaper archive again, one height at a time, going down by one hand each time. [1918 horse sale "20 hands"], "19 hands" and "18 hands" returned nothing. [1918 horse sale "17 hands"] returned a hit.

### APPLIED case25-719 (step 3)

**Old:** Part 1. The hit was in the Gettysburg Times of 27 April 1918. The ad offered a Percheron stallion's stud services, not the horse. It said such horses had sold in Franklin County, Pennsylvania, for about $250. Other items put most prices at $200 to $500, with the best horses fetching thousands.

**New:** Part 1. The hit was an advertisement in the Gettysburg Times of 27 April 1918. It did not offer the horse for sale. It offered the stud services of a Percheron stallion, that is, the use of the stallion for breeding. The ad said that such horses had sold in Franklin County, Pennsylvania, for about $250. Other items put most prices at $200 to $500, with the best horses selling for thousands.

### APPLIED case25-720 (step 4) (forced)

**Old:** Part 1. Russell found no horse of 19 or 20 hands in the 1918 record, and reported that absence as a finding. A 17-hand horse is about 1.7 metres at the shoulder.

**New:** Part 1. Russell found no horse of 19 or 20 hands in the 1918 record, and he reported that absence as a finding. A 17-hand horse, the tallest he found, is about 1.7 metres at the shoulder, not 2 metres.

### APPLIED case25-721 (step 5) (forced)

**Old:** Part 2. Here too he converted the number into the unit the field used. A search for [horse racing distance] showed races are measured in furlongs of 660 feet. 5,800 feet is about 8.8 furlongs. [oldest racecourse] led to Wikipedia articles on Doncaster and Chester racecourses, both from the 1600s. Doncaster is 2 miles (16 furlongs). Chester is 1 mile 1 furlong (9 furlongs), the closer fit.

**New:** Part 2. Here too he converted the number into the unit used for horse racing. A search for [horse racing distance] showed that races are measured in furlongs, and one furlong is 660 feet. So 5,800 feet is about 8.8 furlongs. A search for [oldest racecourse] led to Wikipedia articles on the Doncaster and Chester racecourses, both from the 1600s. Doncaster is 2 miles (16 furlongs) long. Chester is 1 mile 1 furlong (9 furlongs) long, so it is the closer fit to 8.8 furlongs.

### APPLIED case25-722 (step 6)

**Old:** Part 3. He searched [horse gait "only one"] and read about Peruvian Paso and Tennessee Walking Horse gaits. The results drifted away from gaits. He then required the phrase "only one breed" within four words of "gait". This used a proximity operator, which is not confirmed to work now. Icelandic horse pages said it alone has the tölt gait.

**New:** Part 3. He searched [horse gait "only one"] and read about the gaits of the Peruvian Paso and the Tennessee Walking Horse. The later results were no longer about gaits. He then searched for pages where the phrase "only one breed" appears within four words of "gait". This used a proximity operator, a search command that asks for two terms within a set number of words of each other. It is not confirmed that this operator works now. Pages about the Icelandic horse said it is the only breed with the tölt gait.

### APPLIED case26-731 (step 1)

**Old:** Countries appear, disappear and change names on known dates. Russell searched [list of countries founded by date] and found several lists of countries with their start and end dates. The globe shows North and South Vietnam, unified in 1976. It shows "Muscat and Oman", renamed Oman in 1970. So the map is older than 1970.

**New:** Countries appear, disappear and change names on known dates, so the country names on a map can help date it. Russell searched [list of countries founded by date] and found several lists of countries with their start and end dates. The globe shows North and South Vietnam as separate countries, and they were unified in 1976. It shows "Muscat and Oman", which was renamed Oman in 1970. So the map is older than 1970.

### APPLIED case26-732 (step 2 (key step))

**Old:** Next to Muscat and Oman the globe shows "South Arabia". A name that existed only for a few years limits the date from both sides. A search for [South Arabia] led to the Wikipedia article on the Protectorate of South Arabia. The post says it existed from 1962 to 1967, was dissolved in November 1967 and then became part of Yemen. So, as Russell reasoned, the map was drawn before the end of 1967. Russell calls it an independent country, but the article's title calls it a protectorate.

**New:** Next to Muscat and Oman, the globe shows "South Arabia". A name that was used for only a few years limits the date from both sides, giving both an earliest and a latest date. A search for [South Arabia] led to the Wikipedia article on the Protectorate of South Arabia. The post says it existed from 1962 to 1967, was dissolved in November 1967 and then became part of Yemen. So, as Russell reasoned, the map was drawn before the end of 1967. Russell calls South Arabia an independent country, but the article's title calls it a protectorate.

### APPLIED case26-733 (step 3)

**Old:** He checked the other labels against this. The globe shows the Somali Republic, which existed from 1960 to 1969. It shows Kenya (1963) and Malawi (1964, formerly Nyasaland). It marks a tiny "FR SOM", French Somaliland, renamed the French Territory of the Afars and the Issas in 1967.

**New:** He checked the other labels on the globe against this date, and these labels fit. The globe shows the Somali Republic, which existed from 1960 to 1969. It shows Kenya (1963) and Malawi (1964, formerly Nyasaland). It marks a tiny "FR SOM", French Somaliland, which was renamed the French Territory of the Afars and the Issas in 1967.

### APPLIED case26-734 (step 4)

**Old:** Some labels did not fit. Equatorial Guinea, Mauritius and Swaziland became independent in 1968. The globe shows Equatorial Guinea as independent, but Mauritius and Swaziland as British. So the two limits conflict: a map showing Equatorial Guinea independent cannot be older than 1968, yet it still shows South Arabia, which ended in 1967. The newest change shown is the firmer limit. An old name can linger on a map; a change cannot appear before it happens. Russell put the date at about 1967, blamed the mismatch on production time and on makers hedging over new countries, and judged that a second source was needed.

**New:** Some labels did not fit. Equatorial Guinea, Mauritius and Swaziland became independent in 1968. The globe shows Equatorial Guinea as independent, but it shows Mauritius and Swaziland as British. So the two limits conflict. A map that shows Equatorial Guinea as independent cannot be older than 1968. Yet the same map still shows South Arabia, which ended in 1967. The newest change shown on a map is the firmer limit. An old name can stay on a map after it has changed, but a change cannot appear on a map before it happens. Russell put the date at about 1967. He blamed the mismatch on the time it takes to produce a globe, and on makers being cautious about showing new countries. He judged that a second source was needed.

### APPLIED case26-735 (step 5)

**Old:** He started again and searched [world globes publication dates]. The phrase "world globes" left out the many companies named Globe. On antiquemapsandglobes.com, a dealer's site run by Murray Hudson, he searched for a terrestrial table globe dated 1968 to 1969. That filter found the same globe, with the same code in its cartouche. The listing calls it a Rand McNally World Portrait Globe.

**New:** He started again and searched [world globes publication dates]. Using the phrase "world globes" kept out results about the many companies named Globe. Murray Hudson runs a dealer's site, antiquemapsandglobes.com. On that site, Russell searched for a terrestrial table globe, a globe of the Earth made to stand on a table, dated 1968 to 1969. That search found the same globe, with the same code in its cartouche. The listing calls it a Rand McNally World Portrait Globe.

### APPLIED case26-736 (step 6)

**Old:** A reader, David Mackinder, entered the cartouche code, 'A-110000-751 -2-2-5.4', in a catalogue of the Newberry Library in Chicago, as if it were a book number. The entry says the globe is dated "c.1964" by hand on an attached tag. Circa means about. Russell's comment was that 1964 is "circa" 1968, so he read the tag as too early.

**New:** A reader, David Mackinder, entered the cartouche code, 'A-110000-751 -2-2-5.4', in a catalogue of the Newberry Library in Chicago, as if it were a book number. The catalogue entry says the globe is dated "c.1964" by hand on an attached tag. "c." stands for circa, which means about. Russell's comment was that 1964 is "circa" 1968, so he read the date on the tag as too early.

### APPLIED case26-738 (The answer)

**Old:** The globe is a Rand McNally globe, which the dealer's listing calls a World Portrait Globe. The country labels put the map at about 1967, within a year or two, with conflicting limits of 1967 and 1968. The dealer match, found with a 1968 to 1969 filter, and Russell's comment on the tag point to about 1968. His lesson says the second sources fixed the exact date, but the post never states the year outright.

**New:** The globe is a Rand McNally globe, which the dealer's listing calls a World Portrait Globe. The country labels put the map at about 1967, within a year or two. The labels give two limits that conflict, 1967 and 1968. Two other things point to about 1968: the dealer's listing, found with a 1968 to 1969 filter, and Russell's comment that the date on the tag was too early. His lesson says the second sources fixed the exact date, but the post never states the year outright.

### APPLIED case27-743 (The question)

**Old:** perl.com is the website of the Perl programming language. In late January 2021 a member of the Perl community reported on Twitter that the domain had a new owner and pointed to a different server. Maciej Makowski, who writes the OSINTme blog about open-source investigation, looked into it. The task was to find out what had happened to the domain and when. Other researchers linked it to related domains before he did, and he says so.

**New:** perl.com is the website of the Perl programming language. In late January 2021 a member of the Perl community reported on Twitter that the domain had a new owner and pointed to a different server. Maciej Makowski, who writes the OSINTme blog about open-source investigation, looked into it. The task was to find out what had happened to the domain and when. Other researchers had linked perl.com to related domains before he did, and he says so in his post.

### APPLIED case27-746 (step 1)

**Old:** Makowski first considered the common innocent explanation: an owner forgets to renew, the domain lapses and someone else buys it. Microsoft and Foursquare have lost domains this way. He says this is not what happened to perl.com. The post does not show how he ruled it out, beyond the record of moves below.

**New:** Makowski first considered the common innocent explanation: an owner forgets to renew, the domain lapses and someone else buys it. Microsoft and Foursquare have lost domains this way. He says this is not what happened to perl.com. The post does not show how he ruled it out, beyond the record of registrar changes described in the next steps.

### APPLIED case27-747 (step 2 (key step))

**Old:** He checked the domain's registration and DNS history, not archived pages, because those records show who controls a domain even when its pages do not change. A registrar is the company through which a domain is registered. DNS turns a name into a server's address, and a domain's name servers hold those answers. History services keep dated snapshots of both. perl.com had been with Network Solutions. On 30 December 2020 it moved to Bizcn.com, a Chinese registrar. On 27 January 2021 it moved to Key-Systems GmbH in Germany, and its name servers changed to Afternic, a domain marketplace that he says belongs to GoDaddy. He calls these changes of ownership. Strictly they are changes of registrar; the registrant record shows the owner. He compared four history services, SecurityTrails, WhoIS Request, Complete DNS and Spyse, to fill gaps, without saying which showed which fact. These are 2021 tool notes.

**New:** He checked the domain's registration history and DNS history, not archived pages. These records show who controls a domain even when its pages do not change. A registrar is the company through which a domain is registered. DNS turns a domain name into a server's address, and a domain's name servers hold those answers. History services keep dated snapshots of both records. perl.com had been registered with Network Solutions. On 30 December 2020 it moved to Bizcn.com, a Chinese registrar. On 27 January 2021 it moved to Key-Systems GmbH in Germany. Its name servers then changed to those of Afternic, a domain marketplace that he says belongs to GoDaddy. Makowski calls these changes of ownership. Strictly, they are changes of registrar. The owner is shown in a different record, the registrant record. He compared four history services, SecurityTrails, WhoIS Request, Complete DNS and Spyse, to fill gaps in each, but he does not say which service showed which fact. These are 2021 tool notes.

### APPLIED case27-748 (step 3)

**Old:** The registrant record had changed too. The previous owner had been listed openly by name. The new owner was hidden, with a location he gives as Chisinau, Moldova, and says may not be accurate. From 28 January to 5 February 2021 the site showed a blank page. Meanwhile it was listed for sale on Afternic.

**New:** The registrant record, which names the owner, had changed too. The previous owner had been listed openly by name. The new owner was hidden. The record gave a location, Chisinau, Moldova, which Makowski says may not be accurate. From 28 January to 5 February 2021 the site showed a blank page. Meanwhile, the domain was listed for sale on Afternic.

### APPLIED case27-749 (step 4)

**Old:** The post names the seller's username and points to accounts with the same name on other sites, while saying they may be unrelated. The guide leaves them out. A shared username is not evidence, and repeating it could expose uninvolved people.

**New:** The post names the seller's username and points to accounts with the same name on other sites, while saying they may be unrelated. This guide leaves the username and the accounts out. A shared username is not evidence that the accounts belong to the same person, and repeating it could expose people who are not involved.

### APPLIED case27-750 (step 5)

**Old:** Domain Gang, a domain industry blog, had already linked perl.com to other stolen domains and suggested Chinese hackers took them to sell. The post adds no evidence for this. Makowski also checked the IP address perl.com used during the hijack. Three reputation services rated it badly, and other sites on that address had been linked to spam, malware and ransomware. He suggests something worse than resale was possible. The post does not say who runs the address. If many customers share it, as on a cloud server, its reputation says little about this domain.

**New:** Domain Gang, a domain industry blog, had already linked perl.com to other stolen domains. It suggested that Chinese hackers took them to sell. Makowski's post adds no evidence for this suggestion. Makowski also checked the IP address that perl.com used during the hijack. Three reputation services, which rate how trustworthy an address is, rated it badly. Other sites on the same address had been linked to spam, malware and ransomware. He suggests that something worse than resale was possible. The post does not say who runs the address. If many customers share an address, as on a cloud server, its reputation says little about this one domain.

### APPLIED case27-751 (The answer)

**Old:** perl.com was hijacked, not lost through a lapsed renewal. Its registrar changed without authorisation on 30 December 2020 and again on 27 January 2021, its name servers were pointed at a marketplace, and it was offered for sale. By the time of the post it was back with its legitimate owners. A GitHub issue by the person who first reported it, quoted in the post, says Verisign restored the DNS on 2 February but that some servers might still give old or blocked answers, which fits the blank page lasting to 5 February. The post does not say what the site showed between 30 December and 27 January. The post does not establish who did it or whether more than a resale was planned.

**New:** perl.com was hijacked; it was not lost through a lapsed renewal. Its registrar was changed without authorisation twice, on 30 December 2020 and again on 27 January 2021. Its name servers were pointed at a marketplace, and it was offered for sale. By the time of the post it was back with its legitimate owners. The person who first reported the hijack wrote an issue on GitHub, which the post quotes. The issue says Verisign restored the DNS on 2 February, but that some servers might still give old or blocked answers. That fits with the blank page lasting until 5 February. The post does not say what the site showed between 30 December and 27 January. The post does not establish who did it, or whether more than a resale was planned.

### APPLIED case28-867 (step 1)

**Old:** Russell searched [Palo Alto traffic camera] and [Palo Alto street camera]. A Palo Alto Online news story covered temporary cameras for counting bicycles. Its photos show a different, self-contained unit chained to a pole.

**New:** Russell searched [Palo Alto traffic camera] and [Palo Alto street camera]. A Palo Alto Online news story covered temporary cameras for counting bicycles. Its photos show a different kind of camera: a self-contained unit chained to a pole. So the story was not about the cameras on the streetlight poles.

### APPLIED case28-868 (step 2)

**Old:** He searched [Palo Alto streetlight camera]. PhotoEnforced.com, a crowdsourced list of red-light and speed cameras, showed only one camera, in East Palo Alto, a separate city. A blog article explained that red-light cameras have several lenses and a flash. These cameras did not.

**New:** He searched [Palo Alto streetlight camera]. PhotoEnforced.com, a crowdsourced list of red-light and speed cameras, showed only one camera, in East Palo Alto, which is a separate city. A blog article explained that red-light cameras have several lenses and a flash. The cameras on the poles did not, so they were probably not red-light cameras.

### APPLIED case28-869 (step 3)

**Old:** An image search for [traffic surveillance camera] found cameras like these. Russell then searched the local paper's site: [site:paloaltoonline.com traffic camera]. The `site:` operator limits results to one website. A forum page asked about the cameras. A reader comment there said Santa Clara County runs its own traffic cameras.

**New:** An image search for [traffic surveillance camera] found cameras that look like these. Russell then searched the local newspaper's website: [site:paloaltoonline.com traffic camera]. The `site:` operator limits results to one website. One result was a forum page where someone asked about the cameras. A reader comment there said that Santa Clara County runs its own traffic cameras.

### APPLIED case28-870 (step 4) (forced)

**Old:** He searched [site:www.sccgov.org traffic camera] and found the county's live map of traffic cameras. The map did not include the intersections he cared about. Street View showed that the county's cameras are square, not cylindrical.

**New:** He searched [site:www.sccgov.org traffic camera] and found the county's live map of traffic cameras. The map did not include the intersections he was interested in. Street View showed that the county's cameras are square, not cylindrical, so they were not the cameras he was looking for.

### APPLIED case28-871 (step 5 (key step))

**Old:** The county's cameras were a different kind, and several hours of searching had not found these ones. Russell stopped describing the object and went to the organization that runs it. A phone call to that office could say how the equipment was used. Its purchasing documents could say what the equipment can do. He looked up the City of Palo Alto traffic department's phone number and called. A staff member said the cameras watch for cars waiting at the light and trigger the signal change. The wire loops buried in the road are kept as a backup. Video is stored in the curbside box and not sent anywhere.

**New:** The county's cameras were a different kind, and several hours of searching had not found the cylindrical cameras. So Russell stopped describing the object and went to the organization that runs it. Such an organization can tell you two things. A phone call to the office could say how the equipment was used. The office's purchasing documents could say what the equipment can do. He looked up the phone number of the City of Palo Alto traffic department and called. A staff member said the cameras watch for cars waiting at the light and trigger the change of signal. The wire loops buried in the road are kept as a backup. Video is stored in the box at the curbside and is not sent anywhere.

### APPLIED case28-872 (step 6)

**Old:** A reader found a 2011 city request for quotation, a document asking suppliers to bid. It names the camera model and requires video streaming over a network connection. The request uses the term "video detection". Russell then searched [site:cityofpaloalto.org "video detection"] and found a $79,000 contract awarded to the maker, Iteris, on June 1, 2011.

**New:** A reader found a 2011 request for quotation from the city, a document that asks suppliers to bid. It names the camera model and requires the cameras to stream video over a network connection. The request uses the term "video detection". Russell then searched [site:cityofpaloalto.org "video detection"] and found a $79,000 contract awarded to the maker, Iteris, on June 1, 2011.

### APPLIED case28-873 (The answer) (forced)

**Old:** The cameras detect waiting vehicles and change the traffic lights. The City of Palo Alto traffic department runs them. The post shows no ownership record. The post does not say who physically installed them. The 2011 contract went to Iteris, but the cameras predate it, so it may not cover these units. The city says images stay in the curbside box. The camera system in the 2011 request can stream video for remote monitoring.

**New:** The cameras detect waiting vehicles and change the traffic lights. The City of Palo Alto traffic department runs them. The post shows no ownership record. The post does not say who physically installed them. The 2011 contract went to Iteris, but the cameras were in place before 2011, so the contract may not cover these units. The city says images stay in the curbside box. But the camera system in the 2011 request can stream video for remote monitoring.

### APPLIED case29-881 (step 1 (key step))

**Old:** Russell searched the numbers on the fence sign, not a description of the antenna. He searched [tower registration 1016438] and [tower registration 1016439]. Both led to a page on the Antenna Structure Registration (ASR) program of the FCC, the US Federal Communications Commission. The numbers are registration numbers in this federal record of structures that could endanger aircraft. It tracks possible flight hazards, usually structures over 200 feet tall or near an airport's flight path. This worked because that record names the owner, which led to everything else.

**New:** Russell searched the numbers on the fence sign, not a description of the antenna. He searched [tower registration 1016438] and [tower registration 1016439]. Both searches led to a page on the Antenna Structure Registration (ASR) program of the FCC, the US Federal Communications Commission. The FCC keeps this federal record of structures that could endanger aircraft. These are usually structures over 200 feet tall or near an airport's flight path. The numbers on the sign are the antenna's registration numbers in that record. This search worked because the record names the owner of each structure, and the owner's name led to everything else.

### APPLIED case29-882 (step 2)

**Old:** With "Measure distance" in Google Maps, he found the antenna is 7.9 miles (12.7 km) from the SFO runway, almost on the final approach path. That is why it is registered.

**New:** Using the "Measure distance" tool in Google Maps, he found that the antenna is 7.9 miles (12.7 km) from the SFO runway. It is almost on the final approach path, the path planes follow as they come in to land. Being so close to that path is why the antenna is registered.

### APPLIED case29-883 (step 3)

**Old:** The second search result was the FCC's ASR database search. Looking up the numbers showed the owner as Susquehanna Radio Corp. Clicking the registration number opened the full record, with owner and contact details.

**New:** The second result of his search was the search page of the FCC's ASR database. Looking up the numbers there showed the owner as Susquehanna Radio Corp. Clicking the registration number opened the full record, with owner and contact details.

### APPLIED case29-884 (step 4)

**Old:** A reader searched [Susquehanna radio corp antenna San Francisco airport] and found a write-up about the site on fybush.com. The tower is an AM radio mast radiator, where the mast itself is the antenna. The hexagonal frame is a "top hat" that makes the mast electrically taller.

**New:** A reader searched [Susquehanna radio corp antenna San Francisco airport] and found a write-up about the site on fybush.com. The tower is an AM radio mast radiator, which means the mast itself is the antenna. The hexagonal frame is a "top hat". It makes the mast act electrically as if it were taller.

### APPLIED case29-885 (step 5)

**Old:** Russell then searched [hexagon AM radio transmitting antenna]. Top hats can also be square. A Wikimedia Commons category shows many masts with top hats. On AM antennas, a top hat lets a shorter mast radiate more power. Zooming in on Google Maps showed the red letters read "HAZ", which the FCC requires.

**New:** Russell then searched [hexagon AM radio transmitting antenna] and learned that top hats can also be square. A Wikimedia Commons category shows many masts with top hats. On AM antennas, a top hat lets a shorter mast radiate more power. Zooming in on Google Maps showed that the red letters on the ground read "HAZ". The FCC requires this marking.

### APPLIED case29-886 (step 6)

**Old:** Russell then tied the tower to radio station KNBR, once KNBC, on 680 AM. The post calls the link obvious and does not say which source showed it. He searched [Susquehanna Radio Corporation]. The company is defunct and was taken over by Cumulus. The ASR record still named Susquehanna as owner, but its contact details named Cumulus.

**New:** Russell then linked the tower to the radio station KNBR on 680 AM, which was once called KNBC. The post calls the link obvious and does not say which source showed it. He searched [Susquehanna Radio Corporation] and learned that the company no longer exists and was taken over by Cumulus. The ASR record still named Susquehanna as the owner, but its contact details named Cumulus.

### APPLIED case29-888 (The answer)

**Old:** The antenna is KNBR 680 AM's 50,000-watt transmitter near Belmont, California. For decades KNBR was NBC's West Coast flagship. The top hat lets a mast kept short near the airport send a stronger signal. As of 2017, Cumulus Media owns the station, which has aired CBS Sports Radio since 2013.

**New:** The antenna is KNBR 680 AM's 50,000-watt transmitter near Belmont, California. For decades KNBR was NBC's West Coast flagship. The mast is near the airport, so it is kept short, and the top hat lets it send a stronger signal. As of 2017, Cumulus Media owns the station, which has aired CBS Sports Radio since 2013.

### APPLIED case30-896 (step 1)

**Old:** Russell investigated the publisher before the claim. Before reading the article, he looked at the site around it. He first noticed that the site looked more polished than most US government sites. Its other headlines, about the agency's office furniture costs and an employee caught with pot, read like criticism of the agency. This did not fit an official agency site.

**New:** Russell investigated the publisher before the claim. Before reading the article, he looked at the site around it. He first noticed that the site looked more polished than most US government sites. Its other headlines, about the agency's office furniture costs and an employee caught with pot, read like criticism of the agency. An official agency site would not be expected to criticise its own agency, so these headlines did not fit.

### APPLIED case30-898 (step 3)

**Old:** He read how the site describes itself. Its top-level page said openly that EPA Facts is a project of the Environmental Policy Alliance, set up to highlight the costs of the agency's rules. The group shares the agency's initials and has a similar logo. The site ranked highly for [facts about the EPA], so people seeking basic facts would land on it.

**New:** He read how the site describes itself. Its top-level page said openly that EPA Facts is a project of the Environmental Policy Alliance, set up to highlight the costs of the agency's rules. The group's name has the same initials as the agency, and its logo is similar. The site ranked highly in results for [facts about the EPA], so people looking for basic facts about the agency would land on it.

### APPLIED case30-899 (step 4)

**Old:** He searched the group's full name: [Environmental Policy Alliance]. Articles from the Huffington Post, Food and Water Watch, an architecture magazine and the SourceWatch website described it as a front group for Berman and Company. This is a Washington, D.C. public relations firm run by Rick Berman. Several articles called the site astroturf, which means hiding the real sponsor to look like grassroots opinion.

**New:** He searched the group's full name: [Environmental Policy Alliance]. Articles from the Huffington Post, Food and Water Watch, an architecture magazine and the SourceWatch website described it as a front group for Berman and Company. A front group is a group that appears independent but works for someone else. Berman and Company is a Washington, D.C. public relations firm run by Rick Berman. Several articles called the site astroturf. Astroturf means hiding the real sponsor so that a campaign looks like grassroots opinion, the opinion of ordinary people.

### APPLIED case30-900 (step 5 (key step))

**Old:** He checked the connection to the firm himself. He compared the site's postal address with the address of the organization that outside reporting said was behind it. The firm's own "About us" page gives its address as 1090 Vermont Avenue NW, Suite 800, Washington, DC 20005. The footer at the bottom of the EPA Facts site gives the same street address and the same suite number for the Environmental Policy Alliance. A shared office address is strong evidence that the two are linked.

**New:** He then checked the connection to the firm himself. He compared the site's postal address with the address of the organization that outside reporting said was behind it. The firm's own "About us" page gives its address as 1090 Vermont Avenue NW, Suite 800, Washington, DC 20005. The footer at the bottom of the EPA Facts site gives the same street address and the same suite number for the Environmental Policy Alliance. A shared office address is strong evidence that the two organizations are linked.

### APPLIED case30-901 (The answer)

**Old:** The site is not the EPA. It is run by the Environmental Policy Alliance, which shares its office with the public relations firm Berman and Company and is described by several outside sources as that firm's front group. Its agenda against the agency is open, so its claims need a hard look. The post does not check whether the farmer lawsuit itself happened.

**New:** The site is not the EPA. It is run by the Environmental Policy Alliance. This group shares its office with the public relations firm Berman and Company, and several outside sources describe it as that firm's front group. The site is open about its campaign against the agency, so its claims need careful checking. The post does not check whether the farmer lawsuit itself happened.

### APPLIED case31-906 (The question)

**Old:** A space probe was due to reach the comet 67P/Churyumov-Gerasimenko in November 2014 and send down a small lander. Its gravity is too weak to hold the lander, so the lander must anchor itself. The challenge had four parts. (1) What are the probe and the lander called? (2) The anchoring device was built in the EU. Who built it, and what is it called? (3) How could you contact the team that built it? (4) The device has a built-in instrument that measures g-force. What is the most it can measure?

**New:** A space probe was due to reach the comet 67P/Churyumov-Gerasimenko in November 2014 and send down a small lander. The comet's gravity is too weak to hold the lander, so the lander must anchor itself. The challenge had four parts. (1) What are the probe and the lander called? (2) The anchoring device was built in the EU. Who built it, and what is it called? (3) How could you contact the team that built it? (4) The device has a built-in instrument that measures g-force. What is the most it can measure?

### APPLIED case31-907 (The obvious approach)

**Old:** The obvious approach is to search for the mission and "anchor" and take the team that the space agency's page names. Russell ran that search. The team it named, in Berlin, makes sensors on the anchor, not the anchor.

**New:** The obvious approach is to search for the mission and "anchor", and to accept the team that the space agency's page names. Russell ran that search. The team it named, in Berlin, makes sensors on the anchor, not the anchor itself.

### APPLIED case31-910 (step 2)

**Old:** Part 2. He searched [Rosetta anchor]. It led to ESA's press release page on the lander, and from there to a page on MUPUS (Multi-Purpose Sensors for Surface and Subsurface Science). Its principal investigator is Tilman Spohn at DLR, the German Aerospace Center, in Berlin. Read closely, MUPUS is a sensor package on the anchor.

**New:** Part 2. He searched [Rosetta anchor]. It led to ESA's press release page on the lander, and from there to a page on MUPUS (Multi-Purpose Sensors for Surface and Subsurface Science). Its principal investigator, the scientist who leads it, is Tilman Spohn at DLR, the German Aerospace Center, in Berlin. A close reading shows that MUPUS is a package of sensors on the anchor, not the anchor itself.

### APPLIED case31-913 (step 5 (key step))

**Old:** Part 2. After a couple of other queries, [Philae Kömle harpoon] worked. It paired a rare surname from the team with the agency's own word for the device. The search found the Philae Lander Fact Sheet, a DLR document that lists who did what, and where. It says IWF designed and performance-tested the anchor, and MPE Garching, a Max Planck institute near Munich, built the hardware. IWF chose the sensors and gave their model numbers. The anchor's accelerometer, labelled ANC-M, is an ENDEVCO 2255B-1. With special conditioning of its signal it can measure up to 12,000 g.

**New:** Part 2. After a couple of other queries, the query [Philae Kömle harpoon] worked. It combined a rare surname from the team with the agency's own word for the device. The search found the Philae Lander Fact Sheet, a DLR document that lists who did what, and where. The fact sheet says IWF designed and performance-tested the anchor, and MPE Garching, a Max Planck institute near Munich, built the hardware. IWF chose the sensors and gave their model numbers. The anchor's accelerometer, labelled ANC-M, is an ENDEVCO 2255B-1. With special conditioning of its signal, it can measure up to 12,000 g.

### APPLIED case31-914 (step 6)

**Old:** Part 4. Every part has a datasheet from its maker, so he searched [ENDEVCO 2255B-1 datasheet]. It found the maker's datasheet on an archive site. Russell read it as showing that the Austrians' signal conditioning got slightly better performance than the maker rates. The post does not quote the datasheet's figure.

**New:** Part 4. Every part has a datasheet from its maker, a document that gives the part's specifications. So he searched [ENDEVCO 2255B-1 datasheet]. It found the maker's datasheet on an archive site. Russell read it as showing that the Austrians' signal conditioning got slightly better performance than the maker rates. The post does not quote the datasheet's figure.

### APPLIED case31-915 (The answer)

**Old:** Part 1: the probe is Rosetta and the lander is Philae. Part 2: no company built the anchor. IWF in Graz, Austria, designed and tested it, and MPE Garching built the hardware. Russell calls it the harpoon and says it is also called the PEN, short for penetrator. But the PEN he describes is a 35 cm rod hammered into the ground about 1.5 m from the lander, which does not sound like the anchor, so the post does not settle the name. Part 3: Russell names Günter Kargl and Norbert I. Kömle at IWF. He says their work contact details are easy to find from there, and leaves that to readers. Part 4: up to 12,000 g, with special conditioning of the signal.

**New:** Part 1: the probe is Rosetta and the lander is Philae. Part 2: no company built the anchor. IWF in Graz, Austria, designed and tested it, and MPE Garching built the hardware. Russell calls the anchor the harpoon, and says it is also called the PEN, short for penetrator. But the PEN he describes is a 35 cm rod hammered into the ground about 1.5 m from the lander. That does not sound like the anchor, so the post does not settle the name. Part 3: Russell names Günter Kargl and Norbert I. Kömle at IWF. He says their work contact details are easy to find from there, and leaves that to readers. Part 4: up to 12,000 g, with special conditioning of the signal.

### APPLIED case32-921 (The obvious approach)

**Old:** The obvious approach is to read the message and judge it. Makowski did this first, and it settles whether the message is genuine. The sender's number had the +1 country code, so it was a US number. The link used a free URL shortener, which hides where a link goes, and the phone's preview showed part of an address that was not ros.ie. But reading the message does not show who sent it or whether other copies of the site exist.

**New:** The obvious approach is to read the message and judge it. Makowski did this first, and reading it was enough to settle whether the message was genuine. The sender's number had the +1 country code, so it was a US number. The link used a free URL shortener, a service that hides where a link goes. The phone's preview showed part of the address, and it was not ros.ie. But reading the message does not show who sent it, or whether other copies of the site exist.

### APPLIED case32-924 (step 2)

**Old:** He searched the phone number in Google, as an exact phrase in several formats, and on more than a dozen reverse phone lookup sites. Most found nothing. Two gave a detail that pointed to Twilio, a company that sells virtual phone numbers. Twilio's own lookup, which needs an account and costs a cent or less per lookup, added nothing. He notes that police could get the account holder's details from Twilio with a court order. A researcher cannot.

**New:** He searched the phone number in Google as an exact phrase, written in several formats. He also searched it on more than a dozen reverse phone lookup sites. Most found nothing. Two gave a detail that pointed to Twilio, a company that sells virtual phone numbers. Twilio's own lookup needs an account and costs a cent or less per lookup, and it added nothing. He notes that police could get the account holder's details from Twilio with a court order, but a researcher cannot.

### APPLIED case32-925 (step 3)

**Old:** He expanded the short link without opening it. Many shorteners show the destination if you add "+" to the end of the short link, and services such as wheregoes.com list each address a link passes through. These are 2020 methods, so check them before use. The shortener, Rebrandly, publishes click statistics for each link.

**New:** He found where the short link led without opening it. Many shorteners show the destination if you add "+" to the end of the short link. Services such as wheregoes.com list each address a link passes through. These are 2020 methods, so check that they still work before you use them. The shortener used here, Rebrandly, publishes click statistics for each link.

### APPLIED case32-926 (step 4)

**Old:** In the virtual machine he opened the real address. It was a single copy of the ROS login page, hosted on Microsoft's Azure cloud. He says its only function was to collect login details typed into it, but the post does not say how he established this. The guide does not recommend entering data into such pages.

**New:** In the virtual machine, he opened the real address. It was a single copy of the ROS login page, hosted on Microsoft's Azure cloud. He says its only function was to collect login details typed into it, but the post does not say how he established this. The guide does not recommend entering data into such pages.

### APPLIED case32-927 (step 5 (key step)) (forced)

**Old:** He scanned the address with urlscan.io, a free service that loads a page and records its IP address, the files it loads and how it looks. urlscan listed 5 structurally similar pages on other IP addresses, meaning pages built in much the same way. It compares how pages are built, not their addresses, so it found copies that the link alone could not lead to. He reads it as the scammers cloning the site at least 4 more times on separate Azure servers. The post does not reconcile the two numbers. Similar structure shows a shared template. On its own it does not prove a shared operator.

**New:** He scanned the address with urlscan.io, a free service that loads a page and records its IP address, the files it loads and how it looks. urlscan listed 5 structurally similar pages on other IP addresses, meaning pages built in much the same way. urlscan compares how pages are built, not their addresses, so it found copies that the link alone could not lead to. Makowski reads this as the scammers having cloned the site at least 4 more times on separate Azure servers. The post does not explain why urlscan listed 5 pages but he counts at least 4 copies. Similar structure shows that pages share a template. On its own, it does not prove that the same people run them.

### APPLIED case32-929 (The answer)

**Old:** The message was a scam. It was sent from a number that lookups tied to Twilio, a virtual number provider, and its link led to a fake ROS login page on Microsoft Azure, one of several look-alike pages that urlscan found. The sender stayed unknown, because only the provider could link the number to an account. Makowski reports that all the sites were taken down after he reported them, and that Google Safe Browsing then flagged the links as malicious. The post shows the order of events but no reply from Microsoft, so it does not show that his report caused the takedown.

**New:** The message was a scam. Lookups tied the sender's number to Twilio, a virtual number provider. The link led to a fake ROS login page on Microsoft Azure. This page was one of several look-alike pages that urlscan found. The sender stayed unknown, because only the provider could link the number to an account. Makowski reports that all the sites were taken down after he reported them, and that Google Safe Browsing then flagged the links as malicious. The post shows the order of events but no reply from Microsoft. So it does not show that his report caused the takedown.

### APPLIED case32-930 (The lesson)

**Old:** When you find one scam site, look for its copies before you report it. Services that compare page structure, and lookups of who owns the hosting IP address, turn one site into a set and show which company can take them down. Report the whole set to that company's abuse contact. Who is behind a phone number or account is often known only to the provider, which usually tells only law enforcement.

**New:** When you find one scam site, look for its copies before you report it. Two kinds of lookup help. Services that compare page structure find other copies of the site. A lookup of who owns the hosting IP address shows which company can take the sites down. Report the whole set of sites to that company's abuse contact. Who is behind a phone number or account is often known only to the provider, and the provider usually tells only law enforcement.

### APPLIED case33-1009 (The obvious approach)

**Old:** The obvious approach is to type the question and take the answer shown above the results. On Google, two phrasings gave two totals. One, about 2.63 million, came from a health-news site, Medical News Today, using 2014 figures from the CDC, the US public health agency. The other, 2.47 million, came from a Quora post using 2008 United Nations figures. Both are second-hand, for different years.

**New:** The obvious approach is to type the question and take the answer shown above the results. On Google, two phrasings gave two totals. One, about 2.63 million, came from a health-news site, Medical News Today, using 2014 figures from the CDC, the US public health agency. The other, 2.47 million, came from a Quora post using 2008 United Nations figures. Both answers are second-hand, and they are for different years.

### APPLIED case33-1011 (step 1)

**Old:** Part 1. Russell traced the two answers. The news site's link to the CDC was broken. The query [CDC 2014 data deaths] found the CDC report. This National Vital Statistics Report gives 2,626,418 deaths in 2014, the same number as the first answer. The second answer, 2,473,018, was the UN figure for 2008.

**New:** Part 1. Russell traced each of the two answers to its source. The news site's link to the CDC was broken, so he searched [CDC 2014 data deaths] and found the CDC report. This report, a National Vital Statistics Report, gives 2,626,418 deaths in 2014, the same number as the first answer. The second answer, 2,473,018, was the UN figure for 2008.

### APPLIED case33-1012 (step 2)

**Old:** Part 1. The Quora link led to a UN report updated in October 2017. Its US line gives 2,712,630 deaths in 2015, so 2008 was not the latest data. The two answers were for different years.

**New:** Part 1. The Quora post's link led to a UN report updated in October 2017. Its line for the US gives 2,712,630 deaths in 2015, so the 2008 figure was not the latest data. The two answers were for different years.

### APPLIED case33-1013 (step 3 (key step))

**Old:** Part 1. For a CDC figure for 2015, he used the fact that yearly reports are often written from a template, so only the year and the numbers change. He read the exact wording of the 2014 report and took a sentence from it: in 2014 a total of 2,626,418 resident deaths were registered. He searched that sentence as an exact phrase, with the year changed and the number left open: ["In 2015, a total of * resident deaths"]. The quotes asked for the exact phrase. In 2017 the asterisk acted as a wildcard for the missing number. This guide has not confirmed that it still does.

**New:** Part 1. Next he wanted a CDC figure for 2015. Yearly reports are often written from a template, so only the year and the numbers change from one report to the next. He read the exact wording of the 2014 report and took one sentence from it: in 2014 a total of 2,626,418 resident deaths were registered. He searched that sentence as an exact phrase, with the year changed and the number left open: ["In 2015, a total of * resident deaths"]. The quotation marks asked for the exact phrase. In 2017 the asterisk acted as a wildcard, standing for the missing number. This guide has not confirmed that it still does.

### APPLIED case33-1014 (step 4)

**Old:** Sources and trust. The 2015 report that this search found gives 2,712,630 deaths, exactly the UN figure. The 2014 and earlier figures matched too. A footnote showed the UN gets US figures from the National Center for Health Statistics, which is part of the CDC. So the two sources are one.

**New:** Sources and trust. The 2015 report that this search found gives 2,712,630 deaths, exactly the same as the UN figure. The 2014 and earlier figures also matched. A footnote showed that the UN gets its US figures from the National Center for Health Statistics, which is part of the CDC. So the two sources are really one source.

### APPLIED case33-1016 (step 6)

**Old:** Part 2. A 2017 CDC health report, with 2015 data, gives each cause as a share of deaths. The post does not say how he found it. He found a chart with [site:cdc.gov causes of death by age]. The `site:` operator limits results to one website. The chart showed that before age 44 accidents lead. So the overall ranking hides large differences by age.

**New:** Part 2. A 2017 CDC health report, with 2015 data, gives each cause as a share of deaths. The post does not say how he found it. He also found a chart with [site:cdc.gov causes of death by age]. The `site:` operator limits results to one website. The chart showed that before age 44, accidents are the leading cause of death. So the overall ranking hides large differences between age groups.

### APPLIED case33-1018 (The lesson)

**Old:** Before treating two sources as confirmation, find where each got its figure. Exact matches often share one origin. To find a recurring report's next edition, search one of its sentences with the changing part left open.

**New:** Before treating two sources as confirmation, find where each got its figure. When two figures match exactly, they often come from the same original source. To find the next edition of a report that comes out regularly, search one of its sentences with the changing part left open.

### APPLIED case34-1023 (The obvious approach)

**Old:** The obvious approach is to search a plain description of the steel, then search the history of the place under the first names you find. The description explains what the steel is but not why it matters. History searches under the first place names you find return dull local material.

**New:** The obvious approach is to search a plain description of the steel, and then search the history of the place under the first names you find for it. The description search explains what the steel is, but not why it matters. History searches under the first place names you find return dull local material.

### APPLIED case34-1025 (step 1)

**Old:** Russell entered the latitude and longitude from his comment in Google Maps. The pin landed next to a label reading "Steel beam". Zooming out showed nearby names, Coal Oil Point, Devereux Lagoon and Ellwood Mesa, and two large oil tanks. These suggested past oil production.

**New:** Russell entered the latitude and longitude from his comment in Google Maps. The pin landed next to a label reading "Steel beam". Zooming out showed nearby names, Coal Oil Point, Devereux Lagoon and Ellwood Mesa, and two large oil tanks. These names and tanks suggested that oil had been produced there in the past.

### APPLIED case34-1026 (step 2)

**Old:** He searched [steel beam beach Goleta]. A City of Goleta beach cleanup report says oil operations on the "Ellwood coastline" were never properly removed. It lists leftover H piles and H beams (steel posts with an H-shaped cross-section) and shows the same beam on page 55. A page on Goleta History, a local history website, adds other names: Haskell's Beach and Coal Oil Point Beach.

**New:** He searched [steel beam beach Goleta]. A City of Goleta beach cleanup report says oil operations on the "Ellwood coastline" were never properly removed. It lists leftover H piles and H beams (steel posts with an H-shaped cross-section), and page 55 shows the same beam. A page on Goleta History, a local history website, adds other names for the beach: Haskell's Beach and Coal Oil Point Beach.

### APPLIED case34-1027 (step 3 (key step))

**Old:** This explained the steel but gave no story. The same beach has several names, and each name leads to a different part of its history. Russell had collected the names from the map and from local documents. He searched the history of each name, not just the first. He searched [history Coal Oil Point] and [history Haskell's beach], which returned quiet local history. He then tried the city report's name: [history Ellwood beach]. The results included headlines about an "Attack on Ellwood".

**New:** The city report explained the steel but gave no story behind it. The same beach has several names, and each name leads to a different part of its history. Russell had collected the names from the map and from local documents. He searched the history under each name, not just the first. [history Coal Oil Point] and [history Haskell's beach] returned quiet local history. He then tried the name used in the city report: [history Ellwood beach]. The results included headlines about an "Attack on Ellwood".

### APPLIED case34-1028 (step 4)

**Old:** He opened several different accounts at once. The Goleta History page on the attack and a Wikipedia article agree. On 23 February 1942 the Japanese submarine I-17 surfaced at sunset and fired about 17 shells at the Ellwood oil field. A derrick and a pump house were destroyed.

**New:** He opened several different accounts of the attack and compared them. The Goleta History page on the attack and a Wikipedia article agree on what happened. On 23 February 1942 the Japanese submarine I-17 surfaced at sunset and fired about 17 shells at the Ellwood oil field. A derrick and a pump house were destroyed.

### APPLIED case34-1030 (step 6)

**Old:** Reading further, he found that the shelling helped set off the Battle of Los Angeles the next night. Anti-aircraft guns fired 1,440 rounds at no real enemy. A 1983 Air Force history blamed a lost weather balloon. Five civilians died as an indirect result.

**New:** Reading further, he found that the shelling helped set off the Battle of Los Angeles the next night. In that event, anti-aircraft guns fired 1,440 rounds, but there was no real enemy. A 1983 Air Force history blamed a lost weather balloon. Five civilians died as an indirect result.

### APPLIED case35-1039 (step 1)

**Old:** Part 1. Russell ran a reverse image search on the tower photo, from a right-click on the image. It named Harkness Tower at Yale University, New Haven, Connecticut. A project page from WJE, an engineering firm, says it was built in 1917 to 1921, modelled on St Botolph's Church in Boston, England.

**New:** Part 1. Russell right-clicked the tower photo and ran a reverse image search on it. The search named Harkness Tower at Yale University, New Haven, Connecticut. A project page from WJE, an engineering firm, says the tower was built in 1917 to 1921, modelled on St Botolph's Church in Boston, England.

### APPLIED case35-1041 (step 3)

**Old:** Part 2, the reason. Russell summarised the history from these sources and a Wikipedia article on collegiate Gothic, without saying which gave each date. The style reached American colleges in 1829 at Kenyon College. Bryn Mawr's Pembroke Hall, from 1894, started a wave that reached Princeton and Yale. The aim was to look as old as Oxford and Cambridge.

**New:** Part 2, the reason. Russell summarised the history from these sources and a Wikipedia article on collegiate Gothic, without saying which source gave each date. The style reached American colleges in 1829 at Kenyon College. Bryn Mawr's Pembroke Hall, from 1894, started a period of building in this style that reached Princeton and Yale. The aim was to look as old as Oxford and Cambridge.

### APPLIED case35-1042 (step 4 (key step)) (forced)

**Old:** Part 3. Russell looked for pages where the two town names appear within a few words of each other. A real connection between two places is usually stated in a single sentence, while a travel or job page mentions each place on its own. So such pages are more likely to state a link than pages that only list both places. He ran a proximity search, which asks for two terms within a set number of words: [New Haven CT AROUND(3) "San Jose"]. AROUND is an undocumented Google operator, and its current behaviour is unconfirmed. A reader had suggested almost the same search. Many results were still travel offers, lawyers and jobs. He skimmed past them, reading the result summaries, or snippets, for a story.

**New:** Part 3. Russell looked for pages where the two town names appear within a few words of each other. A real connection between two places is usually stated in a single sentence, while a travel or job page mentions each place separately. So pages where the names are close together are more likely to state a link than pages that only list both places. He ran a proximity search, which asks for two terms within a set number of words of each other: [New Haven CT AROUND(3) "San Jose"]. AROUND is an undocumented Google operator, and how it behaves now is not confirmed. A reader had suggested almost the same search. Many results were still travel offers, lawyers and jobs. He skimmed past them, reading the result summaries, or snippets, to find one that told a story.

### APPLIED case35-1043 (step 5)

**Old:** Part 3. One snippet named Sarah Winchester, heir to the Winchester rifle fortune. The article says she moved from New Haven to San José in 1885 and bought a 45-acre ranch. She remodelled its farmhouse room by room for years. She died there in 1922 and was later reburied in New Haven.

**New:** Part 3. One snippet named Sarah Winchester, heir to the Winchester rifle fortune. The article it came from says she moved from New Haven to San José in 1885 and bought a 45-acre ranch. She remodelled its farmhouse room by room for years. She died there in 1922 and was later reburied in New Haven.

### APPLIED case36-1115 (The obvious approach)

**Old:** The obvious approach is to ask an AI chat search tool and accept its answer with footnotes. Russell did not start this way. A friend tried it after he had searched. Its answer sounded confident and came with footnotes. But the answer alone does not show whether those footnotes are good evidence, so it cannot be trusted without checking them. What worked was opening each footnote and asking who wrote it, and whether it is independent of the question.

**New:** The obvious approach is to ask an AI chat search tool and accept its answer and footnotes. Russell did not start this way. A friend tried it after Russell had searched. The tool's answer sounded confident and came with footnotes. But the answer alone does not show whether those footnotes are good evidence, so it cannot be trusted without checking them. What worked was opening each footnote and asking who wrote it, and whether it is independent of the question.

### APPLIED case36-1118 (step 2 (key step))

**Old:** Part 1. Russell built the support himself. Reading further results, he learned that Rome's marble-burning district was called the Calcarium. A term this specialised is used mostly by experts, so it finds pages written by experts. He searched [burn marble calcarium]. It found a PDF on how ancient monuments supplied material for the new St. Peter's Basilica.

**New:** Part 1. Russell then looked for more support for the claim himself. Reading further results, he learned that Rome's marble-burning district was called the Calcarium. A term this specialised is used mostly by experts, so searching for it finds pages written by experts. He searched [burn marble calcarium]. It found a PDF on how ancient monuments supplied material for the new St. Peter's Basilica.

### APPLIED case36-1120 (step 4)

**Old:** Part 1. Fritsch agrees with Deprez. Burning statues was easier than quarrying distant limestone, and lime was worth more. Checking each author shows which sources carry weight. Russell checked Fritsch, who has published many papers on Roman antiquities. In an update four days after the post, a reader corrected the citation. The PDF is a 2017 article by Fritsch, and the 2018 book is a separate work on the same topic.

**New:** Part 1. Fritsch agrees with Deprez that burning statues was easier than quarrying limestone far away, and that lime was worth more. Checking who each author is shows which sources deserve trust. Russell checked Fritsch, who has published many papers on Roman antiquities. In an update four days after the post, a reader corrected the citation. The PDF is a 2017 article by Fritsch, and the 2018 book is a separate work on the same topic.

### APPLIED case36-1121 (step 5)

**Old:** Part 1. A friend then sent him an answer from an AI chat search tool built on GPT-4. It said yes, with three footnotes. Russell could now grade the footnotes against the support he had built. The first was a Reddit answer by an author of unknown background. The second was the Deprez article. The third was a copy of Russell's own challenge post on another site. So the tool cited the question itself as evidence.

**New:** Part 1. A friend then sent him an answer from an AI chat search tool built on GPT-4. It said yes, with three footnotes. Russell could now judge the footnotes by comparing them with the sources he had found himself. The first was a Reddit answer by an author of unknown background. The second was the Deprez article. The third was a copy of Russell's own challenge post on another site. So the tool cited the question itself as evidence.

### APPLIED case36-1122 (step 6)

**Old:** Part 2. Russell searched [uses for mummies] and found an Encyclopaedia Britannica list. He checked the claim that cat mummies were sold as fertiliser. Punch magazine satirised the trade in 1890.

**New:** Part 2. Russell searched [uses for mummies] and found an Encyclopaedia Britannica list. He checked the claim that cat mummies were sold as fertiliser. The magazine Punch made fun of this trade in 1890.
