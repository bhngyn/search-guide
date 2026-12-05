"""Build site/index.html from distilled/lessons.md and site/src/template.html.

Usage: python3 -I site/src/build.py
All content is rendered to static HTML (the page works without JavaScript).
The script asserts structure counts and that every citation link is carried over.
"""
import html, json, pathlib, re, sys
from collections import Counter

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from art import EMBLEMS  # noqa: E402

SRC = pathlib.Path(__file__).resolve().parent
ROOT = SRC.parent.parent
MD = (ROOT / "distilled/lessons.md").read_text()
# one wording fix: a stray ",." in the source
MD = MD.replace("with `-site:`,.", "with `-site:`.")

CHAPTERS = [  # (heading in lessons.md, id, short label)
    ("Verification & provenance", "verification", "Verification"),
    ("Images & video", "images", "Images & video"),
    ("Geolocation & maps", "geolocation", "Geolocation"),
    ("Archives & the past", "archives", "Archives"),
    ("Collecting & preserving", "collecting", "Collecting"),
    ("People, organizations & specialized collections", "people", "People & records"),
    ("Query craft & operators", "query", "Query craft"),
    ("Searching with AI — and checking it", "ai", "AI, checked"),
    ("Sensemaking & the research process", "sensemaking", "Sensemaking"),
    ("Working safely & ethically", "safety", "Working safely"),
]
STATUS = ("still works", "changed", "gone", "unverified")
CH_SEE = {
    "query": 'For the exact syntax of Google and X operators, see the <a href="#operators">search operators reference</a>.',
    "archives": 'For saving, hashing and preserving material as evidence, see <a href="#ch-collecting">Collecting &amp; preserving</a>.',
    "collecting": 'For finding old records, newspapers and historic imagery, see <a href="#ch-archives">Archives &amp; the past</a>.',
    "ai": 'For checking whether an image, video or recording was made or changed with AI, see <a href="#g-images-synthetic-and-manipulated-media">Synthetic and manipulated media</a> in Images &amp; video.',
}
NO_OWN_CASES = {"collecting"}  # chapters allowed to have no worked cases of their own
LINK = r"\[([^\]]+)\]\((https?://[^)\s]+)\)"
esc = html.escape


# Internal links, filled in after parsing: normalised technique title -> (id, title, chapter short label),
# normalised case title -> (id, title), operator token -> row id.
TECH_REF, CASE_REF, OP_REF = {}, {}, {}


def norm_t(s):
    return re.sub(r"\s+", " ", s.strip().rstrip(".").strip()).lower()


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", norm_t(s).replace("'", "")).strip("-")[:70].rstrip("-")


def xref(m):
    """[[Technique title]] or [[case: Case title]] -> an internal link. Fails the build if the title is unknown."""
    raw = m.group(1).strip()
    if raw.lower().startswith("case:"):
        key = norm_t(raw[5:])
        assert key in CASE_REF, "unknown case in [[...]]: " + raw
        cid, title = CASE_REF[key]
        return '<a class="xref xref-case" href="#%s">%s</a>' % (cid, esc(title, quote=False))
    key = norm_t(raw)
    assert key in TECH_REF, "unknown technique in [[...]]: " + raw
    tid, title, short = TECH_REF[key]
    shown = re.sub(r"`([^`]+)`", r"<code>\1</code>", esc(title.rstrip("."), quote=False))
    return '<a class="xref" href="#%s">%s</a>' % (tid, shown)


