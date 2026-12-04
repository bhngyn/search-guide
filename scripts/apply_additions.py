"""Apply drafted additions (new techniques, tool notes, extensions, cases) to distilled/lessons.md.

Inputs: distilled/additions/techniques_*.txt (=== NEW TECHNIQUE | chapter | after: title / === NEW TOOL NOTE | chapter /
=== EXTENSION | chapter + OLD:/NEW:) and distilled/additions/cases_*.md (=== CASE | chapter + case markdown).
Extensions that target the same existing line are merged sentence by sentence, and their citations unioned.
Usage: python3 -I scripts/apply_additions.py [--dry-run]
"""
import difflib, glob, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LESSONS = ROOT / "distilled/lessons.md"
ADD_DIR = "distilled/" + next((a.split("=",1)[1] for a in sys.argv if a.startswith("--dir=")), "additions")
LINK = r"\[[^\]]+\]\([^)]+\)"
TAIL = re.compile(r"((?:%s(?:;\s*)?)+)\s*$" % LINK)


def blocks(text):
    out, cur = [], None
    for ln in text.split("\n"):
        if ln.startswith("=== "):
            cur = [ln, []]
            out.append(cur)
        elif cur is not None:
            cur[1].append(ln)
    return out


def split_tech(line):
    m = re.match(r"(\*\*.+?\*\*)\s+(.+)$", line)
    t = TAIL.search(m.group(2))
    return m.group(1), m.group(2)[: t.start()].strip(), re.findall(LINK, t.group(1))


def sentences(body):
    return [s for s in re.split(r"(?<=[.!?:])\s+(?=[A-Z`\"'(])", body) if s]


def norm_title(t):
    return t.strip().strip("*").strip().rstrip(".").strip()


techs, tools, exts, cases, intros = [], [], {}, [], {}
for f in sorted(glob.glob(str(ROOT / (ADD_DIR + "/techniques_*.txt")))):
    for head, body in blocks(pathlib.Path(f).read_text()):
        parts = [p.strip() for p in head[4:].split("|")]
        kind = parts[0]
        lines = [l for l in body if l.strip()]
        if kind == "NEW TECHNIQUE":
            after = parts[2].split(":", 1)[1].strip()
            assert len(lines) == 1, (f, head)
            techs.append((parts[1], after, lines[0].strip()))
        elif kind == "NEW TOOL NOTE":
            assert len(lines) == 1, (f, head)
            tools.append((parts[1], lines[0].strip()))
        elif kind == "CHAPTER INTRO":
            intros[parts[1]] = " ".join(l.strip() for l in lines)
        elif kind == "EXTENSION":
            old = next(l[5:] for l in lines if l.startswith("OLD: "))
            new = next(l[5:] for l in lines if l.startswith("NEW: "))
            exts.setdefault(old, []).append(new)
        elif kind == "CASE":
            txt = "\n".join(l for l in body if l.strip())
            assert txt.startswith("- **Case:"), (f, txt[:60])
            cases.append((parts[1], txt))
        else:
            print("skipping block:", head[:60])
for f in sorted(glob.glob(str(ROOT / (ADD_DIR + "/cases_*.md")))):
    for head, body in blocks(pathlib.Path(f).read_text()):
        if not head.startswith("=== CASE"):
            continue
        ch = head[4:].split("|", 1)[1].strip()
        txt = "\n".join(body).strip("\n")
        txt = txt.split("\n\n**", 1)[0].split("\n\n=== ", 1)[0]  # drop trailing notes if any
        txt = "\n".join(l for l in txt.split("\n") if l.strip())
        assert txt.startswith("- **Case:"), (f, txt[:60])
        cases.append((ch, txt))

md = LESSONS.read_text()
for ch, intro in intros.items():
    if "\n## " + ch + "\n" in md:
        continue
    k = md.index("\n## The investigator's search protocol")
    md = md[:k] + "\n## %s\n\n%s\n\n### Techniques\n\n### Worked cases\n\n### Tool notes (dated)\n\n" % (ch, intro) + md[k:]

# ---- extensions (merge several drafts of one line) ----
merged_report = []
for old, news in exts.items():
    assert md.count(old) == 1, ("OLD not unique/found", old[:80])
    if not old.startswith("**"):  # e.g. a checklist step: plain replacement, one draft only
        assert len(news) == 1, old[:60]
        md = md.replace(old, news[0])
        continue
    t0, b0, l0 = split_tech(old)
    s0 = sentences(b0)
    inserts = {}  # index in s0 after which to insert -> list of sentences
    links = list(l0)
    for new in news:
        t1, b1, l1 = split_tech(new)
        assert t1 == t0, (t0, t1)
        s1 = sentences(b1)
        sm = difflib.SequenceMatcher(a=s0, b=s1, autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "insert":
                inserts.setdefault(i1, []).extend(s for s in s1[j1:j2] if s not in inserts.get(i1, []))
            elif op != "equal":
                raise SystemExit("extension changes existing text: %s\n%s" % (t0, sm.get_opcodes()))
        links += [x for x in l1 if x not in links]
    out = []
    for i in range(len(s0) + 1):
        out += inserts.get(i, [])
        if i < len(s0):
            out.append(s0[i])
    line = "%s %s %s" % (t0, " ".join(out), "; ".join(links))
    md = md.replace(old, line)
    if len(news) > 1:
        merged_report.append(t0)


# ---- chapters ----
def chapter_span(text, name):
    i = text.index("\n## " + name + "\n")
    j = text.find("\n## ", i + 1)
    return i, (j if j != -1 else len(text))


def section_span(text, ch, sub):
    a, b = chapter_span(text, ch)
    i = text.index("\n### " + sub + "\n", a, b)
    j = text.find("\n### ", i + 1, b)
    return i, (j if j != -1 else b)


anchor_tail = {}
for ch, after, line in techs:
    a, b = section_span(md, ch, "Techniques")
    sec = md[a:b]
    lines = sec.split("\n")
    titles = [norm_title(re.match(r"(\*\*.+?\*\*)", l).group(1)) if l.startswith("**") else None for l in lines]
    if after == "END":
        idx = max([i for i, t in enumerate(titles) if t] or [next(i for i, l in enumerate(lines) if l.startswith("### "))])
    else:
        key = (ch, norm_title(after))
        target = anchor_tail.get(key, norm_title(after))
        assert target in titles, ("anchor not found", ch, after, [t for t in titles if t])
        idx = titles.index(target)
    lines[idx + 1:idx + 1] = ["", line]
    new_title = norm_title(re.match(r"(\*\*.+?\*\*)", line).group(1))
    if after != "END":
        anchor_tail[(ch, norm_title(after))] = new_title
    md = md[:a] + "\n".join(lines) + md[b:]

for ch, line in tools:
    a, b = section_span(md, ch, "Tool notes (dated)")
    sec = md[a:b].rstrip("\n")
    md = md[:a] + sec + "\n" + line + "\n\n" + md[b:].lstrip("\n")

for ch, txt in cases:
    a, b = section_span(md, ch, "Worked cases")
    sec = md[a:b].rstrip("\n")
    md = md[:a] + sec + "\n\n" + txt + "\n\n" + md[b:].lstrip("\n")

print("new techniques %d, tool notes %d, extended lines %d (merged from several drafts: %s), cases %d"
      % (len(techs), len(tools), len(exts), merged_report, len(cases)))
if "--dry-run" not in sys.argv:
    LESSONS.write_text(md)
else:
    (ROOT / (ADD_DIR + "/lessons.preview.md")).write_text(md)
