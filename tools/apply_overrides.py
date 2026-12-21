#!/usr/bin/env python3
"""tools/overrides.tsv -> data/papers.json; each URL must answer HTTP 200 first."""
import json, sys, urllib.request
def ok(u):
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 lit-crawler"})
        return urllib.request.urlopen(req, timeout=25).status == 200
    except Exception as e:
        print("  fail", u, getattr(e, "code", e), file=sys.stderr); return False
R = json.load(open("data/papers.json")); by = {r["short"]: r for r in R}
for ln in open("tools/overrides.tsv"):
    if ln.startswith("#") or not ln.strip(): continue
    short, field, url = ln.rstrip("\n").split("\t")
    if short not in by: print("unknown", short, file=sys.stderr); continue
    if url == "-": by[short][field] = []; continue
    if ok(url): by[short][field] = [url]; print("set", short, field, url, file=sys.stderr)
json.dump(R, open("data/papers.json", "w"), indent=1, ensure_ascii=False)
