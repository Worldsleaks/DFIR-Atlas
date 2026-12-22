# Contributing to DFIR Atlas

Suggest an original public publisher URL, a concise descriptive title, one or more existing categories, and why the resource is relevant to defensive forensics or incident response.

- Prefer stable official links over URL shorteners and download mirrors.
- Respect authors' rights: index resources instead of uploading copyrighted material, private files, credentials, leaked data, or malware samples.
- Do not submit links requiring non-public access or containing sharing tokens.
- Report broken and obsolete links without replacing them with an unverified mirror.

Edit the canonical data in `data/catalog.json`, then run:

```bash
python scripts/catalog.py validate
python scripts/catalog.py render
python -m unittest discover -s tests -v
python scripts/catalog.py render --check
```

Keep IDs and provenance stable. Spreadsheet source rows document the original migration; any future additions will need an explicit additional-source provenance model rather than inventing worksheet row numbers. Related entries pointing to the same URL should retain distinct titles as aliases.