def inline(md, queries=True):
    """Markdown inline -> HTML. Handles [[internal links]], code, links, status chips, [search queries], bold, italic."""
    stash = []

    def keep(s):
        stash.append(s)
        return "\x00%d\x00" % (len(stash) - 1)

    md = re.sub(r"\[\[([^\[\]]+)\]\]", lambda m: keep(xref(m)), md)

    def code(m):
        c = esc(m.group(1), quote=False)
        if m.group(1).strip() in OP_REF:  # an operator on its own links to its row in the reference
            return keep('<a class="op-link" href="#%s" title="See the operator reference"><code>%s</code></a>' % (OP_REF[m.group(1).strip()], c))
        return keep('<code>%s</code>' % c)

    md = re.sub(r"`([^`]+)`", code, md)
    def link(m):
        cls = ' class="src-bc"' if "bellingcat.com/" in m.group(2) else ' class="src-om"' if "osintme.com/" in m.group(2) else ' class="src-dog"' if "dutchosintguy.com/" in m.group(2) else ' class="src-bp"' if "ohchr.org/" in m.group(2) else ' class="src-wit"' if ("techpolicy.press/" in m.group(2) or "witness.org/" in m.group(2)) else ' class="src-dw"' if "oup.com/" in m.group(2) else ' class="src-aj"' if "aljazeera.net/" in m.group(2) else ""
        return keep('<a href="%s"%s rel="noopener">%s</a>' % (esc(m.group(2)), cls, esc(m.group(1), quote=False)))

    md = re.sub(LINK, link, md)
    md = esc(md, quote=False)

    def chip(m):
        key = m.group(1).replace(" ", "-")
        return keep('<span class="chip chip-%s">%s%s</span>' % (key, m.group(1), m.group(2)))

    md = re.sub(r"\[(%s)([^\]]*)\]" % "|".join(STATUS), chip, md)
    if queries:
        md = re.sub(r"\[([^\[\]]+)\]", lambda m: keep('<span class="q">%s</span>' % m.group(1)), md)
    assert "[" not in md and "]" not in md, md
    md = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", md)
    md = re.sub(r"\*(.+?)\*", r"<em>\1</em>", md)
    assert "*" not in md, md
    while "\x00" in md:
        md = re.sub(r"\x00(\d+)\x00", lambda m: stash[int(m.group(1))], md)
    return md


def plain(md):
    md = re.sub(LINK, r"\1", md)
    return re.sub(r"[*`]", "", md)


# ---------- parse ----------
sections = re.split(r"^## ", MD, flags=re.M)
head, sections = sections[0], {s.split("\n", 1)[0].strip(): s.split("\n", 1)[1] for s in sections[1:]}
INTRO = re.search(r"^\*(.+)\*$", head, flags=re.M).group(1)

hab = sections["The investigator's core habits"]
HAB_INTRO = hab.strip().split("\n", 1)[0]
HABITS = re.findall(r"^\d+\. \*\*(.+?)\*\* (.+)$", hab, flags=re.M)
assert len(HABITS) == 12

# "Start by task": one line per task: - **Task.** [[technique]]; [[technique]]. Cases: [[case: title]]; ...
TASK_INTRO, TASKS = "", []
if "Start by task" in sections:
    tb = sections["Start by task"].strip()
    TASK_INTRO = tb.split("\n", 1)[0].strip()
    TASKS = re.findall(r"^- \*\*(.+?)\*\* (.+)$", tb, flags=re.M)
    assert TASKS and len(TASKS) == len(re.findall(r"^- ", tb, flags=re.M)), "malformed Start by task line"

CHECK = re.findall(r"^\d+\. \*\*(.+?):\*\* (.+)$", sections["The investigator's search protocol (one-page checklist)"], flags=re.M)
assert len(CHECK) == 15

# A worked case is a linear case study with these five fields, in this order (see distilled/CASE_STUDY_BRIEF.md).
FIELDS = ["The question", "The obvious approach", "How the search went", "The answer", "The lesson"]
USED = "Techniques used"  # optional sixth field: [[Technique title]] links, separated by "; "
KEY = "**Key step:**"  # exactly one step of "How the search went" starts with this marker
# The six-field quiz format the cases used before the 2026-12-03 redesign.
OLD_FIELDS = ["The challenge", "First instinct (and why it stalls)", "Hint", "Key move", "Path to the answer", "Lesson"]
# Transition switch. True: cases still in the old format are accepted and shown in the new layout.
# Set to False once all 24 cases are converted; the build then fails on any old-format case.
ALLOW_OLD_SCHEMA = False


