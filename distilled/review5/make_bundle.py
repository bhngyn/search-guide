"""Split lessons.md into review slices, each item listed with the local file (and page) of every source it cites.

Saves reviewers from hunting for sources. Output: distilled/review5/slices/sNN.md and a summary of unresolved links.
Usage: python3 -I distilled/review5/make_bundle.py
"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
D = ROOT / "distilled"
OUT = D / "review5" / "slices"
OUT.mkdir(parents=True, exist_ok=True)
posts = {p["url"].replace("http://", "https://"): p["id"] for p in json.loads((ROOT / "data/posts.json").read_text())}

# every local text file we could match on a URL slug
pool = [f for f in D.glob("**/raw/**/*.txt") if "/pages/" not in str(f)]
PDF = {  # URL substring -> local PDF (page = the #page anchor, i.e. PDF page)
    "OHCHR_BerkeleyProtocol": D / "newsources/raw/protocol/BP.pdf",
    "eurojust-icc-csos-guidelines": D / "newsources/raw/legal/eurojust.pdf",
    "leiden-guidelines": D / "newsources/raw/legal/leiden.pdf",
    "Mnemonic_Methodology": D / "newsources/raw/mnemonic/Mnemonic_Methodology.pdf",
    "trauma_report": D / "newsources/raw/wellbeing/emh_trauma_report.pdf",
    "Murad_Code_EN": D / "newsources/raw/wellbeing/murad_220413_Murad_Code_EN.pdf",
    "Practitioners-Guide-to-the-Murad-Code": D / "newsources/raw/wellbeing/murad_251201-Open-Source-Practitioners-Guide-to-the-Murad-Code-English.pdf",
    "webliteracy": D / "newsources/raw/caulfield/webliteracy.pdf",
    "Handbook.pdf": D / "rescreen2/raw/books/handbook.pdf",
    "hapgood.us/wp-content/uploads": D / "newsources/raw/caulfield/webliteracy.pdf",
    "archiving-video-for-human-rights": D / "rescreen2/raw/witness/arch.pdf",
    "video-as-evidence": D / "rescreen2/raw/witness/fg.pdf",
    "guide-for-judges": D / "rescreen2/raw/witness/judges.pdf",
    "community-based-approaches": D / "rescreen2/raw/witness/community.pdf",
    "nepal-floods": D / "review3/raw/img/wit/nepal.pdf",
    "verification-1": D / "newsources/raw/vh12/VH1.txt (find the chapter)",
    "verification-2": D / "newsources/raw/vh12/VH2.txt (find the chapter)",
    "syrianarchive.org/en/about/methods": D / "newsources/raw/mnemonic/sa_about_full.txt",
}


def resolve(url):
    u = url.split("#")[0].replace("http://", "https://")
    page = re.search(r"#page=(\d+)", url)
    if "datajournalism.com/read/handbook/verification-3" in u:
        pass
    elif "searchresearch1.blogspot.com" in u and u in posts:
        return "data/text/%s.txt" % posts[u]
    for k, f in PDF.items():
        if k in url and not ("verification-3" in url):
            return "%s%s" % (f.relative_to(ROOT), " p.%s (pdftotext -f N -l N)" % page.group(1) if page else "")
    if "global.oup.com" in u:
        return "UNAVAILABLE (Digital Witness: skip)"
    slug = [s for s in u.rstrip("/").split("/") if s][-1]
    slug = re.sub(r"\.(html?|pdf)$", "", slug).lower()
    if len(slug) < 6:
        return "?"
    hits = [f for f in pool if slug[:60] in f.name.lower() or slug[:60].replace("-", "_") in f.name.lower()]
    if not hits:
        hits = [f for f in pool if slug[:40] in f.name.lower()]
    return str(sorted(hits, key=lambda f: len(str(f)))[0].relative_to(ROOT)) if hits else "?"


lines = (D / "lessons.md").read_text().split("\n")
items, chapter, cur = [], "", None
for i, l in enumerate(lines, 1):
    if l.startswith("## "):
        chapter = l[3:]
    starts = l.startswith("**") or l.startswith("- **Case:") or (l.startswith("- ") and (l.startswith("- **") or not l.startswith("- *"))) or (l and l[0].isdigit() and chapter.startswith("The investigator"))
    if starts:
        cur = {"line": i, "chapter": chapter, "text": [l]}
        items.append(cur)
    elif cur and (l.startswith("- *") or l.startswith("  ")):
        cur["text"].append(l)
    elif l.strip() and not l.startswith("#") and not cur:
        cur = {"line": i, "chapter": chapter, "text": [l]}
        items.append(cur)
        cur = None
    elif not l.strip() or l.startswith("#"):
        cur = None if not (cur and cur["text"][0].startswith("- **Case:")) or l.startswith("#") else cur

unres = 0
slices = {}
for it in items:
    txt = "\n".join(it["text"])
    cites = re.findall(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", txt)
    src = []
    for label, url in dict.fromkeys(cites):
        if any(x in url for x in ("blogspot.com/20", "searchresearch1")) and "challenge" in label.lower() and "See " in label:
            continue
        r = resolve(url)
        unres += r == "?"
        src.append("  - %s -> %s%s" % (label[:80], r, "  [%s]" % url if r == "?" else ""))
    it["md"] = "### L%d (%s)\n%s\nSOURCES:\n%s\n" % (it["line"], it["chapter"], txt, "\n".join(src) or "  (none)")
    slices.setdefault(it["chapter"], []).append(it["md"])

# pack chapters into ~equal slices by size
chunks, cur, size = [], [], 0
allmd = [m for ch in slices for m in slices[ch]]
target = sum(len(m) for m in allmd) / 7
for m in allmd:
    cur.append(m); size += len(m)
    if size >= target:
        chunks.append(cur); cur, size = [], 0
if cur:
    chunks.append(cur)
for n, c in enumerate(chunks, 1):
    (OUT / ("s%02d.md" % n)).write_text("\n".join(c))
print("items %d, slices %d, unresolved source links %d" % (len(items), len(chunks), unres))
for n, c in enumerate(chunks, 1):
    print("s%02d: %d items, %d chars, lines %s-%s" % (n, len(c), sum(map(len, c)), c[0].split()[1], c[-1].split()[1]))
