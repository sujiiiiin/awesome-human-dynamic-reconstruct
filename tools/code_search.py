#!/usr/bin/env python3
"""Fill missing code links: (1) GitHub links on the project page, (2) GitHub
search for repos mentioning the arXiv id, accepted only when the repo name
matches the paper's short name."""
import json, re, sys, time, urllib.request, urllib.parse
R = json.load(open("data/papers.json"))
UA = {"User-Agent": "lit-crawler"}
def get(url, accept=None):
    h = dict(UA)
    if accept: h["Accept"] = accept
    for k in range(4):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=30).read().decode("utf8", "ignore")
        except urllib.error.HTTPError as e:
            if e.code in (403, 429): time.sleep(30); continue
            return None
        except Exception:
            time.sleep(5)
nm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
SKIP = r"github\.com/(sindresorhus|[\w-]+/awesome|facebookresearch/detectron2|open-mmlab/mmcv|pytorch|nerfies|google/nerfies|vchoutas/smplx|[\w-]+/[\w-]+\.github\.io)"
for r in R:
    if r.get("code"): continue
    short = nm(r["short"].split()[0])
    for w in r.get("web", []):
        html = get(w) or ""
        cands = [c.rstrip("/").removesuffix(".git") for c in re.findall(r"https?://github\.com/[\w.-]+/[\w.-]+", html) if not re.search(SKIP, c, re.I)]
        cands = list(dict.fromkeys(cands))
        if cands:
            hit = [c for c in cands if short and short in nm(c.split("/")[-1])] or (cands if len(cands) == 1 else [])
            if hit: r["code"] = [hit[0]]; print("page", r["short"], hit[0], file=sys.stderr)
    if r.get("code") or not r.get("arxiv"): continue
    q = urllib.parse.quote(f'"{r["arxiv"]}" in:readme')
    js = get(f"https://api.github.com/search/repositories?q={q}&sort=stars&per_page=10", "application/vnd.github+json")
    time.sleep(7)
    for it in (json.loads(js).get("items", []) if js else []):
        name = nm(it["name"])
        if len(short) >= 3 and (short in name or name in short) and "awesome" not in name:
            r["code"] = [it["html_url"]]; print("search", r["short"], it["html_url"], file=sys.stderr); break
json.dump(R, open("data/papers.json", "w"), indent=1, ensure_ascii=False)
print("code", sum(1 for r in R if r.get("code")), "of", len(R))
