"""Apply the fact-checked Bellingcat additions (distilled/bc_draft.json + distilled/bc_check/<id>.json) to lessons.md.

Every item must have a check file. Items with verdict "fix" use the checker's replacement text.
Backs up lessons.md first. Links are built from data/bellingcat_sources.json so titles and URLs match the allowlist.
"""
import datetime, json, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LESSONS = ROOT / "distilled/lessons.md"
draft = json.load(open(ROOT / "distilled/bc_draft.json"))
src = json.load(open(ROOT / "data/bellingcat_sources.json"))
skip = set(sys.argv[sys.argv.index("--skip") + 1].split(",")) if "--skip" in sys.argv else set()


def links(idx):
    return "; ".join("[%s, %s](%s)" % (src[i]["title"], src[i]["published"][:4], src[i]["url"]) for i in idx)


items = []
for it in draft:
    if it["id"] in skip:
        continue
    chk = json.load(open(ROOT / "distilled/bc_check" / (it["id"] + ".json")))
    key = {"tech": "body", "extend": "add", "tool": "text"}[it["kind"]]
    if chk["verdict"] == "fix":
        assert chk["replacement"].strip(), it["id"]
        it[key] = chk["replacement"].strip()
    assert "[" not in it[key].replace("[unverified]", "") and "]" not in it[key].replace("[unverified]", ""), it["id"]
    items.append(it)

lines = LESSONS.read_text().split("\n")
backup = ROOT / "distilled/backups" / ("lessons.%s.pre-bellingcat.md" % datetime.datetime.now().strftime("%Y%m%d-%H%M%S"))
backup.parent.mkdir(exist_ok=True)
shutil.copy2(LESSONS, backup)


def section_end(chapter, sub):
    """Index of the last non-blank line in `### sub` of `## chapter`."""
    start = lines.index("## " + chapter)
    i = start + 1
    while not lines[i].startswith("### " + sub):
        i += 1
    j = i + 1
    while j < len(lines) and not lines[j].startswith("#"):
        j += 1
    k = j - 1
    while not lines[k].strip():
        k -= 1
    return k


for it in items:
    if it["kind"] == "extend":
        k = next(n for n, ln in enumerate(lines) if ln.startswith(it["anchor"]))
        ln = lines[k]
        m = re.search(r"(\[[^\]]+\]\(https?://[^)\s]+\)(?:;\s*\[[^\]]+\]\(https?://[^)\s]+\))*)\s*$", ln)
        lines[k] = ln[: m.start()].rstrip() + " " + it["add"] + " " + m.group(1) + "; " + links(it["src"])
    elif it["kind"] == "tech":
        k = section_end(it["chapter"], "Techniques")
        lines.insert(k + 1, "")
        lines.insert(k + 2, "**%s.** %s %s" % (it["name"], it["body"], links(it["src"])))
    else:
        k = section_end(it["chapter"], "Tool notes")
        lines.insert(k + 1, "- %s (%s)" % (it["text"], links(it["src"])))
    print("added", it["id"], it["kind"], it["chapter"])

LESSONS.write_text("\n".join(lines))
print("applied %d items; backup at %s" % (len(items), backup.relative_to(ROOT)))
