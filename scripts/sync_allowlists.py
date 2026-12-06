"""Merge the committed per-review allowlists (distilled/**/allowlist_*.json) into data/<name>_sources.json.

data/ is git-ignored, so a fresh clone or another computer lacks the allowlists for sources added
on a branch. This script adds missing entries (matched by URL); it never deletes or rewrites existing ones.
Usage: python3 -I scripts/sync_allowlists.py [--dry-run]
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DRY = "--dry-run" in sys.argv
# URL substring -> allowlist name in data/
DOMAINS = [
    ("hapgood.us", "caulfield"), ("exposingtheinvisible.org", "tacticaltech"), ("datajournalism.com", "verificationhandbook"),
    ("eurojust.europa.eu", "eurojust"), ("leiden-guidelines.com", "leiden"),
    ("mnemonic.org", "mnemonic"), ("syrianarchive.org", "mnemonic"), ("yemeniarchive.org", "mnemonic"),
    ("sudanesearchive.org", "mnemonic"), ("ukrainianarchive.org", "mnemonic"),
    ("medium.com/quiztime", "quiztime"), ("nixintel.info", "quiztime"), ("digitaldigging.org", "digitaldigging"),
    ("gcjt.org", "dart"), ("firstdraftnews.org", "emh"), ("muradcode.com", "murad"),
    ("bellingcat.com", "bellingcat"), ("osintme.com", "osintme"), ("dutchosintguy.com", "dutchosintguy"),
    ("witness.org", "witness"), ("techpolicy.press", "witness"),
]
EXCLUDE = ("jinah",)  # user decisions: left out

added = {}
for f in sorted(ROOT.glob("distilled/**/allowlist_*.json")):
    for e in json.loads(f.read_text()):
        u = e["url"]
        if any(x in (u + e.get("title", "")).lower() for x in EXCLUDE):
            continue
        name = next((n for d, n in DOMAINS if d in u), None)
        if not name:
            print("no allowlist for", f.relative_to(ROOT), u)
            continue
        dest = ROOT / ("data/%s_sources.json" % name)
        cur = json.loads(dest.read_text()) if dest.exists() else []
        if any(c["url"] == u for c in cur) or any(c["url"] == u for c in added.get(name, [])):
            continue
        added.setdefault(name, []).append({k: e.get(k, "") for k in ("url", "title", "published", "licence") if k in e or k != "licence"})
for name, new in added.items():
    dest = ROOT / ("data/%s_sources.json" % name)
    cur = json.loads(dest.read_text()) if dest.exists() else []
    print("%s: +%d" % (name, len(new)))
    if not DRY:
        dest.parent.mkdir(exist_ok=True)
        dest.write_text(json.dumps(cur + new, indent=1, ensure_ascii=False))
if not added:
    print("all allowlists up to date")
