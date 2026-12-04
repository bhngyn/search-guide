"""Download every SearchResearch blog post via the public Blogger JSON feed.

Writes data/raw/feed_<start>.json pages and data/posts.json (one record per post).
Usage: python3 -I scripts/fetch_posts.py
"""
import json, pathlib, time, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
FEED = "https://searchresearch1.blogspot.com/feeds/posts/default?alt=json&max-results={n}&start-index={s}"
PAGE = 150  # Blogger caps max-results at 150

def main():
    RAW.mkdir(parents=True, exist_ok=True)
    posts, start = [], 1
    while True:
        with urllib.request.urlopen(FEED.format(n=PAGE, s=start), timeout=60) as r:
            body = r.read()
        (RAW / f"feed_{start:05d}.json").write_bytes(body)
        entries = json.loads(body)["feed"].get("entry", [])
        if not entries:
            break
        for e in entries:
            link = next((l["href"] for l in e.get("link", []) if l.get("rel") == "alternate"), None)
            posts.append({
                "id": e["id"]["$t"].rsplit("-", 1)[-1],
                "published": e["published"]["$t"],
                "title": e["title"]["$t"],
                "url": link,
                "labels": [c["term"] for c in e.get("category", [])],
                "html": e.get("content", {}).get("$t", ""),
            })
        start += len(entries)
        time.sleep(1)
    posts.sort(key=lambda p: p["published"])
    (ROOT / "data" / "posts.json").write_text(json.dumps(posts, ensure_ascii=False, indent=1))
    print(f"{len(posts)} posts, {posts[0]['published'][:10]} .. {posts[-1]['published'][:10]}")

if __name__ == "__main__":
    main()
