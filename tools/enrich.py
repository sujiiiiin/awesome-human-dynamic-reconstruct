#!/usr/bin/env python3
"""Fetch abstract + comments for arXiv ids (arXiv API, 50 ids per call) and pull
project-page / code links out of them.

  python3 tools/enrich.py ids.txt tools/cache/arxiv_meta.json
"""
import json, os, re, sys, time, urllib.request
import xml.etree.ElementTree as ET

NS = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom"}
URL = re.compile(r"https?://[^\s,;)\]}>\"']+")

def links(text):
    code, web = [], []
    for u in URL.findall(text or ""):
        u = u.rstrip(".")
        if re.search(r"github\.com/[\w.-]+/[\w.-]+", u):
            code.append(re.search(r"https?://github\.com/[\w.-]+/[\w.-]+", u).group(0))
        elif re.search(r"github\.io|\.page|project|sites\.google|\.io/|\.ai/|huggingface", u):
            web.append(u)
    return list(dict.fromkeys(code)), list(dict.fromkeys(web))

def main(ids_file, out):
    ids = [l.strip() for l in open(ids_file) if l.strip()]
    meta = json.load(open(out)) if os.path.exists(out) else {}
    todo = [i for i in ids if i not in meta]
    for s in range(0, len(todo), 50):
        chunk = todo[s:s + 50]
        q = "https://export.arxiv.org/api/query?max_results=100&id_list=" + ",".join(chunk)
        for k in range(6):
            try:
                xml = urllib.request.urlopen(urllib.request.Request(q, headers={"User-Agent": "lit-crawler"}), timeout=60).read()
                break
            except Exception:
                time.sleep(5 * (k + 1))
        root = ET.fromstring(xml)
        for e in root.findall("a:entry", NS):
            aid = re.sub(r"v\d+$", "", e.find("a:id", NS).text.rsplit("/abs/", 1)[-1])
            summ = " ".join((e.find("a:summary", NS).text or "").split())
            com = e.find("x:comment", NS)
            com = " ".join(com.text.split()) if com is not None and com.text else ""
            code, web = links(summ + " " + com)
            meta[aid] = {"title": " ".join(e.find("a:title", NS).text.split()), "abstract": summ,
                         "comment": com, "code": code, "web": web,
                         "published": e.find("a:published", NS).text[:10]}
        json.dump(meta, open(out, "w"), indent=1)
        print(f"{s + len(chunk)}/{len(todo)}", file=sys.stderr)
        time.sleep(3.5)

if __name__ == "__main__":
    main(*sys.argv[1:])
