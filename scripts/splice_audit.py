"""Put the audited non-case text (distilled/audit/out/*.md) back into distilled/lessons.md.

Inverse of scripts/split_for_audit.py. Worked cases are left as they are in the current lessons.md.
Backs up lessons.md to distilled/backups/ first.
"""
import pathlib, re, shutil, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
LM = ROOT / "distilled/lessons.md"
OUT = ROOT / "distilled/audit/out"
md = LM.read_text()
shutil.copy(LM, ROOT / ("distilled/backups/lessons.%s.pre-audit-splice.md" % time.strftime("%Y%m%d-%H%M%S")))

parts = re.split(r"(?m)^(?=## )", md)
chapters = parts[2:-1]
front = (OUT / "front.md").read_text()
fparts = re.split(r"(?m)^(?=## )", front)
assert len(fparts) == 3, len(fparts)  # title+intro, habits, checklist
new = [fparts[0], fparts[1].rstrip() + "\n\n\n"]
for i, ch in enumerate(chapters, 1):
    _, rest = ch.split("### Worked cases", 1)
    cases, _ = rest.split("### Tool notes (dated)", 1)
    a = (OUT / ("ch%d.md" % i)).read_text()
    pre, tools = a.split("### Tool notes (dated)", 1)
    assert pre.split("\n", 1)[0] == ch.split("\n", 1)[0], (pre[:60], ch[:60])
    new.append(pre.rstrip() + "\n\n### Worked cases" + cases.rstrip() + "\n\n### Tool notes (dated)" + tools.rstrip() + "\n\n")
new.append(fparts[2].rstrip() + "\n")
LM.write_text("".join(new))
print("spliced front + %d chapters" % len(chapters))
