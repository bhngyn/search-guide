=== CASE | People, organizations & specialized collections
- **Case: Whose money bought the Manhattan penthouse?** ([OSINT – Diving into an 'Ocean' of Information, Exposing the Invisible, 2021](https://kit.exposingtheinvisible.org/en/osint-ocean.html))
- *The question:* In October 2019 The Wall Street Journal called a $240 million unit at 220 Central Park South in New York the most expensive home in the United States. Its owner was a company, NYCP LLC. Who was behind the company?
- *The obvious approach:* The obvious approach is to look the company up in company registers. The Kit's author tried this. The New York State company register returned nothing for NYCP LLC. OpenCorporates, a large open database of companies, returned too many companies with similar names to be useful.
- *How the search went:*
  1. The author searched New York City's Department of Finance property records by party name, for NYCP LLC. The results listed a purchase on 23 January 2019 of Block 1030, Lot 1026 in Manhattan, for $239,958,220.
  2. The author opened the deed. It showed that unit 50 was sold by one company, VNO 225 West 58th Street LLC, to another, NYCP LLC.
  3. **Key step:** The author read the whole deed, not only its first page. Page five said that the sole member of NYCP LLC was another company, K.P. Holdings LLC. It also named a person who signed for that company as its authorised signatory.
  4. The state register had no record of K.P. Holdings either. Searching OpenCorporates for the signatory's name did not help.
  5. A web search for the signatory found a public LinkedIn profile. It said she had worked for several years in the office of the chief executive of Citadel LLC, a hedge fund. A further search showed that Kenneth C. Griffin has been Citadel's chief executive since he founded it in 1990.
- *The answer:* The Kit calls this a reasonable lead that Griffin's money might be behind the purchase, and says it is not proof. The author admits the example is "a bit of a cheat": media reports had already linked Griffin to the purchase, and Citadel had confirmed it.
- *The lesson:* A shell company cannot sign a deed, so a person must. Read every page of the document, and research the person who signed. The signer points to the owner but does not prove who the owner is, so look for confirmation. Use this for property held through companies.
- *Techniques used:* [[Find the hidden owner in papers a person had to sign]]; [[Trace property through the assessor, then the owner's owner]]; [[Read company filings, not just the summary]]
