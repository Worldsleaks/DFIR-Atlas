# Import quality report — 0.1.0

## Source

Incident Response - DFIR Rooted 2025, tab Hoja 1. Imported on 2026-12-22 from the provided TSV export, cross-checked against the live populated A/B cells of the worksheet (rows 1–402). No discrepancies in those values after trimming surrounding whitespace.

## Accounting

| Item | Count |
| --- | ---: |
| Non-empty source rows | 326 |
| Metadata and section headers | 35 |
| Resource rows | 291 |
| Unique catalog records | 273 |
| Duplicate resource rows consolidated | 18 |
| Additional duplicate cells in the network section omitted | 21 |
| Public-link records (not verified online) | 243 |
| Sharing links withheld pending permission review | 10 |
| Records without a supplied URL | 17 |
| Reference-only entries | 2 |
| Malformed link | 1 |

Every resource row appears in exactly one record's `source_rows`. Exact HTTP(S) references are consolidated after trimming surrounding whitespace and normalizing hostname case and root paths; related titles remain aliases. Multiple categories remain attached to the same reference. Different paths, query strings, protocols and fragments are not assumed equivalent.

The attached extra columns repeat the three network tools; they were not treated as distinct resources. One bare hostname was normalized to an HTTPS candidate, without a reachability claim. Two cells containing an identical repeated URL were reduced to one link. Malformed links and access-controlled sharing links are deliberately withheld: the original data remains in the source spreadsheet, and the public catalog retains titles and row numbers so they can be reviewed.

## Remaining checks

- Online link availability and redirects.
- Whether linked resources are still maintained, superseded or deprecated.
- Authorization to publish sharing URLs and the worksheet itself.
- Rights and licenses of external material.
- Enrich taxonomy with platform, resource type, language, and reviewed status.

No files at linked destinations were downloaded, accessed, or executed. Network reachability is intentionally not checked by the importer or CI.

The importer uses row boundaries specific to this source edition. A reorganized spreadsheet must have its section map reviewed before reuse.