def split_path(text):
    """Old format only: split '(1) a (2) b' into steps, only on the next expected number."""
    steps, n, pos = [], 1, text.find("(1)")
    assert pos == 0, text[:40]
    while True:
        nxt = text.find("(%d)" % (n + 1), pos)
        seg = text[pos + len("(%d)" % n): nxt if nxt != -1 else len(text)].strip()
        steps.append(seg)
        if nxt == -1:
            return steps
        pos, n = nxt, n + 1


def from_old(f, steps, title):
    """Map an old six-field case onto the new one. The Hint is quiz scaffolding and is not shown."""
    assert list(f) == OLD_FIELDS and all(f[k] for k in OLD_FIELDS if k != "Path to the answer"), title
    steps = steps or split_path(f["Path to the answer"])
    answer, mark = "", "**Answer:**"
    if mark in steps[-1]:
        before, answer = [x.strip() for x in steps[-1].split(mark, 1)]
        answer = answer[:1].upper() + answer[1:]
        steps = steps[:-1] + ([before] if before else [])
    return {"q": f["The challenge"], "obvious": f[OLD_FIELDS[1]], "idea": f["Key move"],
            "steps": [(s, False) for s in steps], "answer": answer, "lesson": f["Lesson"], "old": True}


def parse_cases(block):
    cases = []
    for chunk in re.split(r"^- \*\*Case: ", block, flags=re.M)[1:]:
        lines = chunk.rstrip().split("\n")
        m = re.match(r"(.+?)\*\* \((.+)\)\s*$", lines[0])
        assert m, lines[0][:80]
        title, f, steps, cur = m.group(1), {}, [], None
        for ln in lines[1:]:
            fm = re.match(r"- \*(.+?):\*\s*(.*)$", ln)
            sm = re.match(r"  \d+\. (.+)$", ln)
            if fm:
                cur = fm.group(1)
                assert cur not in f, (title, cur)
                f[cur] = fm.group(2).strip()
            elif sm and cur in ("How the search went", "Path to the answer"):
                steps.append(sm.group(1).strip())
            else:
                assert not ln.strip(), (title, ln)
        used = f.pop(USED, "")
        if list(f) == FIELDS:
            assert not f["How the search went"], (title, "steps go in the numbered list, not on the field line")
            assert all(f[k] for k in FIELDS if k != "How the search went"), (title, "empty field")
            assert len(steps) >= 4, (title, "fewer than 4 steps")
            assert [i + 1 for i in range(len(steps))] == [int(x) for x in re.findall(r"^  (\d+)\. ", chunk, flags=re.M)], (title, "step numbers")
            keys = [s.startswith(KEY) for s in steps]
            assert sum(keys) == 1 and sum(s.count(KEY) for s in steps) == 1, (title, "need exactly one step starting with " + KEY)
            assert not any("**Answer" in s for s in steps), (title, "the answer goes in its own field")
            case = {"q": f["The question"], "obvious": f["The obvious approach"], "idea": "",
                    "steps": [(s[len(KEY):].strip() if k else s, k) for s, k in zip(steps, keys)],
                    "answer": f["The answer"], "lesson": f["The lesson"], "old": False}
        else:
            assert ALLOW_OLD_SCHEMA, (title, "not in the five-field case-study format", list(f))
            case = from_old(f, steps, title)
            assert len(case["steps"]) >= 4, title
        case.update(title=title, src=m.group(2), used=used)
        cases.append(case)
    return cases


