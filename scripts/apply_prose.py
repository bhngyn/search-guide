"""Apply prose-audit rewrites (distilled/prose/rw_*.txt) to distilled/lessons.md, item by item, with checks.

An item is applied only if its rewrite keeps, character for character, every:
  number, [[link]], `code` span, [bracketed query or chip], markdown link, "quoted phrase",
  capitalised word that is not at the start of a sentence (names, places, organisations),
and does not lose any hedge or negation word, and adds no new number. Everything else is flagged and left as it was.
Items listed in --force=ID,ID are applied despite flags (after a person has read them).

Usage: python3 -I scripts/apply_prose.py rw_file [rw_file ...] [--dry-run] [--force=ID,...]
Writes distilled/prose/report_<name>.md listing applied, unchanged, flagged items and cut proposals.
"""
import json, pathlib, re, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
LESSONS = ROOT / "distilled/lessons.md"
ITEMS = {x["id"]: x for x in json.loads((ROOT / "distilled/prose/items.json").read_text())}
DRY = "--dry-run" in sys.argv
FORCE = set(next((a.split("=", 1)[1].split(",") for a in sys.argv if a.startswith("--force=")), []))
files = [a for a in sys.argv[1:] if not a.startswith("--")]

HEDGES = ["may", "might", "can", "could", "about", "around", "roughly", "some", "most", "many", "few", "often", "usually",
          "sometimes", "rarely", "reportedly", "likely", "unlikely", "probably", "possibly", "perhaps", "seems", "appears",
          "suggest", "suggests", "suggested", "not", "no", "never", "nothing", "none", "only", "almost", "nearly", "at least",
          "more than", "less than", "fewer than", "up to", "unverified", "unconfirmed", "if", "unless"]


def frozen(s):
    out = []
    out += re.findall(r"\[\[[^\[\]]+\]\]", s)
    out += re.findall(r"`[^`]+`", s)
    out += re.findall(r"\[[^\]]+\]\(https?://[^)\s]+\)", s)
    out += re.findall(r"(?<!\[)\[(?!\[)[^\[\]]+\](?!\()", s)
    out += re.findall(r"\"[^\"]{2,80}\"", s)
    return out


def numbers(s):
    s = re.sub(r"`[^`]+`|\[[^\]]*\]\([^)]*\)", " ", s)
    return Counter(re.findall(r"\d+(?:[.,:]\d+)*", s))


def names(s):
    s = re.sub(r"`[^`]+`|\[\[[^\]]*\]\]|\[[^\]]*\]\([^)]*\)", " ", s)
    toks = re.findall(r"(?<![.!?:]\s)(?<!^)\b([A-Z][A-Za-z0-9'’&.-]*[A-Za-z0-9])", s)
    return {t.rstrip(".'’") for t in toks if t not in ("I",)}


def hedges(s):
    low = " " + re.sub(r"[^a-z' ]+", " ", s.lower()) + " "
    return Counter({h: low.count(" %s " % h) for h in HEDGES if low.count(" %s " % h)})


def parse(path):
    blocks, cur = {}, None
    for ln in pathlib.Path(path).read_text().split("\n"):
        m = re.match(r"^=== ITEM (\S+)", ln)
        if m:
            cur = m.group(1)
            blocks[cur] = {"text": [], "cut": []}
        elif cur and ln.startswith("PROPOSE CUT:"):
            blocks[cur]["cut"].append(ln[len("PROPOSE CUT:"):].strip())
        elif cur and ln.strip():
            blocks[cur]["text"].append(ln.strip())
    return blocks


md_lines = LESSONS.read_text().split("\n")
report, applied, unchanged, flagged, cuts = [], 0, 0, [], []
for f in files:
    for iid, b in parse(f).items():
        item = ITEMS.get(iid)
        if not item:
            flagged.append((iid, ["unknown item id"]))
            continue
        new = " ".join(b["text"]).strip()
        if b["cut"]:
            cuts.append((iid, item["title"], b["cut"]))
        if new == "UNCHANGED" or new == item["text"]:
            unchanged += 1
            continue
        old = item["text"]
        problems = []
        if len(b["text"]) != 1:
            problems.append("rewrite is not a single line")
        miss = [x for x in frozen(old) if x not in new]
        if miss:
            problems.append("lost frozen text: %s" % miss[:5])
        lost_n = numbers(old) - numbers(new)
        if lost_n:
            problems.append("lost numbers: %s" % dict(lost_n))
        add_n = numbers(new) - numbers(old)
        if add_n:
            problems.append("new numbers: %s" % dict(add_n))
        lost_names = names(old) - names(new) - {w for w in names(old) if w.lower() in new.lower()}
        if lost_names:
            problems.append("lost names: %s" % sorted(lost_names)[:8])
        lost_h = hedges(old) - hedges(new)
        if lost_h:
            problems.append("lost hedge/negation words: %s" % dict(lost_h))
        line = md_lines[item["line"] - 1]
        if line.count(old) != 1:
            problems.append("original text not found once on line %d (already changed?)" % item["line"])
        if problems and iid not in FORCE:
            flagged.append((iid, problems))
            report.append("### FLAGGED %s (%s)\n\n- " % (iid, item["title"]) + "\n- ".join(problems) + "\n\n**Old:** %s\n\n**New:** %s\n" % (old, new))
            continue
        md_lines[item["line"] - 1] = line.replace(old, new)
        applied += 1
        report.append("### APPLIED %s (%s)%s\n\n**Old:** %s\n\n**New:** %s\n" % (iid, item["title"], " (forced)" if problems else "", old, new))

name = "_".join(pathlib.Path(f).stem for f in files)[:60]
head = "# Prose audit report: %s\n\napplied %d, unchanged %d, flagged %d, cut proposals %d%s\n\n" % (name, applied, unchanged, len(flagged), len(cuts), " (DRY RUN: nothing written)" if DRY else "")
if cuts:
    head += "## Cut proposals (not applied)\n\n" + "\n".join("- **%s** (%s): %s" % (i, t, " / ".join(c)) for i, t, c in cuts) + "\n\n"
(ROOT / ("distilled/prose/report_%s.md" % name)).write_text(head + "\n".join(report))
if not DRY:
    LESSONS.write_text("\n".join(md_lines))
print(head.strip().split("\n")[2])
for iid, p in flagged:
    print("FLAG", iid, "|", "; ".join(p)[:220])
