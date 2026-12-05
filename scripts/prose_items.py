"""Extract every piece of prose in distilled/lessons.md as an item with a stable id, for the prose audit.

Writes distilled/prose/items.json: [{id, kind, line, title, text}]. Only `text` is offered for rewriting.
Citation links at the end of a technique, the bold title, tool-note prefixes, case field labels,
the **Key step:** marker, and trailing " See: [[...]]" / " Cases: [[...]]" parts stay out of `text`.

Usage: python3 -I scripts/prose_items.py [--batch=ID,ID,...]   (prints the chosen items as an agent input file)
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LINES = (ROOT / "distilled/lessons.md").read_text().split("\n")
LINK = r"\[[^\]]+\]\(https?://[^)\s]+\)"
TAIL = re.compile(r"\s*((?:%s(?:;\s*)?)+)\s*$" % LINK)

items, sec, case_no, field = [], None, 0, None


def add(kind, i, text, title=""):
    items.append({"id": "%s-%d" % (kind, i + 1), "kind": kind, "line": i + 1, "title": title, "text": text})


for i, l in enumerate(LINES):
    if l.startswith("## "):
        sec, field = l[3:].strip(), None
        nxt = next((j for j in range(i + 1, len(LINES)) if LINES[j].strip()), None)
        if nxt is not None and not LINES[nxt].startswith(("#", "-", "**", "1.")):
            add("intro", nxt, LINES[nxt].strip(), sec)
        continue
    if i == 2 and l.startswith("*"):
        add("guide-intro", i, l.strip("*"))
        continue
    m = re.match(r"^(\d+)\. \*\*(.+?)\*\* (.+)$", l)
    if m:
        body, _, see = m.group(3).partition(" See: ")
        add("habit" if sec == "The investigator's core habits" else "step", i, body.strip(), m.group(2))
        continue
    m = re.match(r"^- \*\*(.+?)\*\* (.+)$", l)
    if m and sec == "Start by task":
        continue  # tasks are a title plus links only
    m = re.match(r"^\*\*(.+?)\*\*\s+(.+)$", l)
    if m:
        t = TAIL.search(m.group(2))
        add("tech", i, m.group(2)[: t.start()].partition(" See: ")[0].strip(), m.group(1))
        continue
    m = re.match(r"^- (.+?\): \[[^\]]+\](?:[.,])?)(.*)$", l)
    if m and sec and l.count("[") and re.search(r"\[(still works|changed|gone|unverified)", m.group(1)):
        text = re.sub(r"\s*\((?:%s(?:;\s*)?)+\)\s*$" % LINK, "", m.group(2)).strip()
        if len(text.split()) >= 4:
            add("tool", i, text, re.sub(r"[*]", "", m.group(1).split(" (")[0]))
        continue
    if l.startswith("- **Case: "):
        case_no += 1
        field = None
        continue
    m = re.match(r"^- \*(The question|The obvious approach|The answer|The lesson):\* (.+)$", l)
    if m:
        add("case%02d" % case_no, i, m.group(2).strip(), m.group(1))
        continue
    m = re.match(r"^  (\d+)\. (\*\*Key step:\*\* )?(.+)$", l)
    if m and case_no:
        add("case%02d" % case_no, i, m.group(3).strip(), "step %s%s" % (m.group(1), " (key step)" if m.group(2) else ""))

out = ROOT / "distilled/prose/items.json"
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps(items, indent=1, ensure_ascii=False))
pick = next((a.split("=", 1)[1].split(",") for a in sys.argv if a.startswith("--batch=")), None)
if pick:
    by = {x["id"]: x for x in items}
    for k in pick:
        x = by[k]
        print("=== ITEM %s | %s%s\n%s\n" % (x["id"], x["kind"], (" | " + x["title"]) if x["title"] else "", x["text"]))
else:
    from collections import Counter
    print(len(items), "items;", sum(len(x["text"].split()) for x in items), "words;", dict(Counter(x["kind"] if not x["kind"].startswith("case") else "case" for x in items)))
