"""Splice converted case studies into distilled/lessons.md.

For each distilled/case_studies/NN.md that exists, replace case NN (counted in
the order the cases appear in lessons.md, 01 to 24) with that file's block.

Usage:
    python3 -I scripts/splice_cases.py            # splice every NN.md found
    python3 -I scripts/splice_cases.py 03 07      # splice only these
    python3 -I scripts/splice_cases.py --check    # validate only, write nothing

Before writing, every block is validated against the five-field case-study
format (distilled/CASE_STUDY_BRIEF.md) and compared with the case it replaces:
the title and every link must carry over. Any error stops the run and leaves
lessons.md unchanged. Dropped numbers and large changes in length are printed
as warnings for a person to review. lessons.md is backed up to
distilled/backups/ with a timestamp before it is rewritten.

The comparison uses the fact-checked six-field text in
distilled/backups/lessons.md.bak-20261203-pre-narrative when that file exists,
so re-running the splice on an already converted case still checks it against
the original.
"""
import datetime, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LESSONS = ROOT / "distilled/lessons.md"
DIR = ROOT / "distilled/case_studies"
ORIGINAL = ROOT / "distilled/backups/lessons.md.bak-20261203-pre-narrative"
N_CASES = 24

FIELDS = ["The question", "The obvious approach", "How the search went", "The answer", "The lesson"]
KEY = "**Key step:**"
LINK = r"\[[^\]]+\]\((https?://[^)\s]+)\)"
HEAD = r"^- \*\*Case: (.+?)\*\* \((.+)\)\s*$"


def blocks(text):
    """Return [(start, end)] for each case block in lessons.md, in order.

    A block runs from its '- **Case:' line to the last non-blank line before
    the next case or the next heading.
    """
    starts = [m.start() for m in re.finditer(r"^- \*\*Case: ", text, flags=re.M)]
    out = []
    for i, a in enumerate(starts):
        nxt = re.compile(r"^(- \*\*Case: |#)", flags=re.M).search(text, a + 1)
        b = nxt.start() if nxt else len(text)
        out.append((a, a + len(text[a:b].rstrip())))
    return out


def numbers(s):
    s = re.sub(r"\((https?://[^)\s]+)\)", " ", s)      # not the digits inside URLs
    s = re.sub(r"^  \d+\. ", "", s, flags=re.M)         # not the step numbers
    return set(re.findall(r"\d[\d,.]*\d|\d", s))


