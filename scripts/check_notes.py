"""Validate distilled/notes/batch_*.json against the corpus and merge into distilled/all_lessons.json.

Checks: JSON parses, every post id is in its batch and in data/posts.json, url matches, required fields present.
Usage: python3 -I scripts/check_notes.py
"""
import json, pathlib, collections

ROOT = pathlib.Path(__file__).resolve().parent.parent
posts = {p["id"]: p for p in json.loads((ROOT / "data/posts.json").read_text())}
CATS = {"query-formulation", "operators-and-filters", "image-and-video", "geolocation-and-maps",
        "verification-and-provenance", "archives-and-history", "people-and-organizations",
        "specialized-databases", "reading-and-sensemaking", "ai-assisted-search",
        "research-process-and-mindset", "other"}

def main():
    merged, problems, missing = [], [], []
    for b in sorted((ROOT / "data/batches").glob("batch_*.json")):
        nf = ROOT / "distilled/notes" / b.name
        if not nf.exists():
            missing.append(b.stem); continue
        want = set(json.loads(b.read_text()))
        try:
            notes = json.loads(nf.read_text())
        except Exception as e:
            problems.append(f"{b.stem}: bad JSON {e}"); continue
        for n in notes:
            pid = str(n.get("id"))
            if pid not in posts: problems.append(f"{b.stem}: unknown id {pid}"); continue
            if pid not in want: problems.append(f"{b.stem}: id {pid} not in batch")
            if n.get("url") != posts[pid]["url"]: n["url"] = posts[pid]["url"]
            n["date"] = posts[pid]["published"][:10]; n["title"] = posts[pid]["title"] or n.get("title", "")
            for l in n.get("lessons", []):
                if l.get("category") not in CATS: l["category"] = "other"
                if not l.get("strategy"): problems.append(f"{b.stem}: {pid} empty strategy")
            n["batch"] = b.stem
            merged.append(n)
    (ROOT / "distilled/all_lessons.json").write_text(json.dumps(merged, indent=1, ensure_ascii=False))
    ls = [l for n in merged for l in n.get("lessons", [])]
    print(f"posts kept {len(merged)}, lessons {len(ls)}, missing batches {missing}")
    print("relevance", collections.Counter(l.get("investigator_relevance") for l in ls))
    print("category", collections.Counter(l.get("category") for l in ls).most_common())
    print("problems", len(problems), *problems[:20], sep="\n  ")

if __name__ == "__main__":
    main()
