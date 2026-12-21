#!/usr/bin/env python3
"""Backward citation snowballing: newer papers -> the older papers they cite.

  python3 tools/crawl_refs.py --seeds arXiv:2610.00451 ... --forward arXiv:2409.06662 \
      --depth 2 --out tools/cache/candidates.json

1. (optional) --forward: recent (>= --forward-year) papers citing the hub papers
   become extra seeds, so the crawl starts from the newest work.
2. Each round fetches the reference lists of the relevant papers found so far
   (Semantic Scholar batch API, 100 papers per request) and keeps the cited
   papers whose titles match the topic filter. `cited_by` records who cited it,
   so papers cited by many recent works rank first during curation.
"""
import argparse, json, os, re, sys, time, urllib.request, urllib.error

BATCH = "https://api.semanticscholar.org/graph/v1/paper/batch?fields="
META = "title,year,externalIds,venue,citationCount,publicationDate"
HUMAN = r"human|body|people|person|pose|smpl|motion|avatar|athlet|biomech|gait|musc|whole-body|mesh recovery|hmr|mocap|motion capture|humanoid|character"
TOPIC = (r"video|monocular|4d|temporal|world|global|trajector|camera|in the wild|"
         r"contact|force|dynamic|physic|torque|ground reaction|grf|pressure|musc|biomech|"
         r"plausib|simulat|foot|skat|penetrat|gravity|inertia|recover|reconstruct|captur|estimat|track|dataset|benchmark")

def post(fields, ids, tries=12):
    body = json.dumps({"ids": ids}).encode()
    for k in range(tries):
        try:
            req = urllib.request.Request(BATCH + fields, data=body,
                                         headers={"Content-Type": "application/json", "User-Agent": "lit-crawler"})
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(4 + 3 * k); continue
            raise
        except Exception:
            time.sleep(4 + 3 * k)
    raise RuntimeError("batch failed")

def relevant(t):
    t = (t or "").lower()
    return bool(re.search(HUMAN, t)) and bool(re.search(TOPIC, t))

def fetch(ids, fields, cache_dir, tag):
    """returns {id: record}; caches each record by the id we asked with."""
    out, todo = {}, []
    for i in ids:
        f = os.path.join(cache_dir, tag + "_" + re.sub(r"[^\w.-]", "_", i) + ".json")
        if os.path.exists(f): out[i] = json.load(open(f))
        else: todo.append(i)
    for s in range(0, len(todo), 100):
        chunk = todo[s:s + 100]
        res = post(fields, chunk)
        for i, r in zip(chunk, res):
            out[i] = r
            json.dump(r, open(os.path.join(cache_dir, tag + "_" + re.sub(r"[^\w.-]", "_", i) + ".json"), "w"))
        print(f"  {tag}: fetched {s + len(chunk)}/{len(todo)}", file=sys.stderr)
        time.sleep(1.5)
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", nargs="+", required=True)
    ap.add_argument("--forward", nargs="*", default=[])
    ap.add_argument("--forward-year", type=int, default=2025)
    ap.add_argument("--depth", type=int, default=2)
    ap.add_argument("--min-year", type=int, default=2015)
    ap.add_argument("--out", default="tools/cache/candidates.json")
    ap.add_argument("--cache", default="tools/cache/s2")
    a = ap.parse_args()
    os.makedirs(a.cache, exist_ok=True)
    papers = {}

    def add(r, citer=None, **kw):
        pid = r.get("paperId")
        if not pid: return False
        new = pid not in papers
        p = papers.setdefault(pid, {k: r.get(k) for k in META.split(",") + ["paperId"]})
        p.setdefault("cited_by", [])
        if citer and citer not in p["cited_by"]: p["cited_by"].append(citer)
        p.update(kw)
        return new

    frontier = []
    for i, r in fetch(a.seeds, META, a.cache, "meta").items():
        if r: add(r, seed=True); frontier.append(r["paperId"])
        else: print("seed not found", i, file=sys.stderr)

    if a.forward:
        hubs = fetch(a.forward, "paperId,title,citations.title,citations.year,citations.externalIds,citations.venue,citations.citationCount,citations.publicationDate", a.cache, "cite")
        for h, r in hubs.items():
            n = 0
            for c in (r or {}).get("citations") or []:
                if relevant(c.get("title")) and (c.get("year") or 0) >= a.forward_year:
                    if add(c, seed=True, via_forward=h): frontier.append(c["paperId"]); n += 1
            print(f"forward {h}: {len((r or {}).get('citations') or [])} citers, +{n} recent seeds", file=sys.stderr)

    for d in range(a.depth):
        refs = fetch(frontier, "paperId,references.paperId,references.title,references.year,references.externalIds,references.venue,references.citationCount,references.publicationDate", a.cache, "refs")
        nxt = []
        for pid, r in refs.items():
            for c in (r or {}).get("references") or []:
                if relevant(c.get("title")) and (c.get("year") or 0) >= a.min_year:
                    if add(c, citer=pid): nxt.append(c["paperId"])
                elif c.get("paperId") in papers:
                    add(c, citer=pid)
        print(f"depth {d}: frontier {len(frontier)} -> +{len(nxt)} new, total {len(papers)}", file=sys.stderr)
        frontier = nxt
        json.dump(papers, open(a.out, "w"), indent=1)
    json.dump(papers, open(a.out, "w"), indent=1)
    print(len(papers), "candidates ->", a.out)

if __name__ == "__main__":
    main()