BOOK = []
for name, cid, short in CHAPTERS:
    body = sections[name]
    intro, rest = body.strip().split("\n", 1)
    parts = re.split(r"^### (.+)$", rest, flags=re.M)
    sub = {parts[i].strip(): parts[i + 1] for i in range(1, len(parts), 2)}
    assert list(sub) == ["Techniques", "Worked cases", "Tool notes (dated)"], list(sub)
    techs, groups = [], []  # groups: [(name, [index into techs])]
    for ln in sub["Techniques"].strip().split("\n"):
        if not ln.strip():
            continue
        g = re.match(r"^#### (.+)$", ln)
        if g:
            groups.append((g.group(1).strip(), []))
            continue
        m = re.match(r"\*\*(.+?)\*\*\s+(.+)$", ln)
        assert m, ln[:60]
        tail = re.search(r"((?:%s(?:;\s*)?)+)\s*$" % LINK, m.group(2))
        assert tail, ln[:60]
        if not groups:
            groups.append(("", []))
        groups[-1][1].append(len(techs))
        techs.append((m.group(1), m.group(2)[: tail.start()].strip(), tail.group(1)))
    assert all(ix for _, ix in groups), (cid, "empty technique group")
    n_src = len(re.findall(r"^\*\*", sub["Techniques"], flags=re.M))
    assert len(techs) == n_src, (cid, len(techs), n_src)
    cases = parse_cases(sub["Worked cases"])
    assert len(cases) >= 3 or cid in NO_OWN_CASES, cid
    tools = [ln[2:].strip() for ln in sub["Tool notes (dated)"].strip().split("\n") if ln.strip()]
    assert all(re.search("|".join(STATUS), t) for t in tools), cid
    BOOK.append(dict(name=name, id=cid, short=short, intro=intro, techs=techs, groups=groups, cases=cases, tools=tools))

n = 0
for c in BOOK:
    for title, body, src in c["techs"]:
        key, tid = norm_t(title), "t-" + slug(title)
        assert key not in TECH_REF, "duplicate technique title: " + title
        assert tid not in {v[0] for v in TECH_REF.values()}, "duplicate technique id: " + tid
        TECH_REF[key] = (tid, title, c["short"])
    for case in c["cases"]:
        n += 1
        CASE_REF[norm_t(case["title"])] = ("case-%02d" % n, case["title"])
# case -> techniques it uses, and the reverse
USED_IN = {}
for c in BOOK:
    for case in c["cases"]:
        for raw in re.findall(r"\[\[([^\[\]]+)\]\]", case["used"]):
            assert norm_t(raw) in TECH_REF, (case["title"], "unknown technique", raw)
            USED_IN.setdefault(TECH_REF[norm_t(raw)][0], []).append(CASE_REF[norm_t(case["title"])][0])

OPS = json.loads((ROOT / "distilled/operators.json").read_text())
for key, rows in (("x", [r for g in OPS["x"]["groups"] for r in g["rows"]]), ("g", OPS["google"]["rows"])):  # Google wins a shared token
    for i, r in enumerate(rows, 1):
        for tok in r["op"].split(" / "):
            tok = tok.strip()
            if tok.endswith(":") or tok in ("OR", "AROUND n", "define"):
                OP_REF[tok.replace("AROUND n", "AROUND")] = "op-%s-%d" % (key, i)
OP_REF["AROUND(n)"] = OP_REF["AROUND"]  # the forms the guide's text uses
OP_REF["-site:"] = OP_REF["site:"]

N_TECH = sum(len(c["techs"]) for c in BOOK)
N_TOOL = sum(len(c["tools"]) for c in BOOK)
N_CASE = sum(len(c["cases"]) for c in BOOK)
assert N_CASE >= 24
N_OLD = sum(case["old"] for c in BOOK for case in c["cases"])

# ---------- render ----------
out = {}


def with_see(md):
    """Body text, then an optional trailing ' See: [[a]]; [[b]].' rendered as its own line of links."""
    main, _, see = md.partition(" See: ")
    refs = re.findall(r"\[\[[^\[\]]+\]\]", see)
    assert not see or refs, md[:60]
    html_see = ('<p class="see"><span class="label">See</span> %s</p>' % " ".join(inline(r) for r in refs)) if refs else ""
    return inline(main), html_see

