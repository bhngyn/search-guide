"""Check every cited source link in the given markdown/HTML files.

- SearchReSearch links (searchresearch1.blogspot.com) must be posts in data/posts.json.
- Digital Witness (OUP 2020) and Al Jazeera Media Institute handbook (2023) links, approved 2026-12-04, must match data/digitalwitness_sources.json and data/aljazeera_sources.json.
- WITNESS links (blog.witness.org and WITNESS staff writing on techpolicy.press, approved 2026-12-04 for the deepfake gap; library.witness.org resource pages, approved 2026-12-05) must be listed in data/witness_sources.json.
- Berkeley Protocol links (ohchr.org PDF, approved 2026-12-04) must match data/protocol_sources.json; a #page= fragment is allowed.
- Dutch OSINT Guy links (dutchosintguy.com/post/, approved 2026-12-04) must be listed in data/dutchosintguy_sources.json.
- OSINTme links (osintme.com, approved 2026-12-04) must be listed in data/osintme_sources.json.
- Operator reference lists (a Google Doc by Daniel M. Russell and the igorbrigadir/twitter-advanced-search GitHub README, approved 2026-12-04) must be listed in data/operator_sources.json.
- Bellingcat links (bellingcat.com) must be listed in data/bellingcat_sources.json
  (a list of {"url", "title", "published"}), the reviewed allowlist of Bellingcat articles the guide cites.

- Sources approved 2026-12-06 (see NEW below): each must be listed in its data/<name>_sources.json.
  PDF sources may carry a #page= fragment.

Usage: python3 -I scripts/check_citations.py distilled/lessons.md site/index.html
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRR = r'https?://searchresearch1\.blogspot\.com/\d{4}/\d{2}/[^\s)"\'<>\]]+\.html'
BC = r'https?://(?:www\.)?bellingcat\.com/[^\s)"\'<>\]]+'
DWIT = r'https?://global\.oup\.com/academic/product/digital-witness-[^\s)"\'<>\]#]+'
AJ = r'https?://institute\.aljazeera\.net/[^\s)"\'<>\]#]+\.pdf'
WIT = r'https?://(?:www\.)?(?:techpolicy\.press|blog\.witness\.org|library\.witness\.org)/[^\s)"\'<>\]]+'
BP = r'https?://(?:www\.)?ohchr\.org/[^\s)"\'<>\]#]+\.pdf'
DOG = r'https?://(?:www\.)?dutchosintguy\.com/post/[^\s)"\'<>\]]+'
OM = r'https?://(?:www\.)?osintme\.com/index\.php/\d{4}/[^\s)"\'<>\]]+'
_U = r'[^\s)"\'<>\]]+'
# (label, allowlist file, URL pattern, PDF with #page= fragments?) for sources approved 2026-12-06
NEW = [
    ("Caulfield", "caulfield", r"https?://hapgood\.us/" + _U, True),
    ("Tactical Tech", "tacticaltech", r"https?://kit\.exposingtheinvisible\.org/" + _U, False),
    ("Verification Handbook", "verificationhandbook", r"https?://datajournalism\.com/read/handbook/verification-[123]" + _U, False),
    ("Eurojust/ICC", "eurojust", r"https?://(?:www\.)?eurojust\.europa\.eu/" + _U, True),
    ("Leiden Guidelines", "leiden", r"https?://(?:www\.)?leiden-guidelines\.com/" + _U, True),
    ("Mnemonic", "mnemonic", r"https?://(?:www\.|cms\.)?(?:mnemonic\.org|syrianarchive\.org|yemeniarchive\.org|sudanesearchive\.org|ukrainianarchive\.org)/" + _U, True),
    ("Quiztime", "quiztime", r"https?://(?:medium\.com/quiztime/|(?:www\.)?nixintel\.info/)" + _U, False),
    ("Digital Digging", "digitaldigging", r"https?://(?:www\.)?digitaldigging\.org/" + _U, False),
    ("Dart Center", "dart", r"https?://(?:www\.)?gcjt\.org/" + _U, False),
    ("Eyewitness Media Hub", "emh", r"https?://(?:www\.)?firstdraftnews\.org/" + _U, True),
    ("Murad Code", "murad", r"https?://(?:www\.)?muradcode\.com/" + _U, True),
]
NEW_PDF = [pat for _, _, pat, pdf in NEW if pdf]
OPS = r'https?://(?:docs\.google\.com/document/d/[^\s)"\'<>\]]+|github\.com/[^\s)"\'<>\]#]+)'


def norm(u):
    if any(re.match(pat, u) for pat in NEW_PDF):
        u = u.split("#")[0]
    u = u.replace("http://", "https://").replace("https://bellingcat.com", "https://www.bellingcat.com")
    u = u.split("#")[0] if ("ohchr.org" in u or "aljazeera.net" in u or "oup.com" in u) else u
    u = u.replace("https://www.osintme.com", "https://osintme.com").replace("https://dutchosintguy.com", "https://www.dutchosintguy.com")
    return u.rstrip("/") + "/" if ("bellingcat.com" in u or "osintme.com" in u or "library.witness.org" in u) else u


srr = {norm(p["url"]) for p in json.loads((ROOT / "data/posts.json").read_text()) if p["url"]}
bc_file = ROOT / "data/bellingcat_sources.json"
bc = {norm(s["url"]) for s in json.loads(bc_file.read_text())} if bc_file.exists() else set()
om_file = ROOT / "data/osintme_sources.json"
dw = {norm(s["url"]) for s in json.loads((ROOT / "data/digitalwitness_sources.json").read_text())}
aj = {norm(s["url"]) for s in json.loads((ROOT / "data/aljazeera_sources.json").read_text())}
wit_file = ROOT / "data/witness_sources.json"
wit = {norm(s["url"]) for s in json.loads(wit_file.read_text())} if wit_file.exists() else set()
bp_file = ROOT / "data/protocol_sources.json"
bp = {norm(s["url"]) for s in json.loads(bp_file.read_text())} if bp_file.exists() else set()
dog_file = ROOT / "data/dutchosintguy_sources.json"
dog = {norm(s["url"]) for s in json.loads(dog_file.read_text())} if dog_file.exists() else set()
om = {norm(s["url"]) for s in json.loads(om_file.read_text())} if om_file.exists() else set()
newsets = {}
for _, name, _, _ in NEW:
    f = ROOT / ("data/%s_sources.json" % name)
    newsets[name] = {norm(s["url"]) for s in json.loads(f.read_text())} if f.exists() else set()
ops = {norm(s["url"]) for s in json.loads((ROOT / "data/operator_sources.json").read_text())}

bad = 0
for f in sys.argv[1:]:
    text = pathlib.Path(f).read_text()
    for label, pat, known in (("SearchReSearch", SRR, srr), ("Bellingcat", BC, bc), ("OSINTme", OM, om), ("Dutch OSINT Guy", DOG, dog), ("Berkeley Protocol", BP, bp), ("WITNESS", WIT, wit), ("Digital Witness", DWIT, dw), ("Al Jazeera", AJ, aj), ("Operator lists", OPS, ops)) + tuple((lab, pat, newsets[name]) for lab, name, pat, _ in NEW):
        found = re.findall(pat, text)
        if label == "Bellingcat":
            # the home page and category pages are navigation, not citations
            found = [u for u in found if re.search(r"bellingcat\.com/(?!$|category/|tag/|author/)", u)]
        if not found and label != "SearchReSearch":
            continue
        miss = sorted({u for u in found if norm(u) not in known})
        bad += len(miss)
        print(f"{f}: {label}: {len(found)} citations, {len(set(found))} unique, {len(miss)} not in allowlist",
              *miss, sep="\n  ")
sys.exit(1 if bad else 0)
