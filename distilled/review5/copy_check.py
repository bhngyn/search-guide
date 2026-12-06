"""Find runs of 8+ words shared between each guide item and its local cited sources.
Usage: python3 -I distilled/review5/copy_check.py  -> distilled/review5/copy_runs.md"""
import pathlib, re, subprocess
ROOT = pathlib.Path(__file__).resolve().parents[2]
CACHE = pathlib.Path("/tmp/claude-0/s/131051985448/scratchpad/pdftxt")
N = 8
def words(s):
    s = s.lower().replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.findall(r"[a-z0-9']+", s)
def text_of(path):
    p = ROOT / path
    if not p.exists(): return ""
    if p.suffix == ".pdf":
        c = CACHE / (p.stem + ".txt")
        if not c.exists():
            subprocess.run(["pdftotext", str(p), str(c)], capture_output=True)
        return c.read_text(errors="ignore") if c.exists() else ""
    return p.read_text(errors="ignore")
out, n = [], 0
for f in sorted((ROOT / "distilled/review5/slices").glob("s*.md")):
    for blk in f.read_text().split("\n### ")[0:]:
        m = re.match(r"(?:### )?L(\d+)", blk)
        if not m or "SOURCES:" not in blk: continue
        body, srcs = blk.split("SOURCES:", 1)
        body = re.sub(r"\]\([^)]*\)", "]", body)          # drop URLs
        body = re.sub(r"\[[^\]]*, (19|20)\d\d[^\]]*\]", "", body)  # drop citation labels
        bw = words(body)
        paths = set(re.findall(r"-> ((?:data|distilled)/\S+)", srcs))
        grams = {}
        for path in paths:
            sw = words(text_of(path))
            for i in range(len(sw) - N + 1):
                grams.setdefault(" ".join(sw[i:i + N]), path)
        hits, i = [], 0
        while i <= len(bw) - N:
            g = " ".join(bw[i:i + N])
            if g in grams:
                j = i + N
                while j < len(bw) and " ".join(bw[j - N + 1:j + 1]) in grams: j += 1
                hits.append((" ".join(bw[i:j]), grams[g])); i = j
            else: i += 1
        for h, p in hits:
            if len(h.split()) >= N and not re.search(r'"', h):
                out.append("L%s | %d words | %s | %s" % (m.group(1), len(h.split()), h, p)); n += 1
(ROOT / "distilled/review5/copy_runs.md").write_text("\n".join(out) + "\n")
print(n, "runs")
