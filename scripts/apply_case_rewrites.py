"""Apply distilled/case_rewrites/NN.md into distilled/lessons.md, replacing each old case block.

Refuses to run unless every case passes lint and has a recheck verdict of "pass"
(pass --allow NN,NN to apply cases the lead has signed off by hand).
Backs up lessons.md to distilled/backups/ first. Stops if any old link would be dropped.
"""
import datetime, json, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / "distilled/case_rewrites"
LESSONS = ROOT / "distilled/lessons.md"
allow = set()
if "--allow" in sys.argv:
    allow = set(sys.argv[sys.argv.index("--allow") + 1].split(","))

manifest = json.load(open(DIR / "manifest.json"))
lint = subprocess.run([sys.executable, "-I", str(ROOT / "scripts/check_case_rewrites.py")], capture_output=True, text=True)
if lint.returncode:
    sys.exit("lint failed:\n" + lint.stdout)

problems = []
for c in manifest:
    nn = c["nn"]
    rc = DIR / ("%s.recheck.json" % nn)
    verdict = json.load(open(rc)).get("verdict") if rc.exists() else None
    if verdict != "pass" and nn not in allow:
        problems.append("%s: recheck %s" % (nn, verdict or "missing"))
if problems:
    sys.exit("not applying:\n  " + "\n  ".join(problems))

text = LESSONS.read_text()
backup = ROOT / "distilled/backups" / ("lessons.%s.md" % datetime.datetime.now().strftime("%Y%m%d-%H%M%S"))
backup.parent.mkdir(exist_ok=True)
shutil.copy2(LESSONS, backup)

link = r"\((https?://[^)\s]+)\)"
for c in manifest:
    nn, old = c["nn"], c["block"]
    new = (DIR / ("%s.md" % nn)).read_text().strip()
    assert text.count(old) == 1, "%s: old block not found exactly once" % nn
    dropped = set(re.findall(link, old)) - set(re.findall(link, new))
    if dropped:
        sys.exit("%s drops links %s; lessons.md unchanged (backup at %s)" % (nn, sorted(dropped), backup))
    text = text.replace(old, new)
    t_old = re.match(r"- \*\*Case: (.+?)\*\*", old).group(1)
    t_new = re.match(r"- \*\*Case: (.+?)\*\*", new).group(1)
    print("%s  %4d -> %4d words  %s%s" % (nn, len(old.split()), len(new.split()), t_new,
                                         "" if t_new == t_old else "   (was: %s)" % t_old))
LESSONS.write_text(text)
print("applied 24 cases; backup at", backup.relative_to(ROOT))
