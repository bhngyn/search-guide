"""Lint distilled/case_rewrites/NN.md files. Usage: python3 -I scripts/check_case_rewrites.py [NN ...]
Exits non-zero if any hard check fails. Soft findings (style words, jargon) are printed as WARN."""
import ast, html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / "distilled/case_rewrites"
BUILD = (ROOT / "site/src/build.py").read_text()

# Reuse build.py's own parser and inline renderer, without running the build.
ns = {"re": re, "html": html, "esc": html.escape}
tree = ast.parse(BUILD)
for node in tree.body:
    if isinstance(node, ast.FunctionDef) and node.name in ("inline", "split_path", "parse_cases"):
        exec(compile(ast.Module([node], []), "build.py", "exec"), ns)
    if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") in ("STATUS", "LINK", "FIELDS"):
        exec(compile(ast.Module([node], []), "build.py", "exec"), ns)

posts = {p["url"] for p in json.load(open(ROOT / "data/posts.json"))}
manifest = {c["nn"]: c for c in json.load(open(DIR / "manifest.json"))}

MANNERED = ["turns out", "sure enough", "lo and behold", "the real story", "case closed", "not so fast",
            "here's the thing", "it's worth noting", "crucially", "tellingly", "aha", "eureka", "the plot",
            "little did", "as it happens", "a twist", "unravel", "delve", "journey", "tapestry", "sleuth",
            "smoking gun", "the catch", "the trick is", "voilà", "bingo", "puzzle piece", "mystery solved"]
GONE = ["Panoramio", "cache:", "related:", "Search by Image", "About this site", "Picasa", "Fusion Tables",
        "Google Reader", "phonebook", "Google+", "Translated foreign", "Timeline view", "num=100",
        "Yahoo Maps", "Find similar", "Images from the page", "Bard", "~"]
JARGON = ["EXIF", "WHOIS", "RDAP", "inter-library loan", "photosphere", "OCR", "metadata", "Serial Set",
          "ELA", "error level", "geotag", "OSINT", "finding aid", "WorldCat", "HathiTrust"]
LIMITS = {"The challenge": (40, 130), "First instinct (and why it stalls)": (40, 110), "Hint": (8, 40),
          "Key move": (25, 75), "Lesson": (20, 55)}


def words(s):
    return len(re.findall(r"[\w'’-]+", re.sub(r"\(https?://[^)]+\)", "", s)))


def check(nn):
    hard, soft = [], []
    f = DIR / ("%s.md" % nn)
    if not f.exists():
        return ["missing file"], []
    text = f.read_text().strip()
    lines = text.split("\n")
    if not lines[0].startswith("- **Case: "):
        hard.append("first line is not a case header")
    try:
        cases = ns["parse_cases"]("\n" + text + "\n")
    except Exception as e:  # noqa
        return ["parse_cases failed: %r" % (e,)], []
    if len(cases) != 1:
        return ["expected 1 case, got %d" % len(cases)], []
    c = cases[0]
    fl = c["f"]
    steps = fl["Path to the answer"]
    if not 4 <= len(steps) <= 7:
        hard.append("path has %d steps (need 4-7)" % len(steps))
    if "**Answer:**" not in steps[-1]:
        hard.append("last path step lacks **Answer:**")
    if re.search(r"^\s*- \*Path to the answer:\*\s*\(1\)", text, re.M):
        hard.append("path uses inline (1) form")
    for k, (lo, hi) in LIMITS.items():
        n = words(fl[k])
        if not lo <= n <= hi:
            soft.append("%s: %d words (target %d-%d)" % (k, n, lo, hi))
    for i, s in enumerate(steps, 1):
        if words(s) > 75:
            soft.append("path step %d: %d words" % (i, words(s)))
    total = words(text)
    if not 350 <= total <= 700:
        soft.append("total %d words (target ~400-580)" % total)
    # renders under build.py rules
    try:
        ns["inline"]("[x](https://a) " + c["src"])
        for k, v in fl.items():
            for part in (v if isinstance(v, list) else [v]):
                ns["inline"](part)
    except AssertionError as e:
        hard.append("inline() fails: %s" % str(e)[:120])
    # links
    links = re.findall(r"\((https://searchresearch1\.blogspot\.com/[^)\s]+)\)", text)
    for u in links:
        if u not in posts:
            hard.append("link not in corpus: %s" % u)
    old = set(manifest[nn]["urls"])
    head_links = set(re.findall(r"\((https://searchresearch1\.blogspot\.com/[^)\s]+)\)", lines[0]))
    if not old <= head_links:
        hard.append("header dropped links: %s" % sorted(old - head_links))
    # quotes
    for q in re.findall(r"[\"“]([^\"”]+)[\"”]", text):
        if len(q.split()) >= 15:
            hard.append("quote of %d words: %s..." % (len(q.split()), q[:50]))
    # style
    low = text.lower()
    for w in MANNERED:
        if re.search(r"\b%s\b" % re.escape(w), low):
            soft.append("mannered phrase: %r" % w)
    nonchal = "\n".join([fl["First instinct (and why it stalls)"], fl["Hint"], fl["Key move"], fl["Lesson"]] + steps)
    nonchal = re.sub(r"\[[^\]]*\]", "", nonchal)
    if "?" in nonchal:
        soft.append("question mark outside the challenge (rhetorical question?)")
    for g in GONE:
        if g in text:
            soft.append("gone/changed tool named: %r" % g)
    for j in JARGON:
        m = re.search(re.escape(j), text)
        if m:
            after = text[m.end():m.end() + 80]
            if not re.match(r"\s*(\(|,| is | are | means| -|—)", after):
                soft.append("jargon %r: check it is defined on first use" % j)
    return hard, soft


def main():
    nns = sys.argv[1:] or sorted(p.stem for p in DIR.glob("[0-9][0-9].md"))
    bad = 0
    for nn in nns:
        hard, soft = check(nn)
        status = "FAIL" if hard else "ok"
        bad += bool(hard)
        print("%s %s" % (nn, status))
        for h in hard:
            print("   HARD", h)
        for s in soft:
            print("   WARN", s)
    sys.exit(1 if bad else 0)


main()