def validate(nn, new):
    """Return a list of format errors for one case block."""
    err = []
    lines = new.split("\n")
    head = re.match(HEAD, lines[0])
    if not head:
        return ["first line is not '- **Case: Title** (source links)'"]
    if not re.search(LINK, head.group(2)):
        err.append("header has no source link")
    fields, steps, cur = {}, [], None
    for ln in lines[1:]:
        fm = re.match(r"- \*(.+?):\*\s*(.*)$", ln)
        sm = re.match(r"  (\d+)\. (.+)$", ln)
        if fm:
            cur = fm.group(1)
            if cur in fields:
                err.append("field appears twice: " + cur)
            fields[cur] = fm.group(2).strip()
        elif sm and cur == "How the search went":
            steps.append((int(sm.group(1)), sm.group(2).strip()))
        else:
            err.append("unexpected line: %r" % ln[:70])
    if list(fields) != FIELDS:
        err.append("fields must be exactly %s, in that order; found %s" % (FIELDS, list(fields)))
        return err
    if fields["How the search went"]:
        err.append("'How the search went' line must be empty; the steps go in the numbered list under it")
    for k in FIELDS:
        if k != "How the search went" and not fields[k]:
            err.append("empty field: " + k)
    if len(steps) < 4:
        err.append("fewer than 4 steps")
    if [n for n, _ in steps] != list(range(1, len(steps) + 1)):
        err.append("steps are not numbered 1, 2, 3, ...")
    n_key = sum(s.startswith(KEY) for _, s in steps)
    if n_key != 1 or new.count(KEY) != 1:
        err.append("exactly one step must start with %s (found %d at a step start, %d in the block)" % (KEY, n_key, new.count(KEY)))
    if "**Answer" in new:
        err.append("'**Answer:**' marker found; the answer goes in '- *The answer:*'")
    for word in ("Hint:", "Key move:", "First instinct"):
        if word in new:
            err.append("old field name left in the text: " + word)
    body = re.sub(LINK, " ", new.replace(KEY, ""))
    body = re.sub(r"`[^`]*`|\[[^\]]*\]", " ", body)       # queries may contain a * wildcard
    body = re.sub(r"\*\*Case: .+?\*\*", " ", body)
    body = re.sub(r"^- \*[^*]+:\*", " ", body, flags=re.M)
    body = re.sub(r"\*([^*\n]+)\*", r"\1", body)        # paired italics
    if "*" in body:
        err.append("stray or unpaired * in the text")
    return err


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    check_only = "--check" in sys.argv
    files = sorted(p for p in DIR.glob("[0-9][0-9].md") if not args or p.stem in args)
    missing = sorted(set(args) - {p.stem for p in files})
    if missing:
        sys.exit("no such case study file: " + ", ".join(missing))
    if not files:
        sys.exit("nothing to splice: no NN.md files in " + str(DIR.relative_to(ROOT)))

    text = LESSONS.read_text()
    spans = blocks(text)
    if len(spans) != N_CASES:
        sys.exit("expected %d cases in lessons.md, found %d" % (N_CASES, len(spans)))
    orig = None
    if ORIGINAL.exists():
        ot = ORIGINAL.read_text()
        orig = [ot[a:b] for a, b in blocks(ot)]
        if len(orig) != N_CASES:
            orig = None

    plan, failed = [], False
    for p in files:
        nn = p.stem
        i = int(nn) - 1
        if not 0 <= i < N_CASES:
            sys.exit("%s: case number out of range" % nn)
        new = p.read_text().strip("\n")
        current = text[spans[i][0]:spans[i][1]]
        ref = orig[i] if orig else current
        errs = validate(nn, new)
        t_new = re.match(HEAD, new.split("\n")[0])
        t_ref = re.match(HEAD, ref.split("\n")[0]).group(1)
        t_cur = re.match(HEAD, current.split("\n")[0]).group(1)
        if t_new and t_new.group(1) not in (t_ref, t_cur):
            errs.append("title %r does not match case %s in lessons.md (%r); wrong file number?" % (t_new.group(1), nn, t_cur))
        dropped = sorted(set(re.findall(LINK, ref)) - set(re.findall(LINK, new)))
        if dropped:
            errs.append("drops links: " + ", ".join(dropped))
        added = sorted(set(re.findall(LINK, new)) - set(re.findall(LINK, ref)))
        if added:
            errs.append("adds links that the original case did not have: " + ", ".join(added))
        warns = []
        lost = sorted(numbers(ref) - numbers(new))
        if lost:
            warns.append("numbers in the original that are not in the new text: " + ", ".join(lost))
        gained = sorted(numbers(new) - numbers(ref))
        if gained:
            warns.append("numbers in the new text that are not in the original: " + ", ".join(gained))
        w_ref, w_new = len(ref.split()), len(new.split())
        if w_new < 0.85 * w_ref or w_new > 1.2 * w_ref:
            warns.append("length changed a lot: %d -> %d words" % (w_ref, w_new))
        status = "ERROR" if errs else ("same" if new == current else "ok")
        print("%s  %-5s %4d -> %4d words  %s" % (nn, status, w_ref, w_new, t_cur))
        for e in errs:
            print("      error: " + e)
        for w in warns:
            print("      warning: " + w)
        failed = failed or bool(errs)
        plan.append((i, new, new != current))

    if failed:
        sys.exit("errors found; lessons.md unchanged")
    todo = [(i, new) for i, new, changed in plan if changed]
    if check_only or not todo:
        print("checked %d case(s); %s" % (len(plan), "nothing written (--check)" if check_only else "lessons.md already up to date"))
        return

    backup = ROOT / "distilled/backups" / ("lessons.%s.pre-splice.md" % datetime.datetime.now().strftime("%Y%m%d-%H%M%S"))
    backup.parent.mkdir(exist_ok=True)
    shutil.copy2(LESSONS, backup)
    out = text
    for i, new in sorted(todo, reverse=True):   # last case first, so earlier offsets stay valid
        a, b = spans[i]
        out = out[:a] + new + out[b:]
    # nothing outside the replaced blocks may change
    after = blocks(out)
    assert len(after) == N_CASES
    changed = {i for i, _ in todo}
    for i in range(N_CASES):
        got = out[after[i][0]:after[i][1]]
        want = dict(todo)[i] if i in changed else text[spans[i][0]:spans[i][1]]
        assert got == want, "case %02d did not come out as expected; lessons.md unchanged" % (i + 1)
    assert re.sub(r"\s+", " ", "".join(_outside(out, after))) == re.sub(r"\s+", " ", "".join(_outside(text, spans))), "text outside the cases changed"
    LESSONS.write_text(out)
    print("spliced %d case(s) into lessons.md; backup at %s" % (len(todo), backup.relative_to(ROOT)))
    print("now run: python3 -I site/src/build.py && python3 -I scripts/check_citations.py distilled/lessons.md site/index.html")


def _outside(text, spans):
    pos = 0
    for a, b in spans:
        yield text[pos:a]
        pos = b
    yield text[pos:]


if __name__ == "__main__":
    main()
