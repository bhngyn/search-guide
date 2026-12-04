"""Write distilled/case_rewrites/manifest.json: per case, its current block, cited posts and paired challenge posts."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
idx = {p["url"]: p for p in json.load(open(ROOT / "data/index.json"))}
byid = {p["id"]: p for p in idx.values()}
lines = (ROOT / "distilled/lessons.md").read_text().split("\n")
cases, cur, chapter = [], None, None
for ln in lines:
    if ln.startswith("## "):
        chapter = ln[3:]
    if ln.startswith("- **Case: "):
        cur = {"chapter": chapter, "lines": [ln]}; cases.append(cur); continue
    if cur is not None:
        if not ln.strip() or ln.startswith("#") or ln.startswith("- **"):
            cur = None
        else:
            cur["lines"].append(ln)
GONE = ["Panoramio", "cache:", "related:", "Search by Image", "About this site", "Picasa", "Fusion Tables",
        "Google Reader", "WHOIS", "phonebook", "Google+", "Translated foreign", "Timeline view", "num=100",
        "Yahoo Maps", "Find similar", "Images from the page", "+word", "~", "Bard"]
out = []
for i, c in enumerate(cases, 1):
    block = "\n".join(c["lines"])
    head = c["lines"][0]
    urls = re.findall(r"\((https://searchresearch1\.blogspot\.com/[^)\s]+)\)", head)
    posts = []
    for u in urls:
        p = idx[u]; posts.append(p["id"])
        if p.get("challenge_id"): posts.append(p["challenge_id"])
    posts = list(dict.fromkeys(posts))
    out.append({"nn": "%02d" % i, "chapter": c["chapter"],
                "title": re.match(r"- \*\*Case: (.+?)\*\*", head).group(1),
                "indent": "  " if c["lines"][1].startswith("  ") else "",
                "block": block, "urls": urls,
                "posts": [{"id": pid, "title": byid[pid]["title"], "url": byid[pid]["url"], "kind": byid[pid]["kind"],
                           "text": "data/text/%s.txt" % pid} for pid in posts],
                "no_paired_challenge": not any(byid[pid]["kind"] == "challenge" for pid in posts),
                "multi_post": len(urls) > 1,
                "gone_tool_hits": [g for g in GONE if g in block]})
assert len(out) == 24, len(out)
(ROOT / "distilled/case_rewrites/manifest.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
for c in out:
    print(c["nn"], c["indent"] == "  ", len(c["posts"]), "NOCHAL" if c["no_paired_challenge"] else "", c["gone_tool_hits"], c["title"][:40])