out["INTRO"] = inline(INTRO)
out["HAB_INTRO"] = inline(HAB_INTRO)
out["N_TECH"], out["N_TOOL"], out["N_CASE"] = str(N_TECH), str(N_TOOL), str(N_CASE)
out["N_CH"] = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"][len(BOOK)]

h = []
for i, (t, b) in enumerate(HABITS, 1):
    h.append(
        '<li class="habit" id="habit-%d"><h3><button type="button" class="habit-btn" aria-expanded="true" aria-controls="habit-%d-body">'
        '<span class="habit-n" aria-hidden="true">%d</span><span class="habit-t">%s</span><span class="cue" aria-hidden="true"></span></button></h3>'
        '<div class="habit-body" id="habit-%d-body"><p>%s</p>%s</div></li>' % ((i, i, i, inline(t.rstrip(".")), i) + with_see(b))
    )
out["HABITS"] = "\n".join(h)

# chapters (field manual)
rail, opts, chs, picker, cases_html = [], [], [], [], []
case_no = 0
for ci, ch in enumerate(BOOK, 1):
    cid = ch["id"]
    rail.append('<li><a href="#ch-%s" data-rail="%s"><span class="rail-em" aria-hidden="true">%s</span><span class="rail-t">%s</span></a></li>' % (cid, cid, EMBLEMS[cid], esc(ch["short"])))
    opts.append('<option value="%s">%d. %s</option>' % (cid, ci, esc(ch["name"])))
    t = []
    for ti, (title, body, src) in enumerate(ch["techs"], 1):
        gname = next((gn for gn, ix in ch["groups"] if ix and ix[0] == ti - 1), None)
        if gname is not None:
            if ti > 1:
                t.append("</div>")
            t.append(('<div class="tg" id="g-%s-%s"><h5 class="tg-h">%s</h5>' % (cid, slug(gname), esc(gname))) if gname else '<div class="tg">')
        srcs = "".join("<li>%s</li>" % inline(m.group(0)) for m in re.finditer(LINK, src))
        tid = TECH_REF[norm_t(title)][0]
        used = USED_IN.get(tid, [])
        used_html = ('<p class="used-in"><span class="label">Used in</span> %s</p>' % " ".join(
            '<a class="case-chip" href="#%s">Case %s</a>' % (k, k[5:]) for k in used)) if used else ""
        t.append(
            '<details class="tech item" id="%s" data-kind="tech" data-ch="%s"><summary><span class="tech-t">%s</span></summary>'
            '<div class="tech-body"><p>%s</p>%s%s<p class="src-label">Sources</p><ul class="srcs">%s</ul>'
            '<p class="perma"><a href="#%s">Link to this technique</a></p></div></details>'
            % ((tid, cid, inline(title.rstrip("."))) + with_see(body) + (used_html, srcs, tid))
        )
    if t:
        t.append("</div>")
    tl = []
    for note in ch["tools"]:
        sts = []
        for s in re.findall(r"\[(%s)" % "|".join(STATUS), note):
            if s not in sts:
                sts.append(s)
        lead = sts[0].replace(" ", "-") if len(sts) == 1 else "mixed"
        tl.append('<li class="tool item tool-%s" data-kind="tool" data-ch="%s" data-status="%s"><p>%s</p></li>' % (lead, cid, "|".join(sts), inline(note)))
    pr, pk = [], []
    for case in ch["cases"]:
        case_no += 1
        kid = "case-%02d" % case_no
        pr.append('<li><a href="#%s" class="case-link"><span class="pn">%02d</span> %s</a></li>' % (kid, case_no, inline(case["title"])))
        pk.append('<li><a href="#%s"><span class="pn">%02d</span><span class="pt">%s</span></a></li>' % (kid, case_no, inline(case["title"])))

        def part(key, label, inner, kid=kid):
            return '<div class="cs cs-%s"><h4 id="%s-%s">%s</h4>%s</div>' % (key, kid, key, label, inner)

        path = '<ol class="path">%s</ol>' % "".join(
            ('<li class="is-key"><div class="key"><b class="key-tag">Key step</b> %s</div></li>' if k else "<li>%s</li>") % inline(s)
            for s, k in case["steps"])
        body = [
            part("q", "The question", "<p>%s</p>" % inline(case["q"])),
            part("obvious", "The obvious approach", "<p>%s</p>" % inline(case["obvious"])),
            # old-format cases only: the key idea is a separate paragraph, not yet a marked step
            part("idea", "The key idea", "<p>%s</p>" % inline(case["idea"])) if case["idea"] else "",
            part("search", "How the search went", path),
            part("answer", "The answer", "<p>%s</p>" % inline(case["answer"])) if case["answer"] else "",
            part("lesson", "The lesson", "<p>%s</p>" % inline(case["lesson"])),
            part("used", "Techniques used", '<ul class="used">%s</ul>' % "".join(
                "<li>%s</li>" % inline(x) for x in re.findall(r"\[\[[^\[\]]+\]\]", case["used"]))) if case["used"] else "",
        ]
        nav = []
        if case_no > 1:
            nav.append('<a class="btn" href="#case-%02d">Previous case: %02d</a>' % (case_no - 1, case_no - 1))
        nav.append('<a class="btn" href="#case-list">All cases</a>')
        if case_no < N_CASE:
            nav.append('<a class="btn btn-primary case-next" href="#case-%02d">Next case: %02d</a>' % (case_no + 1, case_no + 1))
        cases_html.append(
            '<article class="case" id="%s" data-ch="%s" aria-labelledby="%s-h">'
            '<p class="case-tab"><span>Case %02d</span> of %d</p>'
            '<details class="case-d"><summary class="case-head">'
            '<h3 id="%s-h">%s</h3><p class="case-teach"><span class="label">What it teaches</span> %s</p>'
            '<span class="case-cue" aria-hidden="true"></span></summary>'
            '<div class="case-body"><p class="case-ch"><span class="case-em" aria-hidden="true">%s</span><a href="#ch-%s">%s</a></p>'
            '%s'
            '<footer class="case-foot"><p class="case-src"><span class="label">Source post</span> %s</p>'
            '<p class="case-nav">%s</p></footer></div></details></article>'
            % (kid, cid, kid, case_no, N_CASE, kid, inline(case["title"]), inline(re.split(r"(?<=[.!?])\s+(?=[A-Z])", case["lesson"].strip())[0]),
               EMBLEMS[cid], cid, esc(ch["name"]), "".join(body), inline(case["src"]), "".join(nav))
        )
    own = {"case-%02d" % (case_no - len(ch["cases"]) + k + 1) for k in range(len(ch["cases"]))}
    mine = {TECH_REF[norm_t(title)][0] for title, _, _ in ch["techs"]}
    derived = sorted({c for tid in mine for c in USED_IN.get(tid, [])} - own)
    chips = " ".join('<a class="case-chip" href="#%s">Case %s</a>' % (k, k[5:]) for k in derived)
    prac_h = "Worked cases for this chapter" if pr else "Cases that use these techniques"
    if derived:
        pr.append(('<li class="prac-also"><span class="label">Cases elsewhere that use these techniques</span> %s</li>' if pr
                   else '<li class="prac-also">%s</li>') % chips)
    assert pr, (cid, "no cases of its own and none that use its techniques")
    if pk:
        picker.append('<div class="pgroup"><h4>%s</h4><ol>%s</ol></div>' % (esc(ch["short"]), "".join(pk)))
    chs.append(
        '<section class="chapter" id="ch-%s" data-ch="%s" aria-labelledby="ch-%s-h">'
        '<header class="ch-head"><span class="ch-em" aria-hidden="true">%s</span><div><p class="kicker">Chapter %d</p><h3 id="ch-%s-h">%s</h3></div></header>'
        '<p class="ch-intro">%s</p>%s'
        '<div class="group g-tech"><h4 class="group-h">Techniques <span class="count">%d</span></h4>%s</div>'
        '<div class="group g-prac"><h4 class="group-h">%s</h4><ul class="prac">%s</ul></div>'
        '<div class="group g-tool"><h4 class="group-h">Tool notes, dated <span class="count">%d</span></h4><ul class="tools">%s</ul></div>'
        '</section>'
        % (cid, cid, cid, EMBLEMS[cid], ci, cid, esc(ch["name"]), inline(ch["intro"]), ('<p class="ch-see">%s</p>' % CH_SEE[cid] if cid in CH_SEE else ""), len(ch["techs"]), "\n".join(t), prac_h, "".join(pr), len(ch["tools"]), "\n".join(tl))
    )
