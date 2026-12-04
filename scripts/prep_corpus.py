"""Clean post HTML to text, classify posts, pair answers with challenges, and cut reading batches.

Inputs:  data/posts.json (from fetch_posts.py)
Outputs: data/text/<id>.txt, data/index.json, data/batches/batch_NN.json
Usage:   python3 -I scripts/prep_corpus.py
"""
import json, re, html, pathlib, difflib

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "data"
BATCH_CHARS = 240_000  # ~60k tokens of post text per reading agent

def to_text(h):
    h = re.sub(r'(?is)<(script|style).*?</\1>', '', h)
    h = re.sub(r'(?is)<a\s[^>]*href="([^"]+)"[^>]*>(.*?)</a>', r'\2 [\1]', h)  # keep link targets
    h = re.sub(r'(?i)<br\s*/?>|</p>|</div>|</h\d>|</li>|</tr>', '\n', h)
    t = html.unescape(re.sub(r'<[^>]+>', '', h))
    return re.sub(r'\n\s*\n+', '\n\n', re.sub(r'[ \t\xa0]+', ' ', t)).strip()

def kind(title):
    s = title.lower()
    if re.match(r'\s*(answer|answers|solution)\b', s) or re.search(r'\banswer[s]?\s*(to|:|-)', s):
        return "answer"
    if re.search(r'challenge|search\s*quiz', s):
        return "challenge"
    return "other"

def core(title):
    s = re.sub(r'(?i)^.*?(answer[s]?|challenge)\s*(\([^)]*\))?\s*[:\-–]?', '', title)
    return re.sub(r'[^a-z0-9 ]', '', s.lower()).strip()

def main():
    posts = json.loads((D / "posts.json").read_text())
    (D / "text").mkdir(exist_ok=True)
    idx = []
    for p in posts:
        t = to_text(p["html"])
        (D / "text" / f"{p['id']}.txt").write_text(f"TITLE: {p['title']}\nDATE: {p['published'][:10]}\nURL: {p['url']}\n\n{t}\n")
        idx.append({k: p[k] for k in ("id", "published", "title", "url")} | {"kind": kind(p["title"]), "chars": len(t)})
    # pair each answer with the most similar challenge posted within the previous 60 days
    chal = [i for i in idx if i["kind"] == "challenge"]
    for a in (i for i in idx if i["kind"] == "answer"):
        best, score = None, 0.0
        for c in chal:
            if c["published"] < a["published"] and (int(a["published"][:4]) - int(c["published"][:4])) <= 1:
                gap = (__import__("datetime").date.fromisoformat(a["published"][:10]) -
                       __import__("datetime").date.fromisoformat(c["published"][:10])).days
                if 0 <= gap <= 60:
                    r = difflib.SequenceMatcher(None, core(a["title"]), core(c["title"])).ratio() - gap / 600
                    if r > score:
                        best, score = c, r
        a["challenge_id"] = best["id"] if best and score > 0.25 else None
    (D / "index.json").write_text(json.dumps(idx, indent=1, ensure_ascii=False))
    # batches: answers + others (challenges are read via their paired answer, which restates them)
    bdir = D / "batches"; bdir.mkdir(exist_ok=True)
    for f in bdir.glob("*.json"): f.unlink()
    todo = [i for i in idx if i["kind"] != "challenge" or not any(a.get("challenge_id") == i["id"] for a in idx)]
    batches, cur, size = [], [], 0
    for i in todo:
        if cur and size + i["chars"] > BATCH_CHARS:
            batches.append(cur); cur, size = [], 0
        cur.append(i["id"]); size += i["chars"]
    batches.append(cur)
    for n, b in enumerate(batches, 1):
        (bdir / f"batch_{n:02d}.json").write_text(json.dumps(b))
    from collections import Counter
    print(Counter(i["kind"] for i in idx), "paired:", sum(1 for i in idx if i.get("challenge_id")),
          "| to read:", len(todo), "posts,", sum(i["chars"] for i in todo) // 4, "tokens,", len(batches), "batches")

if __name__ == "__main__":
    main()
