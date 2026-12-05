"""Apply distilled/structure/plan.json to distilled/lessons.md (change 1: moves, new chapter, #### groups).

Only moves lines. Proves, before writing:
  - every technique line, tool-note line and case block appears exactly once, byte for byte;
  - the multiset of lines removed is empty, and the lines added are only ####/##/### headings, the new intro and blanks;
  - case order is unchanged (so case-NN numbers hold);
  - the set of technique titles and of citation URLs is the same before and after.
Run: python3 -I distilled/structure/apply_structure.py [--write]
"""
import json, pathlib, re, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[2]
LM = ROOT / "distilled/lessons.md"
OLD = LM.read_text()
PLAN = json.loads((ROOT / "distilled/structure/plan.json").read_text())

# split into a preamble and "## " sections, keeping text exactly
parts = re.split(r"(?m)^(?=## )", OLD)
pre, secs = parts[0], parts[1:]
names = [s.split("\n", 1)[0][3:].strip() for s in secs]
assert "".join([pre] + secs) == OLD


def split_ch(sec):
    """-> head (## line + intro + '### Techniques' line), tech lines, mid ('### Worked cases' ... up to tool notes heading), tool lines, tail."""
    i = sec.index("\n### Techniques\n") + len("\n### Techniques\n")
    j = sec.index("\n### Worked cases\n")
    k = sec.index("\n### Tool notes (dated)\n") + len("\n### Tool notes (dated)\n")
    techs = [l for l in sec[i:j].split("\n") if l.strip()]
    assert all(l.startswith(("**", "#### ")) for l in techs), [l[:40] for l in techs if not l.startswith("**")]
    tools = [l for l in sec[k:].split("\n") if l.strip()]
    assert all(l.startswith("- ") for l in tools)
    return sec[:i], techs, sec[j:k], tools


title = lambda l: re.match(r"\*\*(.+?)\*\*", l).group(1)
CH = {}
for n, s in zip(names, secs):
    if "\n### Techniques\n" in s:
        CH[n] = split_ch(s)
ALL_TECH = {title(l): l for n in CH for l in CH[n][1]}
assert not any(l.startswith("#### ") for n in CH for l in CH[n][1]), "lessons.md already has groups"
assert len(ALL_TECH) == sum(len(CH[n][1]) for n in CH) == 243

# tool-note moves
tm = PLAN["tool_moves"]
src_tools = list(CH[tm["from"]][3])
moved = []
for p in tm["prefixes"]:
    hits = [l for l in src_tools if l[2:].startswith(p)]
    assert len(hits) == 1, (p, len(hits))
    moved.append(hits[0])
TOOLS = {n: list(CH[n][3]) for n in CH}
TOOLS[tm["from"]] = [l for l in src_tools if l not in moved]
TOOLS[tm["to"]] = moved  # in the order the plan lists them

new_secs = []
plan_names = [c["name"] for c in PLAN["chapters"]]
new_ch = [n for n in plan_names if n not in CH]
assert new_ch == [tm["to"]], new_ch
for n, s in zip(names, secs):
    if n not in CH:
        new_secs.append(s)
        continue
    head, _, mid, _ = split_ch(s)
    new_secs.append((n, head, mid))
    if n == tm["from"]:  # the new chapter goes right after the one it was split from
        intro = PLAN["intros"][tm["to"]]
        new_secs.append((tm["to"], "## %s\n\n%s\n\n### Techniques\n" % (tm["to"], intro), "\n### Worked cases\n\n### Tool notes (dated)\n"))

GROUPS = {c["name"]: c["groups"] for c in PLAN["chapters"]}
out = [pre]
for item in new_secs:
    if isinstance(item, str):
        out.append(item)
        continue
    n, head, mid = item
    body = []
    for g in GROUPS[n]:
        if g["name"]:
            body.append("#### " + g["name"])
        body += [ALL_TECH[t] for t in g["titles"]]
    tech_txt = "\n" + "\n\n".join(body) + "\n"
    tool_txt = "\n" + "\n".join(TOOLS[n]) + "\n\n" if TOOLS[n] else "\n"
    out.append(head + tech_txt + mid + tool_txt)
NEW = "".join(out)

# ---------- proofs ----------
ol, nl = Counter(OLD.split("\n")), Counter(NEW.split("\n"))
removed, added = ol - nl, nl - ol
assert not removed, list(removed)[:5]
allowed = {"## " + tm["to"], PLAN["intros"][tm["to"]], "### Techniques", "### Worked cases", "### Tool notes (dated)", ""}
bad = [l for l in added if not (l in allowed or l.startswith("#### "))]
assert not bad, bad
for l in list(ALL_TECH.values()) + [l for n in CH for l in CH[n][3]]:
    assert NEW.count(l + "\n") == 1, l[:60]
case_re = r"(?ms)^- \*\*Case: .*?(?=^- \*\*Case: |^### |\Z)"
oc, nc = re.findall(case_re, OLD), re.findall(case_re, NEW)
assert [c.rstrip() for c in oc] == [c.rstrip() for c in nc] and len(oc) == 45, (len(oc), len(nc))
url = r"\((https?://[^)\s]+)\)"
assert Counter(re.findall(url, OLD)) == Counter(re.findall(url, NEW))
nt = re.findall(r"(?m)^\*\*(.+?)\*\* ", NEW)
assert sorted(nt) == sorted(ALL_TECH) and len(nt) == 243
# chapter order and membership match the plan
got = []
for s in re.split(r"(?m)^(?=## )", NEW)[1:]:
    if "\n### Techniques\n" in s:
        got.append((s.split("\n", 1)[0][3:], [title(l) for l in split_ch(s)[1] if l.startswith("**")]))
assert [g[0] for g in got] == plan_names
for (n, ts), c in zip(got, PLAN["chapters"]):
    assert ts == [t for g in c["groups"] for t in g["titles"]], n
print("added lines:", dict(Counter(l if not l.startswith("####") else "#### ..." for l in added.elements())))
print("ok: 243 techniques, %d tool notes, %d cases, %d citation links unchanged" % (
    sum(len(v) for v in TOOLS.values()), len(nc), len(re.findall(url, NEW))))
if "--write" in sys.argv:
    LM.write_text(NEW)
    print("wrote", LM)