out["RAIL"] = "".join(rail)
out["CH_OPTIONS"] = "".join(opts)
out["CHAPTERS"] = "\n".join(chs)
out["PICKER"] = "".join(picker)
out["CASES"] = "\n".join(cases_html)

out["CHECKLIST"] = "\n".join(
    '<li id="step-%d"><label><input type="checkbox" data-check="%d"><span class="box" aria-hidden="true"></span><span class="ck-t"><strong>%s:</strong> %s</span></label>%s</li>'
    % ((i, i, inline(a)) + with_see(b))
    for i, (a, b) in enumerate(CHECK, 1)
)

# ---------- operator reference (distilled/operators.json; not markdown, so escape everything) ----------
E = lambda s: html.escape(s, quote=True)


OP_N = {"g": 0, "x": 0}


def op_rows(rows, k):
    out = []
    for r in rows:
        OP_N[k] += 1
        out.append('<tr id="op-%s-%d"><th scope="row"><code>%s</code></th><td>%s</td><td><code>%s</code></td></tr>' % (k, OP_N[k], E(r["op"]), E(r["what"]), E(r["ex"])))
    return "\n".join(out)


def op_table(rows, caption, k):
    return (
        '<div class="ops-scroll"><table class="ops-t"><caption class="vh">%s</caption>'
        '<thead><tr><th scope="col">Operator</th><th scope="col">What it finds</th><th scope="col">Example</th></tr></thead>'
        "<tbody>\n%s\n</tbody></table></div>" % (E(caption), op_rows(rows, k))
    )


