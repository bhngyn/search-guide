import pathlib
SRC = pathlib.Path('/Users/brian/Documents/search-guide/site/src')
p = SRC / 'build.py'
t = p.read_text()


def rep(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a))
    t = t.replace(a, b)


# tenth chapter
rep('''    ("Archives & the past", "archives", "Archives"),''', '''    ("Archives & the past", "archives", "Archives"),
    ("Collecting & preserving", "collecting", "Collecting"),''')
# chapters whose techniques moved elsewhere point the reader on (data-driven "see" line after the intro)
rep('''STATUS = ("still works", "changed", "gone", "unverified")''', '''STATUS = ("still works", "changed", "gone", "unverified")
CH_SEE = {
    "query": 'For the exact syntax of Google and X operators, see the <a href="#operators">search operators reference</a>.',
    "archives": 'For saving, hashing and preserving material as evidence, see <a href="#ch-collecting">Collecting &amp; preserving</a>.',
    "collecting": 'For finding old records, newspapers and historic imagery, see <a href="#ch-archives">Archives &amp; the past</a>.',
}
NO_OWN_CASES = {"collecting"}  # chapters allowed to have no worked cases of their own''')

# parse techniques with optional #### group headings
rep('''    techs = []
    for ln in sub["Techniques"].strip().split("\\n"):
        if not ln.strip():
            continue
        m = re.match(r"\\*\\*(.+?)\\*\\*\\s+(.+)$", ln)
        assert m, ln[:60]
        tail = re.search(r"((?:%s(?:;\\s*)?)+)\\s*$" % LINK, m.group(2))
        assert tail, ln[:60]
        techs.append((m.group(1), m.group(2)[: tail.start()].strip(), tail.group(1)))''', '''    techs, groups = [], []  # groups: [(name, [index into techs])]
    for ln in sub["Techniques"].strip().split("\\n"):
        if not ln.strip():
            continue
        g = re.match(r"^#### (.+)$", ln)
        if g:
            groups.append((g.group(1).strip(), []))
            continue
        m = re.match(r"\\*\\*(.+?)\\*\\*\\s+(.+)$", ln)
        assert m, ln[:60]
        tail = re.search(r"((?:%s(?:;\\s*)?)+)\\s*$" % LINK, m.group(2))
        assert tail, ln[:60]
        if not groups:
            groups.append(("", []))
        groups[-1][1].append(len(techs))
        techs.append((m.group(1), m.group(2)[: tail.start()].strip(), tail.group(1)))
    assert all(ix for _, ix in groups), (cid, "empty technique group")''')
rep('''    assert len(cases) >= 3, cid''', '''    assert len(cases) >= 3 or cid in NO_OWN_CASES, cid''')
rep('''    BOOK.append(dict(name=name, id=cid, short=short, intro=intro, techs=techs, cases=cases, tools=tools))''',
    '''    BOOK.append(dict(name=name, id=cid, short=short, intro=intro, techs=techs, groups=groups, cases=cases, tools=tools))''')

# render techniques inside their groups
rep('''    t = []
    for ti, (title, body, src) in enumerate(ch["techs"], 1):''', '''    t = []
    for ti, (title, body, src) in enumerate(ch["techs"], 1):
        gname = next((gn for gn, ix in ch["groups"] if ix and ix[0] == ti - 1), None)
        if gname is not None:
            if ti > 1:
                t.append("</div>")
            t.append('<div class="tg">' + ('<h5 class="tg-h">%s</h5>' % esc(gname) if gname else ""))''')
rep('''            % (tid, cid, inline(title.rstrip(".")), inline(body), used_html, srcs, tid)
        )''', '''            % (tid, cid, inline(title.rstrip(".")), inline(body), used_html, srcs, tid)
        )
    if t:
        t.append("</div>")''')

