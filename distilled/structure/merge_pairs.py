"""Change 2: merge near-duplicate techniques and cross-link the rest (distilled/lessons.md).

Merged bodies are built from existing sentences. For each merge the script checks, against both originals:
every sentence is an original sentence or listed in NEW_OK; every number, capitalised name, hedge and frozen
token (links, code, quotes, queries) of the originals survives unless listed in DROPS; citations are unioned.
Then [[links]] to removed titles are repointed and de-duplicated, and " See: [[...]]." lines are appended.
Run: python3 -I distilled/structure/merge_pairs.py [--write]
"""
import pathlib, re, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
LM = ROOT / "distilled/lessons.md"
MD = LM.read_text()
LINK = r"\[[^\]]+\]\(https?://[^)\s]+\)"
TAIL = re.compile(r"((?:%s(?:;\s*)?)+)\s*$" % LINK)

# numbers/names/hedges/frozen: the same checks scripts/apply_prose.py uses
src = (ROOT / "scripts/apply_prose.py").read_text()
ns = {"re": re, "Counter": Counter}
exec(src[src.index("HEDGES"):src.index("def parse(")], ns)
numbers, names, hedges, frozen = ns["numbers"], ns["names"], ns["hedges"], ns["frozen"]


def find(title):
    ls = [l for l in MD.split("\n") if l.startswith("**%s** " % title)]
    assert len(ls) == 1, title
    l = ls[0]
    rest = l[len("**%s** " % title):]
    t = TAIL.search(rest)
    return l, rest[: t.start()].strip(), re.findall(LINK, t.group(1))


def sents(s):
    return [x for x in re.split(r"(?<=[.!?])\s+(?=[A-Z\"(])", s) if x]


