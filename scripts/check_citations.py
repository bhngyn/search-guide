"""Check every cited source link in the given markdown/HTML files.

- SearchReSearch links (searchresearch1.blogspot.com) must be posts in data/posts.json.
- Bellingcat links (bellingcat.com) must be listed in data/bellingcat_sources.json
  (a list of {"url", "title", "published"}), the reviewed allowlist of Bellingcat articles the guide cites.

Usage: python3 -I scripts/check_citations.py distilled/lessons.md site/index.html
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRR = r'https?://searchresearch1\.blogspot\.com/\d{4}/\d{2}/[^\s)"\'<>\]]+\.html'
BC = r'https?://(?:www\.)?bellingcat\.com/[^\s)"\'<>\]]+'


def norm(u):
    u = u.replace("http://", "https://").replace("https://bellingcat.com", "https://www.bellingcat.com")
    return u.rstrip("/") + "/" if "bellingcat.com" in u else u


srr = {norm(p["url"]) for p in json.loads((ROOT / "data/posts.json").read_text()) if p["url"]}
bc_file = ROOT / "data/bellingcat_sources.json"
bc = {norm(s["url"]) for s in json.loads(bc_file.read_text())} if bc_file.exists() else set()

bad = 0
for f in sys.argv[1:]:
    text = pathlib.Path(f).read_text()
    for label, pat, known in (("SearchReSearch", SRR, srr), ("Bellingcat", BC, bc)):
        found = re.findall(pat, text)
        if label == "Bellingcat":
            # the home page and category pages are navigation, not citations
            found = [u for u in found if re.search(r"bellingcat\.com/(?!$|category/|tag/|author/)", u)]
        if not found and label == "Bellingcat":
            continue
        miss = sorted({u for u in found if norm(u) not in known})
        bad += len(miss)
        print(f"{f}: {label}: {len(found)} citations, {len(set(found))} unique, {len(miss)} not in allowlist",
              *miss, sep="\n  ")
sys.exit(1 if bad else 0)