# derived cases: cases elsewhere whose "Techniques used" include this chapter's techniques
rep('''    picker.append('<div class="pgroup"><h4>%s</h4><ol>%s</ol></div>' % (esc(ch["short"]), "".join(pk)))''', '''    own = {"case-%02d" % (case_no - len(ch["cases"]) + k + 1) for k in range(len(ch["cases"]))}
    mine = {TECH_REF[norm_t(title)][0] for title, _, _ in ch["techs"]}
    derived = sorted({c for tid in mine for c in USED_IN.get(tid, [])} - own)
    if derived:
        pr.append('<li class="prac-also"><span class="label">%s</span> %s</li>' % (
            "Cases elsewhere that use these techniques" if pr else "Cases that use these techniques",
            " ".join('<a class="case-chip" href="#%s">Case %s</a>' % (k, k[5:]) for k in derived)))
    if pk:
        picker.append('<div class="pgroup"><h4>%s</h4><ol>%s</ol></div>' % (esc(ch["short"]), "".join(pk)))''')
rep('''('<p class="ch-see">For the exact syntax of Google and X operators, see the <a href="#operators">search operators reference</a>.</p>' if cid == "query" else "")''',
    '''('<p class="ch-see">%s</p>' % CH_SEE[cid] if cid in CH_SEE else "")''')
rep('''out["N_TECH"], out["N_TOOL"], out["N_CASE"] = str(N_TECH), str(N_TOOL), str(N_CASE)''',
    '''out["N_TECH"], out["N_TOOL"], out["N_CASE"] = str(N_TECH), str(N_TOOL), str(N_CASE)
out["N_CH"] = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"][len(BOOK)]''')
p.write_text(t)

a = SRC / 'art.py'
s = a.read_text()
old = '''    "people": _svg('''
assert s.count(old) == 1
s = s.replace(old, '''    "collecting": _svg('<path d="M7 27v13h34V27"/><path d="M7 27h10l3 5h8l3-5h10"/><path class="ac" d="M24 6v17M17 16l7 7 7-7"/>'),
''' + old)
a.write_text(s)

tp = SRC / 'template.html'
s = tp.read_text()
for a_, b_ in [
    ('techniques and <!--@N_TOOL--> dated tool notes in nine chapters.', 'techniques and <!--@N_TOOL--> dated tool notes in <!--@N_CH--> chapters.'),
    ('<p>The manual has nine chapters.', '<p>The manual has <!--@N_CH--> chapters.'),
    ('<option value="">All nine chapters</option>', '<option value="">All <!--@N_CH--> chapters</option>'),
    ('These are <!--@N_CASE--> real investigations, at least three for each chapter of the manual.', 'These are <!--@N_CASE--> real investigations. Each is filed under the chapter of the manual it shows best, and each chapter lists the cases that use its techniques.'),
    ('''.ch-see{margin:-14px 0 26px;font-size:1rem;color:var(--ink-2)}''', '''.ch-see{margin:-14px 0 26px;font-size:1rem;color:var(--ink-2)}
.tg + .tg{margin-top:22px}
.tg-h{font:600 .74rem/1.3 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--red-d);margin:0 0 4px;padding:6px 2px;border-bottom:1px solid var(--rule)}
.prac-also{flex-basis:100%;font-size:.95rem;margin-top:4px}
.prac-also .label{display:inline;margin-right:.5em}'''),
    ('''    var any=false;$$('.g-tech,.g-tool',c).forEach(function(g){var n=$$('.item:not([hidden])',g).length;g.hidden=!n;if(n)any=true;$('.count',g).textContent=n});''',
     '''    var any=false;$$('.g-tech,.g-tool',c).forEach(function(g){var n=$$('.item:not([hidden])',g).length;g.hidden=!n;if(n)any=true;$('.count',g).textContent=n});
    $$('.tg',c).forEach(function(g){g.hidden=!$$('.item:not([hidden])',g).length});''')]:
    assert s.count(a_) == 1, a_[:70]
    s = s.replace(a_, b_)
tp.write_text(s)
print('ok')
