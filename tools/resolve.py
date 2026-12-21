#!/usr/bin/env python3
"""selection.tsv + crawl pool -> data/papers.json (ids, year, venue)."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from crawl_refs import post

pool = json.load(open("tools/cache/candidates.json"))
rows, need = [], []
for ln in open("tools/selection.tsv"):
    if ln.startswith("#") or not ln.strip(): continue
    sec, short, key, star = (ln.rstrip("\n").split("\t") + [""])[:4]
    r = {"section": sec, "short": short, "star": star == "*"}
    if key.startswith("t:"):
        m = [p for p in pool.values() if p.get("title") and re.search(key[2:], p["title"])]
        m.sort(key=lambda p: (-(len(p.get("cited_by", []))), -(p.get("citationCount") or 0)))
        if not m: print("NO MATCH", short, key, file=sys.stderr); continue
        if len(m) > 1: print("multi", short, "->", [x["title"][:50] for x in m[:3]], file=sys.stderr)
        p = m[0]
        r.update(title=p["title"], year=p.get("year"), venue=p.get("venue"), ext=p.get("externalIds") or {})
    else:
        r["lookup"] = key.replace("arXiv:", "ARXIV:").replace("doi:", "DOI:")
        need.append(r)
    rows.append(r)
if need:
    res = post("title,year,venue,externalIds", [r["lookup"] for r in need])
    for r, p in zip(need, res):
        if not p: print("S2 MISS", r["short"], r["lookup"], file=sys.stderr); r["title"] = None; continue
        r.update(title=p["title"], year=p.get("year"), venue=p.get("venue"), ext=p.get("externalIds") or {})
for r in rows:
    ex = r.pop("ext", {}) or {}
    r["arxiv"] = ex.get("ArXiv"); r["doi"] = ex.get("DOI")
    r.pop("lookup", None)
os.makedirs("data", exist_ok=True)
json.dump(rows, open("data/papers.json", "w"), indent=1, ensure_ascii=False)
print(len(rows), "rows;", sum(1 for r in rows if r.get("arxiv")), "with arXiv;", sum(1 for r in rows if not r.get("title")), "unresolved")