MERGES = [
    dict(keep="Treat AI output as leads, never as findings.", drop="Use AI output as leads, not findings.",
         body="AI tools produce plausible hypotheses cheaply, but checking them still takes work. Ask the AI where to look: which texts, people and terms. Then confirm each lead in catalogs, papers or ordinary search. The leads are often good even when the AI's summary is wrong. Assume the AI may have made things up (this is called hallucination). Ask it explicitly for contrary views. Check its summaries against the results section of the original paper. Look for what the answer leaves out, such as hundreds of similar cases it never mentioned. AI summaries can also drop the decisive detail. A summary of one education study implied that an AI tutor raised exam scores. The paper itself found that students using it scored the same as the control group.",
         new_ok=[], drops={}),
    dict(keep="When numbers disagree, find out why.", drop="When reputable sources disagree, find out why.",
         body="When figures disagree, for example 44, 50 or 53 people, or 200 or 2,000 pounds, do not average them. Work out why they differ. Put the two data series on one chart. Then read the footnotes, the definitions and the codebooks (the documents that explain each field in a dataset). One common cause is different units or different bases, which means figures counted against different things: per acre versus per fish, feet versus metres, or a rate per 10,000 versus a percent. Other common causes are different dates and a change in how the data series classifies things. A sudden jump in a dataset can come from such a change, so read the dataset's footnotes before you trust the jump. The sources may also differ in scope, for example national level vs. state level, or all fields vs. a subset. One source may count a total at a point in time while the other counts change over a period (stocks vs. flows). The sources may use different thresholds. One source may contain placeholder values, such as 9999 for \"not measured\". Also check what period or area each source covers. For example, a USGS report on the world's largest floods covered only the last 2.5 million years, so it left out a larger, older flood. Finally, estimates made in different eras by different methods may not be comparable. The sizes given for locust swarms in 1875 and in 1954 are an example.",
         new_ok=["The sources may also differ in scope, for example national level vs. state level, or all fields vs. a subset.",
                 "One source may count a total at a point in time while the other counts change over a period (stocks vs. flows).",
                 "The sources may use different thresholds.",
                 "One source may contain placeholder values, such as 9999 for \"not measured\"."],
         # "The disagreement usually has one of four causes." no longer true once the two lists of causes are joined
         drops={"hedge": ["usually"], "names": ["First", "Second", "Third", "Fourth", "The"],
                "sents": ["First, the sources may differ in scope, for example national level vs. state level, or all fields vs. a subset."]}),  # reworded in new_ok
    dict(keep="Treat manipulation detectors as weak evidence.", drop="Treat an AI-image detector as weak on compressed images.",
         body="Tools that detect image manipulation often flag areas that were never edited. Look for an innocent explanation and an earlier copy first. Run several tools before you call an image doctored. When a Bellingcat contributor ran 13 tools on two disputed photos, only one result matched the edit that was claimed. Reusing old images is a more common trick than editing them. An AI-image detector, a tool that judges whether an image was made by AI, is also weak on compressed images. In Bellingcat's 2023 test, the detector AI or Not correctly identified all 100 large, original AI images. After the images were compressed, it called 7 of 10 AI images real, including every photorealistic one. Investigators usually have compressed copies, so the detector's verdict counts for little on its own. WITNESS adds that detectors also give unreliable results on low-resolution copies, and when the method used to make a fake is unknown. In a suspected deepfake case in Myanmar, people used public detectors without the knowledge needed to interpret the results, and the results led to wrong conclusions. Visible glitches in AI images are not a lasting test either, because they disappear as the tools improve.",
         new_ok=["An AI-image detector, a tool that judges whether an image was made by AI, is also weak on compressed images."],
         drops={}),
    dict(keep="Before searching a name, list its variants: formal forms, aliases, scripts and OCR errors.", drop="Expect spelling variants for every name.",
         body="A name can appear in many forms, so list them before you search. Before spelling was standardised, the same person could be written as Truman or Trueman. Library authority files list every form of a name, including pseudonyms and spellings in other scripts. You can reach them from the Authority Control box on a Wikipedia article. Formal records use full legal names. A biography may be filed under an alias. Patent and newspaper indexes misread initials, often because of OCR (software that turns scanned pages into text). Search each variant deliberately, one by one, for example Hardin/Harding, Marian/Marion and Mattole/Mattolle. Keep a dated notes file that records which source used which form.",
         new_ok=["Search each variant deliberately, one by one, for example Hardin/Harding, Marian/Marion and Mattole/Mattolle."],
         # the second definition of OCR ("optical character recognition ... adds more errors") repeats the kept one
         drops={"names": ["OCR (optical character recognition)"], "sents": ["OCR (optical character recognition), the software that turns a scanned page into searchable text, adds more errors.", "Search for each variant (Hardin/Harding, Marian/Marion, Mattole/Mattolle)."]}),
    dict(keep="Call or write to the person who knows.", drop="Turn to people and paper records when web search fails.",
         body="After many failed queries, phone the office responsible, email the institution's director or a specialist, or ask an archivist. In a 2014 challenge, the question was what a set of cameras did. A call to the city department gave the answer. Scholars and filmmakers often answer a short, polite email. Librarians know about holdings that are not in the catalog. Record exactly what officials say, including any qualifications they add. Check what people tell you first-hand against written sources. Log the requests that come back empty as well. For example, a café in Venice said that it no longer kept its menus from the 1950s, and the Library of Congress's Ask a Librarian service found little. Both of these answers are results, so record them. Some claims need a specialist. For example, verifying a single video can call for a pathologist, a ballistics expert or a metallurgist. Ask which kind of specialist could test the claim, then find one.",
         new_ok=[],
         # same instruction as "Check what people tell you first-hand against written sources."
         drops={"sents": ["After you get an answer, check what you are told against the documents."]}),
]

# cross-links: title -> titles to add in a trailing " See: [[...]]; [[...]]."
SEE = {
    "Log where and how you searched, and rerun the decisive queries.": ["Keep a running research log and save finds at once"],
    "Keep a running research log and save finds at once.": ["Log where and how you searched, and rerun the decisive queries"],
    "Count independent origins, not matching pages.": ["Confirm a fact through independent routes"],
    "Confirm a fact through independent routes.": ["Count independent origins, not matching pages"],
    "Use historical and dated imagery to find when something changed.": ["Date a physical change with dated imagery and maps"],
    "Date a physical change with dated imagery and maps.": ["Use historical and dated imagery to find when something changed"],
    "Save a copy before the page disappears.": ["Archive a post when you first see it"],
    "Archive a post when you first see it.": ["Save a copy before the page disappears"],
    "Find the term of art, then search again with it.": ["Learn the industry's or agency's term of art, then pair it with a place", "Use AI to find vocabulary, then search with it"],
    "Learn the industry's or agency's term of art, then pair it with a place.": ["Find the term of art, then search again with it", "Use AI to find vocabulary, then search with it"],
    "Use AI to find vocabulary, then search with it.": ["Find the term of art, then search again with it"],
    "Before searching a name, list its variants: formal forms, aliases, scripts and OCR errors.": ["Search every name a place, person or thing has had"],
    "Search every name a place, person or thing has had.": ["Before searching a name, list its variants: formal forms, aliases, scripts and OCR errors"],
    # the chapters that lost a technique to a merge point to where it went
    "Join datasets on a unique key, and trace one bad record from start to finish.": ["When numbers disagree, find out why"],
    "Search with the words used at the time.": ["Before searching a name, list its variants: formal forms, aliases, scripts and OCR errors"],
    "Work out why a search is hard before you choose what to do next.": ["Call or write to the person who knows"],
}

