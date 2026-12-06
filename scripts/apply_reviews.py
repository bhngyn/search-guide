"""Apply reviewer findings (review_*.md) to draft addition files in a distilled/ folder.

Findings format (see distilled/newsources/REVIEW_BRIEF.md):
  === FIX | <draft file>      then OLD: / NEW: / WHY: lines; OLD must occur exactly once in the file.
  === DROP | <draft file> | <item title>   removes the === block whose text contains the title.
  === NOTE                    reported only.
Usage: python3 -I scripts/apply_reviews.py --dir=newsources [--dry-run]
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIR = ROOT / ("distilled/" + next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--dir=")), "newsources"))
DRY = "--dry-run" in sys.argv

files, fails, n_fix, n_drop, notes = {}, [], 0, 0, []


def get(name):
    if name not in files:
        files[name] = (DIR / name).read_text()
    return files[name]


for rf in sorted(DIR.glob("review_*.md")):
    blocks = re.split(r"^(?==== )", rf.read_text(), flags=re.M)
    for b in blocks:
        if not b.startswith("=== "):
            continue
        head, _, body = b.partition("\n")
        parts = [p.strip() for p in head[4:].split("|")]
        if parts[0] == "FIX":
            old = next((l[5:] for l in body.split("\n") if l.startswith("OLD: ")), None)
            new = next((l[5:] for l in body.split("\n") if l.startswith("NEW: ")), None)
            txt = get(parts[1])
            if old is None or new is None or txt.count(old) != 1:
                fails.append("%s: FIX in %s: OLD found %d times: %s" % (rf.name, parts[1], txt.count(old or "\0"), (old or "")[:90]))
                continue
            files[parts[1]] = txt.replace(old, new)
            n_fix += 1
        elif parts[0] == "DROP":
            name, title = parts[1], "|".join(parts[2:]).strip()
            txt = get(name)
            items = re.split(r"(?m)^(?==== )", txt)
            hit = [i for i, it in enumerate(items) if title in it and it.startswith("=== ")]
            if len(hit) != 1:
                fails.append("%s: DROP in %s: title matched %d blocks: %s" % (rf.name, name, len(hit), title[:90]))
                continue
            del items[hit[0]]
            files[name] = "".join(items)
            n_drop += 1
        elif parts[0] == "NOTE":
            notes.append("%s: %s" % (rf.name, body.strip().split("\n")[0][:200]))

print("fixes %d, drops %d, failures %d" % (n_fix, n_drop, len(fails)))
print(*fails, sep="\n")
print("notes:", *notes, sep="\n  ")
if not DRY and not fails:
    for name, txt in files.items():
        (DIR / name).write_text(txt)
elif fails:
    sys.exit(1)