def op_block(key, body):
    s = OPS[key]
    return (
        '<section class="ops-set" id="ops-%s" aria-labelledby="ops-%s-h">'
        '<h3 id="ops-%s-h">%s <span class="chip chip-unverified">unverified &middot; %s</span></h3>'
        '<p>%s</p>%s<p class="ops-gone">%s</p>'
        '<p class="ops-src">Source: <a href="%s" rel="noopener">%s</a></p></section>'
        % (key, key, key, E(s["title"]), E(s["as_of"]), E(s["intro"]), body, E(s["gone"]), E(s["source_url"]), E(s["source_label"]))
    )


g = OPS["google"]
ops_g = op_table(g["rows"], g["title"], "g") + '<p class="ops-note">%s</p>' % E(g["advanced_page"])
ops_x = "".join('<h4 class="ops-grp">%s</h4>%s' % (E(grp["name"]), op_table(grp["rows"], "%s: %s" % (OPS["x"]["title"], grp["name"]), "x")) for grp in OPS["x"]["groups"])
out["OPERATORS"] = op_block("google", ops_g) + "\n" + op_block("x", ops_x)
N_OPS = len(g["rows"]) + sum(len(grp["rows"]) for grp in OPS["x"]["groups"])
print("operator rows: google %d, x %d" % (len(g["rows"]), N_OPS - len(g["rows"])))

