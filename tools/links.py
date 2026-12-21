#!/usr/bin/env python3
"""data/papers.json -> fill missing arXiv ids (arXiv title search), then
code / project links from (1) arXiv abstract+comments, (2) Hugging Face papers API."""
import json, re, sys, time, urllib.request, urllib.parse
import xml.etree.ElementTree as ET
sys.path.insert(0, "tools")
from enrich import links, NS

def http(url, tries=5):
    for k in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "lit-crawler"}), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            time.sleep(4 * (k + 1))
        except Exception:
            time.sleep(4 * (k + 1))

import difflib
norm = lambda s: re.sub(r"[^a-z0-9]", "", (s or "").lower().replace("&", "and"))
same = lambda a, b: difflib.SequenceMatcher(None, norm(a), norm(b)).ratio() > 0.9
R = json.load(open("data/papers.json"))

for r in R:
    if r.get("arxiv") or not r.get("title"): continue
    words = re.sub(r"[^\w\s-]", " ", r["title"]).split()[:6]
    q = "https://export.arxiv.org/api/query?max_results=5&search_query=" + urllib.parse.quote("ti:\"" + " ".join(words) + "\"")
    x = http(q); time.sleep(3.2)
    if not x: continue
    for e in ET.fromstring(x).findall("a:entry", NS):
        t = " ".join(e.find("a:title", NS).text.split())
        if same(t, r["title"]):
            r["arxiv"] = re.sub(r"v\d+$", "", e.find("a:id", NS).text.rsplit("/abs/", 1)[-1]); print("found arXiv", r["short"], r["arxiv"], file=sys.stderr); break

ids = [r["arxiv"] for r in R if r.get("arxiv")]
meta = {}
for s in range(0, len(ids), 40):
    x = http("https://export.arxiv.org/api/query?max_results=100&id_list=" + ",".join(ids[s:s + 40])); time.sleep(3.2)
    for e in ET.fromstring(x).findall("a:entry", NS):
        aid = re.sub(r"v\d+$", "", e.find("a:id", NS).text.rsplit("/abs/", 1)[-1])
        summ = " ".join((e.find("a:summary", NS).text or "").split())
        c = e.find("x:comment", NS); c = " ".join(c.text.split()) if c is not None and c.text else ""
        meta[aid] = dict(atitle=" ".join(e.find("a:title", NS).text.split()), abstract=summ, comment=c)
json.dump(meta, open("tools/cache/arxiv_meta.json", "w"), indent=1)

for r in R:
    a = r.get("arxiv"); m = meta.get(a, {})
    if a and m and len(r["title"].split()) < 3:
        r["title"] = m["atitle"]
    if a and m and not same(m["atitle"], r["title"]):
        print("TITLE MISMATCH", r["short"], a, m["atitle"][:60], "|", r["title"][:60], file=sys.stderr)
    code, web = links(m.get("abstract", "") + " " + m.get("comment", ""))
    if a:
        h = http(f"https://huggingface.co/api/papers/{a}"); time.sleep(0.3)
        if h:
            h = json.loads(h)
            if h.get("githubRepo"): code = [h["githubRepo"]] + code
            if h.get("projectPage"): web = [h["projectPage"]] + web
    r["code"] = list(dict.fromkeys(c.rstrip("/").removesuffix(".git") for c in code))[:1]
    r["web"] = list(dict.fromkeys(w.rstrip("/") for w in web))[:1]
    r["abstract"] = m.get("abstract", "")
json.dump(R, open("data/papers.json", "w"), indent=1, ensure_ascii=False)
print("arXiv", sum(1 for r in R if r.get("arxiv")), "code", sum(1 for r in R if r["code"]), "web", sum(1 for r in R if r["web"]), "of", len(R))
