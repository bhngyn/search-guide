"""Split lessons.md into non-case pieces for the plain-language audit."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
md = (ROOT / "distilled/lessons.md").read_text()
parts = re.split(r"(?m)^(?=## )", md)
head, chapters, checklist = parts[0] + parts[1], parts[2:-1], parts[-1]
out = ROOT / "distilled/audit/src"
(out / "front.md").write_text(head.rstrip() + "\n\n" + checklist)
for i, ch in enumerate(chapters, 1):
    pre, rest = ch.split("### Worked cases", 1)
    _, tools = rest.split("### Tool notes (dated)", 1)
    (out / ("ch%d.md" % i)).write_text(pre.rstrip() + "\n\n### Tool notes (dated)" + tools.rstrip() + "\n")
print(len(chapters))