tk = []
for i, (task, rest) in enumerate(TASKS, 1):
    steps_md, _, cases_md = rest.partition(" Cases: ")
    steps = re.findall(r"\[\[([^\[\]]+)\]\]", steps_md)
    assert 3 <= len(steps) <= 9, task
    lis = []
    for s in steps:
        assert norm_t(s) in TECH_REF, ("Start by task: unknown technique", s)
        tid, title, short = TECH_REF[norm_t(s)]
        lis.append('<li>%s <span class="ch-tag">%s</span></li>' % (inline("[[%s]]" % s), esc(short)))
    cs = re.findall(r"\[\[[^\[\]]+\]\]", cases_md)
    tk.append('<li class="task" id="task-%d"><h3>%s</h3><ol class="task-steps">%s</ol>%s</li>' % (
        i, inline(task.rstrip(".")), "".join(lis),
        ('<p class="task-cases"><span class="label">See it done</span> %s</p>' % " ".join(inline(c) for c in cs)) if cs else ""))
out["TASKS"] = "\n".join(tk)
out["TASK_INTRO"] = inline(TASK_INTRO)
out["N_TASK"] = str(len(TASKS))

import base64
out["HRC_LOGO"] = "data:image/png;base64," + base64.b64encode((SRC / "assets/hrc-logo-web.png").read_bytes()).decode("ascii")

tpl = (SRC / "template.html").read_text()
for k, v in out.items():
    assert "<!--@%s-->" % k in tpl, k
    tpl = tpl.replace("<!--@%s-->" % k, v)
left = re.findall(r"<!--@\w+-->", tpl)
assert not left, left
(ROOT / "site/index.html").write_text(tpl)

# ---------- verify ----------
cite = r'https?://searchresearch1\.blogspot\.com/\d{4}/\d{2}/[^\s)"\'<>\]]+\.html|https?://(?:www\.)?bellingcat\.com/[^\s)"\'<>\]]+|https?://(?:www\.)?osintme\.com/[^\s)"\'<>\]]+|https?://(?:www\.)?dutchosintguy\.com/[^\s)"\'<>\]]+|https?://(?:www\.)?ohchr\.org/[^\s)"\'<>\]]+|https?://(?:www\.)?(?:techpolicy\.press|blog\.witness\.org)/[^\s)"\'<>\]]+|https?://global\.oup\.com/[^\s)"\'<>\]]+|https?://institute\.aljazeera\.net/[^\s)"\'<>\]]+'
a, b = Counter(re.findall(cite, MD)), Counter(re.findall(cite, tpl))
missing = a - b
print("citations: source %d (%d unique), page %d (%d unique), missing %d" % (sum(a.values()), len(a), sum(b.values()), len(b), sum(missing.values())))
assert not missing, missing

body_html = re.sub(r"<(script|style)[\s\S]*?</\1>", " ", tpl)
page_txt = html.unescape(re.sub(r"<[^>]+>", " ", body_html))
words = lambda s: Counter(re.findall(r"[A-Za-z0-9À-ž']+", s.lower()))
src_txt = re.sub(r"\((https?://[^)\s]+)\)", " ", MD)
lost = words(src_txt) - words(page_txt)
print("techniques %d, tool notes %d, cases %d; source words %d; words not carried: %d %s" % (N_TECH, N_TOOL, N_CASE, sum(words(src_txt).values()), sum(lost.values()), dict(lost)))
print("cases in the case-study format: %d of %d%s" % (N_CASE - N_OLD, N_CASE, "" if not N_OLD else "; %d still in the old format (ALLOW_OLD_SCHEMA is on)" % N_OLD))
for gone in ("<textarea", 'class="guess', "step-btn", "solvedN", "Case closed", "sg.guess", "aria-controls=\"case-"):
    assert gone not in tpl, "quiz leftovers on the page: " + gone
assert tpl.count('<article class="case"') == N_CASE and tpl.count('class="cs cs-search"') == N_CASE
assert tpl.count('class="cs cs-answer"') + sum(1 for c in BOOK for k in c["cases"] if not k["answer"]) == N_CASE
print("bytes", len(tpl.encode()))
