#!/usr/bin/env python3
"""Import the supplied Rooted 2025 export. No URL is fetched or executed."""
import argparse
import csv
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

# Source-specific row boundaries (one-based, matching source spreadsheet).
SECTIONS = [
 (2, "training", "Slides"), (8, "fundamentals", "Case studies"),
 (12, "acquisition", "Disk acquisition"), (24, "memory", "Live forensics"),
 (41, "filesystems", "Filesystems and carving"), (57, "filesystems", "MFT"),
 (66, "timelines", "Time and timelines"), (80, "windows", "Registry"),
 (89, "windows", "Event logs"), (103, "windows", "Prefetch"),
 (111, "windows", "Recycle bin"), (117, "browsers", "Browser forensics"),
 (132, "email", "Email forensics"), (145, "windows", "MRU"),
 (151, "windows", "USB"), (159, "windows", "SRUM"),
 (166, "metadata", "Metadata"), (177, "network", "Network forensics"),
 (189, "cloud", "Cloud and virtualization"), (207, "antiforensics", "Anti-forensics (defensive analysis)"),
 (216, "reporting", "Reporting and expert witness"), (224, "windows", "Advanced Windows DFIR"),
 (251, "applications", "Application and remote access forensics"),
 (263, "books", "Essential books"), (265, "books", "Essential books"),
 (282, "career", "Career"), (288, "fundamentals", "Standards and core references"),
 (296, "community", "Community"), (303, "tools", "Live distributions and tools"),
 (315, "training", "Training and exercises"), (325, "ctf", "Forensic challenges"),
 (343, "career", "Certifications"), (351, "incident-response", "Incident response"),
 (380, "books", "Incident response books"), (386, "ctf", "Forensic challenges"),
 (395, "tools", "DFIR tools"),
]
HEADERS = {1,6,24,41,57,66,80,89,103,111,117,132,145,151,159,166,177,189,207,216,224,251,263,265,282,288,296,303,315,325,343,351,380,386,395}
SHARING_DOMAINS = {"drive.google.com", "docs.google.com", "sansorg.egnyte.com"}
URL_RE = re.compile(r'https?://[^\s,]+')

def classify(raw):
    """Return sanitized URL and import state, preserving all ordinary resources."""
    if not raw:
        return None, "no_link"
    if raw.lower().startswith("see ") and not URL_RE.search(raw):
        return None, "reference_only"
    candidates = URL_RE.findall(raw)
    if not candidates and raw.startswith("www."):
        candidates = ["https://" + raw]
    if not candidates:
        return None, "malformed"
    # Accept a repeated exact link in a cell, not a list of unrelated URL candidates.
    distinct = list(dict.fromkeys(candidates))
    if len(distinct) != 1 or (" " in raw.strip() and not raw.lower().startswith("see ")):
        return None, "malformed"
    url = distinct[0]
    try:
        p = urlsplit(url)
        if p.scheme not in {"https", "http"} or not p.hostname or p.username or p.password:
            return None, "malformed"
        if p.hostname.lower() in SHARING_DOMAINS or p.hostname.lower().endswith(".egnyte.com"):
            return None, "access_review"
        if not re.fullmatch(r"[a-zA-Z0-9.-]+", p.hostname) or not "." in p.hostname:
            return None, "malformed"
        # Normalize only hostname/case and empty root path. Keep query/fragment intact.
        url = urlunsplit((p.scheme.lower(), p.netloc.lower(), p.path or "/", p.query, p.fragment))
        return url, "unverified"
    except ValueError:
        return None, "malformed"

def import_rows(rows):
    groups = {}
    source_count = 0
    side_duplicates = 0
    for i, row in enumerate(rows, 1):
        a,b = (list(row)+["",""])[:2]
        title, raw = str(a).strip(), str(b).strip()
        if not title or i in HEADERS:
            continue
        category, section = next((cat,sub) for start,cat,sub in reversed(SECTIONS) if start <= i)
        url, status = classify(raw)
        # Exact normalized URL is the shared reference; separate titles remain searchable aliases.
        # Non-link rows remain unique: no speculative deduplication / access grant.
        key = f"url:{url}" if url else f"source-row:{i}"
        resource_id = hashlib.sha256(key.encode()).hexdigest()[:16]
        entry = groups.setdefault(key, {"id":resource_id,"title":title,"aliases":[],"url":url,
            "status":status,"categories":[],"sections":[],"source_rows":[]})
        if title != entry["title"] and title not in entry["aliases"]:
            entry["aliases"].append(title)
        if category not in entry["categories"]:
            entry["categories"].append(category)
        if section not in entry["sections"]:
            entry["sections"].append(section)
        entry["source_rows"].append(i)
        source_count += 1
        side_duplicates += sum(1 for c in row[2:] if str(c).strip())
    return {"schema_version":1,"version":"0.1.0","source":{
        "title":"Incident Response - DFIR Rooted 2025","tab":"Hoja 1",
        "import_date":"2026-12-22","last_source_row":402,
        "resource_rows":source_count,"redundant_side_cells":side_duplicates,
        "note":"Source row numbers are one-based; sharing links are withheld pending permission review."
        },"resources":list(groups.values())}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("export", type=Path, help="Local TSV export of the original sheet")
    parser.add_argument("--out",type=Path,default=Path("data/catalog.json"))
    args=parser.parse_args()
    with args.export.open(encoding="utf-8-sig",newline="") as stream:
        result=import_rows(csv.reader(stream,delimiter="\t"))
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"Imported {result['source']['resource_rows']} source rows as {len(result['resources'])} catalog records")

if __name__ == "__main__":
    main()
