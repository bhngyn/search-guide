"""Apply distilled/tighten/out_*.txt to distilled/lessons.md.

TEXT replaces a technique body (its trailing " See: ..." part, if any, is kept); SPLIT adds a new technique
right after it in the same group. Fact checks against the original body: numbers, capitalised names, hedges and
frozen tokens must survive in the result (both parts of a split together). Losses and additions are reported,
and losses stop the run unless the item has a CUT line. Citations: every original appears in at least one part.
Run: python3 -I distilled/tighten/apply_tighten.py [--write]
"""
import json, pathlib, re, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[2]
LM = ROOT / "distilled/lessons.md"
MD = LM.read_text()
ITEMS = {x["id"]: x for x in json.loads((ROOT / "distilled/tighten/items.json").read_text())}
LINK = r"\[[^\]]+\]\(https?://[^)\s]+\)"
TAIL = re.compile(r"((?:%s(?:;\s*)?)+)\s*$" % LINK)
src = (ROOT / "scripts/apply_prose.py").read_text()
ns = {"re": re, "Counter": Counter}
exec(src[src.index("HEDGES"):src.index("def parse(")], ns)
numbers, names, hedges, frozen = ns["numbers"], ns["names"], ns["hedges"], ns["frozen"]

out = {}
for f in sorted((ROOT / "distilled/tighten").glob("out_*.txt")):
    for blk in re.split(r"(?m)^=== ITEM ", f.read_text())[1:]:
        iid, rest = blk.split("\n", 1)
        d = {"cut": []}
        if rest.strip().startswith("UNCHANGED"):
            d["unchanged"] = True
        for ln in rest.split("\n"):
            for key in ("SPLIT TITLE", "SPLIT TEXT", "SPLIT CITES", "TEXT", "CITES", "CUT"):
                if ln.startswith(key + ":"):
                    v = ln[len(key) + 1:].strip()
                    if key == "CUT":
                        d["cut"].append(v)
                    else:
                        d[key] = v
                    break
        out[iid.strip()] = d
assert set(out) == set(ITEMS), set(ITEMS) ^ set(out)

lines = MD.split("\n")
existing = set(re.findall(r"(?m)^\*\*(.+?)\*\* ", MD))
report, problems = [], []
for iid in sorted(ITEMS):
    it, d = ITEMS[iid], out[iid]
    if d.get("unchanged"):
        continue
    idx = [i for i, l in enumerate(lines) if l.startswith("**%s** " % it["title"])]
    assert len(idx) == 1, it["title"]
    i = idx[0]
    l = lines[i]
    rest = l[len("**%s** " % it["title"]):]
    t = TAIL.search(rest)
    body_full = rest[: t.start()].strip()
    body, _, see = body_full.partition(" See: ")
    assert body.strip() == it["text"], (iid, "body changed since extraction")
    cites = re.findall(LINK, t.group(1))
    assert cites == it["cites"], iid
    new1 = d["TEXT"]
    parts = [new1]
    pick = lambda s: [cites[int(x) - 1] for x in re.findall(r"\d+", s)] if s else cites
    c1 = pick(d.get("CITES"))
    newlines = ["**%s** %s%s %s" % (it["title"], new1, (" See: " + see) if see else "", "; ".join(c1))]
    if "SPLIT TEXT" in d:
        st = d["SPLIT TITLE"].strip()
        st = st if st.endswith(".") else st + "."
        assert st not in existing and len(st) <= 61, (iid, st)
        existing.add(st)
        c2 = pick(d.get("SPLIT CITES"))
        assert set(c1) | set(c2) == set(cites), (iid, "citation dropped")
        parts.append(d["SPLIT TEXT"])
        newlines += ["", "**%s** %s %s" % (st, d["SPLIT TEXT"], "; ".join(c2))]
    else:
        assert c1 == cites, iid
    joined = " ".join(parts)
    lost = {
        "numbers": dict(numbers(body) - numbers(joined)),
        "names": sorted(names(body) - names(joined)),
        "hedges": {h: c for h, c in (hedges(body) - hedges(joined)).items()},
        "frozen": [x for x in frozen(body) if x not in joined],
    }
    added = {"numbers": dict(numbers(joined) - numbers(body)), "names": sorted(names(joined) - names(body))}
    lost = {k: v for k, v in lost.items() if v}
    added = {k: v for k, v in added.items() if v}
    if lost and not d["cut"]:
        problems.append((iid, it["title"], lost))
    lines[i:i + 1] = newlines
    report.append("%s %s: %d -> %s words%s%s%s" % (
        iid, it["title"], it["words"], " + ".join(str(len(p.split())) for p in parts),
        ("; SPLIT -> " + d["SPLIT TITLE"]) if "SPLIT TEXT" in d else "",
        ("; LOST " + str(lost)) if lost else "", ("; ADDED " + str(added)) if added else ""))
print("\n".join(report))
for p in problems:
    print("PROBLEM (loss without CUT):", p)
NEW = "\n".join(lines)
url = r"\((https?://[^)\s]+)\)"
assert set(re.findall(url, MD)) == set(re.findall(url, NEW))
print("techniques: %d -> %d" % (len(re.findall(r"(?m)^\*\*.+?\*\* ", MD)), len(re.findall(r"(?m)^\*\*.+?\*\* ", NEW))))
if "--write" in sys.argv:
    assert not problems
    LM.write_text(NEW)
    print("wrote", LM)