ckey = lambda c: re.search(r"\((https?://[^)]+)\)", c).group(1) if "blogspot.com" in c or "bellingcat.com" in c else c
lines = MD.split("\n")
report = []
for m in MERGES:
    kl, kb, kc = find(m["keep"])
    dl, db, dc = find(m["drop"])
    body = m["body"]
    orig_s = set(sents(kb)) | set(sents(db))
    for s in sents(body):
        assert s in orig_s or s in m["new_ok"], ("new sentence", s)
    gone = [s for s in orig_s if s not in sents(body)]
    unexplained = [s for s in gone if not any(s.replace("First, ", "").replace("Second, ", "").replace("Third, ", "").replace("Fourth, ", "")[:30].lower() in n.lower() for n in m["new_ok"])
                   and s not in m["drops"].get("sents", []) and s != "The disagreement usually has one of four causes."]
    assert not unexplained, ("sentence lost", unexplained)
    both = kb + " " + db
    nb = numbers(both) - numbers(body)
    assert not nb, ("numbers lost", m["keep"], nb)
    lost_names = names(both) - names(body) - set(m["drops"].get("names", []))
    assert not lost_names, ("names lost", m["keep"], lost_names)
    lh = Counter({h: c for h, c in (hedges(both) - hedges(body)).items()})
    for h in m["drops"].get("hedge", []):
        lh.pop(h, None)
    # a hedge counted twice only because both originals said the same sentence is fine if the body still has it
    lh = {h: c for h, c in lh.items() if hedges(body)[h] == 0}
    assert not lh, ("hedges lost", m["keep"], lh)
    fz = [f for f in frozen(both) if f not in body and not f.startswith("[[")]
    assert not fz, ("frozen lost", fz)
    cites, seen = [], set()
    for c in kc + dc:
        if ckey(c) not in seen:
            seen.add(ckey(c))
            cites.append(c)
    new_line = "**%s** %s %s" % (m["keep"], body, "; ".join(cites))
    ki, di = lines.index(kl), lines.index(dl)
    lines[ki] = new_line
    del lines[di]
    if lines[di] == "" and lines[di - 1] == "":  # the technique sat between blank lines
        del lines[di]
    report.append("%s <- %s: %d words, %d citations (%d + %d)" % (m["keep"], m["drop"], len(body.split()), len(cites), len(kc), len(dc)))

text = "\n".join(lines)
# repoint [[links]] to removed titles, then drop repeats within one line
for m in MERGES:
    text = text.replace("[[%s]]" % m["drop"].rstrip("."), "[[%s]]" % m["keep"].rstrip("."))


def dedupe_line(l):
    """Drop later repeats of the same [[link]] on one line, with the "; " before them."""
    for k in set(re.findall(r"\[\[[^\[\]]+\]\]", l)):
        while l.count(k) > 1:
            j = l.rindex(k)
            assert l[j - 2:j] == "; ", l[j - 20:j + 20]
            l = l[: j - 2] + l[j + len(k):]
    return l


text = "\n".join(dedupe_line(l) for l in text.split("\n"))
for l in text.split("\n"):
    ks = re.findall(r"\[\[[^\[\]]+\]\]", l)
    assert len(ks) == len(set(ks)), ("repeated link", l[:80])
# see-lines
lines = text.split("\n")
for title, refs in SEE.items():
    hits = [i for i, l in enumerate(lines) if l.startswith("**%s** " % title)]
    assert len(hits) == 1, title
    l = lines[hits[0]]
    t = TAIL.search(l)
    assert " See: " not in l[: t.start()], title
    lines[hits[0]] = l[: t.start()].rstrip() + " See: " + "; ".join("[[%s]]" % r for r in refs) + ". " + t.group(1)
NEW = "\n".join(lines)

# whole-file checks
url = r"\((https?://[^)\s]+)\)"
lost_urls = set(re.findall(url, MD)) - set(re.findall(url, NEW))
assert not lost_urls, lost_urls
for m in MERGES:
    assert "[[%s]]" % m["drop"].rstrip(".") not in NEW and "**%s**" % m["drop"] not in NEW
n = len(re.findall(r"(?m)^\*\*.+?\*\* ", NEW))
print("\n".join(report))
print("techniques: %d -> %d; see-lines added: %d" % (len(re.findall(r"(?m)^\*\*.+?\*\* ", MD)), n, len(SEE)))
if "--write" in sys.argv:
    LM.write_text(NEW)
    print("wrote", LM)
