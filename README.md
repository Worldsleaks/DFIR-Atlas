# DFIR Atlas

**A curated, searchable knowledge base for Digital Forensics and Incident Response.**

[![Version](https://img.shields.io/badge/version-0.1.0-blue)](VERSION)
[![Catalog validation](https://github.com/Worldsleaks/DFIR-Atlas/actions/workflows/validate.yml/badge.svg)](https://github.com/Worldsleaks/DFIR-Atlas/actions/workflows/validate.yml)

An independent resource index for SOC analysts, incident responders, forensic practitioners and learners. Start with a discipline, find the relevant technical references, and follow the original authors' resources.

## Explore the atlas

**273 catalog records** from 291 resource rows, organized into 21 categories.

| Investigate | Respond | Learn |
| --- | --- | --- |
| [Evidence acquisition](docs/acquisition.md) | [Incident response](docs/incident-response.md) | [Fundamentals & standards](docs/fundamentals.md) |
| [Memory & live forensics](docs/memory.md) | [Cloud & virtualization](docs/cloud.md) | [Training & exercises](docs/training.md) |
| [Windows artifacts](docs/windows.md) | [Network forensics](docs/network.md) | [CTFs & challenges](docs/ctf.md) |
| [Filesystems & carving](docs/filesystems.md) | [Email & BEC forensics](docs/email.md) | [Books](docs/books.md) |
| [Timelines & timestamps](docs/timelines.md) | [Reporting & expert testimony](docs/reporting.md) | [Tools & distributions](docs/tools.md) |

[**Browse all 21 categories →**](docs/index.md)

## Data and search

- [Machine-readable JSON](data/catalog.json) — canonical, versioned catalog with aliases, categories and source provenance.
- [CSV export](data/catalog.csv) — spreadsheet-friendly view.
- [Import and quality report](docs/quality.md) — what was migrated, deduplicated and held for review.

Search locally with Python 3 (no dependencies):

```bash
python scripts/catalog.py search "SRUM"
python scripts/catalog.py search "volatility" --category memory
python scripts/catalog.py validate
```

Search via GitHub using the links above, or integrate the JSON catalog into your own defensive tools.

## Project direction

- **0.1.0** — initial catalog, structured data and validation.
- **0.2.0** — review link health, original publishers, legacy tools and access restrictions.
- **0.3.0** — richer tags and practical learning paths.
- **0.4.0** — searchable static website with filters.
- **1.0.0** — documented update and contribution workflow, reviewed content and public release.

## Provenance and responsible use

Initial references were indexed from *Incident Response - DFIR Rooted 2025*, tab *Hoja 1*. Titles are retained as source metadata; links point to original publishers. The original worksheet URL and potentially restricted share URLs are not republished. DFIR Atlas is an independent index, not an official RootedCon or vendor project. The underlying resources belong to their respective authors; no third-party presentations, forensic images, binaries or article contents are redistributed.

Imported links are **not verified** for availability, safety, currency or licensing. Use forensic samples and tools only on authorized systems or isolated labs. Treat unknown binaries, malware samples, archives and external links as untrusted.

[Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)
