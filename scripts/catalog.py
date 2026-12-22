#!/usr/bin/env python3
"""Validate, search and render the public catalog without external dependencies."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit
from import_rooted import SHARING_DOMAINS

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = {
    "fundamentals":"Fundamentals & standards","acquisition":"Evidence acquisition","memory":"Memory & live forensics",
    "filesystems":"Filesystems & carving","timelines":"Timelines & timestamps","windows":"Windows artifacts",
    "browsers":"Browser forensics","email":"Email & BEC forensics","metadata":"File metadata",
    "network":"Network forensics","cloud":"Cloud & virtualization","antiforensics":"Anti-forensics (defensive analysis)",
    "reporting":"Reporting & expert testimony","applications":"Applications & remote access","incident-response":"Incident response",
    "books":"Books","career":"Career & certifications","community":"Community","tools":"Tools & distributions",
    "training":"Training & exercises","ctf":"CTFs & challenges",
}
STATUSES={"unverified","access_review","no_link","reference_only","malformed"}

def read_catalog():
    return json.loads((ROOT/"data/catalog.json").read_text(encoding="utf-8"))

def validate(data):
    assert data["schema_version"] == 1
    assert data["version"] == (ROOT/"VERSION").read_text().strip()
    ids, urls, rows = set(),set(),set()
    for r in data["resources"]:
        assert r["id"] not in ids, r
        ids.add(r["id"])
        assert r["title"].strip() and r["status"] in STATUSES, r
        assert r["categories"] and set(r["categories"]) <= CATEGORIES.keys(), r
        assert r["sections"] and r["source_rows"], r
        assert len(r["source_rows"]) == len(set(r["source_rows"]))
        assert rows.isdisjoint(r["source_rows"]), r
        rows.update(r["source_rows"])
        if r["url"]:
            p=urlsplit(r["url"])
            assert r["status"]=="unverified" and p.scheme in {"http","https"} and p.hostname
            assert p.hostname not in SHARING_DOMAINS and not p.hostname.endswith(".egnyte.com")
            assert not p.username and not p.password
            assert r["url"] not in urls, r
            urls.add(r["url"])
        else:
            assert r["status"]!="unverified"
    assert len(rows)==data["source"]["resource_rows"], "Source row accounting mismatch"
    return Counter(r["status"] for r in data["resources"])

def md(s):
    return s.replace("\\","\\\\").replace("[","\\[").replace("]","\\]").replace("|","\\|").replace("<","&lt;").replace(">","&gt;")

def csv_safe(s):
    return "'"+s if s.startswith(("=","+","-","@","\t","\r")) else s

def outputs(data):
    resources=data["resources"]
    counts=validate(data)
    for category,label in CATEGORIES.items():
        subset=[r for r in resources if category in r["categories"]]
        lines=[f"# {label}","",f"{len(subset)} catalog records. Links are imported references, not verified endorsements.","",
               "[Back to catalog](../README.md)",""]
        for r in subset:
            title=md(r["title"])
            target=f"[{title}](<{r['url']}>)" if r["url"] else f"**{title}**"
            extra=f" — {r['status'].replace('_',' ')}" if r["status"]!="unverified" else ""
            aliases=f" · Also indexed as: {', '.join(md(a) for a in r['aliases'])}" if r["aliases"] else ""
            lines.append(f"- {target}{extra}{aliases}")
        yield ROOT/"docs"/(category+".md"), "\n".join(lines)+"\n"
    index=["# Catalog index","","| Category | Records |","| --- | ---: |"]
    index += [f"| [{label}]({category}.md) | {sum(category in r['categories'] for r in resources)} |" for category,label in CATEGORIES.items()]
    index += ["","A resource can belong to multiple categories, so category counts overlap.","",
              "## Import status","",f"- Source resource rows: {data['source']['resource_rows']}",
              f"- Unique catalog records: {len(resources)}"]
    index += [f"- {k}: {v}" for k,v in sorted(counts.items())]
    yield ROOT/"docs"/"index.md","\n".join(index)+"\n"
    from io import StringIO
    out=StringIO(newline="")
    writer=csv.writer(out,lineterminator="\n")
    writer.writerow(["id","title","aliases","url","status","categories","sections","source_rows"])
    for r in resources:
        writer.writerow([csv_safe(str(x)) for x in [r["id"],r["title"],"; ".join(r["aliases"]),r["url"] or "",r["status"],"; ".join(r["categories"]),"; ".join(r["sections"]),"; ".join(map(str,r["source_rows"]))]])
    yield ROOT/"data"/"catalog.csv",out.getvalue()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="command",required=True)
    sub.add_parser("validate")
    gen=sub.add_parser("render")
    gen.add_argument("--check",action="store_true")
    search=sub.add_parser("search")
    search.add_argument("query")
    search.add_argument("--category",choices=CATEGORIES)
    args=parser.parse_args()
    data=read_catalog()
    counts=validate(data)
    if args.command=="validate":
        print(f"Valid: {len(data['resources'])} records; {dict(counts)}")
    elif args.command=="render":
        for path,content in outputs(data):
            if args.check:
                if not path.exists() or path.read_text(encoding="utf-8")!=content:
                    raise SystemExit(f"Generated file out of date: {path}")
            else:
                path.parent.mkdir(parents=True,exist_ok=True)
                path.write_text(content,encoding="utf-8")
    else:
        query=args.query.casefold()
        for r in data["resources"]:
            if args.category and args.category not in r["categories"]:
                continue
            if query in " ".join([r["title"],*r["aliases"],*r["sections"],r["url"] or ""]).casefold():
                print(f"{r['title']} | {r['status']} | {r['url'] or '(no public link)'}")

if __name__=="__main__":
    main()
