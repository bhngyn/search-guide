"""Check that rewritten text keeps the facts of the old text.

python3 -I scripts/check_carryover.py cases [NN ...]   # distilled/case_studies/NN.md vs case NN in the pre-narrative backup
python3 -I scripts/check_carryover.py audit             # distilled/audit/out/*.md vs distilled/audit/src/*.md

Reports, per item: URLs lost (hard failure), search queries / numbers / capitalised names missing (flags for review).
Exit code 1 if any URL is lost or a structure count differs.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OLD = ROOT / "distilled/backups/lessons.md.bak-20261203-pre-narrative"
URL = re.compile(r"\]\((https?://[^)\s]+)\)")
NUM = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?")
QUERY = re.compile(r"`[^`]+`|(?<!\])\[[^\]\(\)]+\](?!\()")
CAPS = re.compile(r"\b[A-Z][a-zA-Z'’-]{2,}(?:\s+[A-Z][a-zA-Z'’-]+)*")
STOP = set("The This That These Those When Where What Which Who Why How Then Than They Their There Each Every Before After Russell He She It Its In On At For From With Without By Of And But Or Not No Yes One Two Three Four Five Six Seven Eight Nine Ten Answer Lesson Case Path First Key Hint Today Since Some Many Most All Other Another Both Only Also Even So Search Use If A An Read Check Find Look Ask Do Is Are Was Were Be Note Keep Start".split())


def facts(t):
    urls = set(URL.findall(t))
    nums = {n.replace(",", "") for n in NUM.findall(t)}
    qs = {q.strip() for q in QUERY.findall(t)}
    caps = {c for c in CAPS.findall(t) if c.split()[0] not in STOP}
    return urls, nums, qs, caps


def compare(name, old, new):
    ou, on, oq, oc = facts(old)
    nu, nn, nq, nc = facts(new)
    low = new.lower()
    lost_u = ou - nu
    miss_n = sorted(on - nn, key=lambda s: (len(s), s))
    miss_q = sorted(q for q in oq - nq if q.strip("`[]").lower() not in low)
    miss_c = sorted(c for c in oc - nc if c.lower() not in low)
    ow, nw = len(old.split()), len(new.split())
    print("== %s  words %d -> %d (%+d%%)" % (name, ow, nw, round(100 * (nw - ow) / max(ow, 1))))
    for label, items in (("URL LOST", sorted(lost_u)), ("numbers missing", miss_n), ("queries missing", miss_q), ("names missing", miss_c)):
        if items:
            print("  %s: %s" % (label, " | ".join(items)))
    return not lost_u


def old_cases():
    md = OLD.read_text()
    out = []
    for blk in re.split(r"(?m)^### ", md):
        if blk.startswith("Worked cases"):
            body = blk.split("\n", 1)[1]
            out += ["- **Case: " + c for c in re.split(r"(?m)^- \*\*Case: ", body)[1:]]
    assert len(out) == 24, len(out)
    return out


def struct(t):
    return dict(
        techniques=len(re.findall(r"(?m)^\*\*[^*]+\*\*", t)),
        tools=len(re.findall(r"(?m)^- \*\*", t)),
        chips=sorted(re.findall(r"\[(still works|changed|gone|unverified)\]", t)),
        numbered=len(re.findall(r"(?m)^\d+\. ", t)),
        headings=re.findall(r"(?m)^#+ .*$", t),
    )


def main():
    mode, args = sys.argv[1], sys.argv[2:]
    ok = True
    if mode == "cases":
        olds = old_cases()
        nums = args or sorted(p.stem for p in (ROOT / "distilled/case_studies").glob("[0-9][0-9].md"))
        for n in nums:
            new = (ROOT / ("distilled/case_studies/%s.md" % n)).read_text()
            ok &= compare("case " + n, olds[int(n) - 1], new)
    else:
        for src in sorted((ROOT / "distilled/audit/src").glob("*.md")):
            out = ROOT / "distilled/audit/out" / src.name
            if not out.exists():
                print("== %s  MISSING" % src.stem)
                ok = False
                continue
            o, n = src.read_text(), out.read_text()
            ok &= compare(src.stem, o, n)
            so, sn = struct(o), struct(n)
            for k in so:
                if so[k] != sn[k]:
                    ok = False
                    print("  STRUCTURE %s: %s -> %s" % (k, so[k], sn[k]))
    sys.exit(0 if ok else 1)


main()
