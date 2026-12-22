# Changelog

## 0.7.0 — 2026-12-22

- Added 17 carefully selected open-source or author-declared public-domain scripts and utilities from 15 public, non-archived upstream repositories. The index now contains 322 resources in the existing 26 categories; all 305 earlier links are preserved.
- Screened 32 candidate repositories (30 public and non-archived, two unavailable in the GitHub metadata check). Checked selected upstream README capabilities, license terms or identifiers, default-branch commit metadata, and the source headers of three individual Didier Stevens scripts. Recency is a signal, not a maintenance guarantee; no code or forensic samples were downloaded for execution.
- Expanded local log and web-access analysis, SQL-based processing of evidence exports, JSON/YAML comparison, warning-list and URL/IOC triage, IP prefix consolidation, offline Windows artifact parsing, static PDF triage, encoded-string extraction and fuzzy file comparison, and YARA rule parsing.
- Deferred projects with explicit alpha/beta/experimental status, declared lack of maintenance, conflicting license metadata, unverified licensing, overlapping functionality, or unnecessary proprietary/bundled-tool dependencies. The screening notes are recorded separately from the original spreadsheet backlog in REVIEW.md.
- Checked category membership, Markdown link format, normalized URL uniqueness and existing link preservation. This is a documentary assessment, not an execution test, security audit, or guarantee of compatibility. Optional remote lookups must be disabled for sensitive evidence.

## 0.6.0 — 2026-12-22

- Reoriented the atlas toward small open-source scripts, command-line utilities and automation libraries that reduce repetitive SOC/DFIR work, rather than adding proprietary vendor products or documentation.
- Added 23 public, non-archived upstream repositories with documented open-source licensing; the main index now contains 305 resources in 26 categories. License identifiers are shown beside the new entries.
- Introduced an analyst workflow category for local CSV and JSON processing (jq, Miller and csvkit) and expanded IOC normalization, MISP integration, evidence hashing, offline EVTX conversion and recovery, Windows and Linux artifact parsing, email extraction, network evidence and Sigma workflows.
- Selected specific executable tools from established open-source projects rather than adding additional generic project indexes. Excluded source-available projects without an open-source license, ambiguous licenses, collections requiring proprietary bundled binaries, and platforms that add unnecessary complexity.
- Checked upstream repository metadata, README capabilities, license terms or identifiers, normalized URL uniqueness and existing reference preservation. This is a documentary review, not code execution, security audit, or compatibility validation. Optional external enrichment should be disabled for sensitive evidence.
- Preserved prior supporting documentation and the review backlog; no new vendor product references were added.

## 0.5.0 — 2026-12-22

- Added 43 individually reviewed primary-source references; the index now contains 282 resources in 25 categories, retaining every earlier catalog entry.
- Reviewed the 121-reference backlog for scope and provenance. Addressed 33 references: recovered original publisher/author pages, selected one newer book edition, substituted official documentation for unresolved originals, and consolidated duplicate or older-edition references. Editorially excluded 17 low-value or out-of-scope entries; 71 remain pending with original spreadsheet row provenance retained.
- Recovered CCN-CERT incident management guides, CrowdStrike's incident tracker, Arsenal Recon BitLocker research, Velociraptor SRUM research, NIST's forensic tool catalog and foundational DFIR bibliography from publishers or authors. Historical editions are explicitly labelled.
- Added official endpoint, cloud and SOC documentation for Windows Event Forwarding, audit events, PowerShell, VSS, Google SecOps parsing, Cloud Armor, Apigee, Rapid7 InsightIDR, Microsoft Defender XDR, Purview and Okta. Added official alternatives where the original entry could not be recovered.
- Checked selected public pages and redirects, edition metadata, link format, normalized URL uniqueness and queue reconciliation. Fortinet and ENISA references remain pending where direct verification was unavailable. No binaries, samples or restricted shared documents were downloaded, executed or redistributed; link validation is not operational or legal validation.
- Kept the simple categorized README format and four-file repository structure.

## 0.4.0 — 2026-12-22

- Added 62 individually selected references from original standards bodies, government agencies, product documentation and upstream forensic projects; the main list now contains 239 resources in 25 categories.
- Added dedicated Linux/Unix, macOS/mobile, containers/Kubernetes, and SOC platforms/log normalization sections.
- Expanded Windows event logs, identity, email authentication (including RFC 9989 and RFC 9990), network/cloud investigations, threat intelligence and digital evidence validation.
- Prioritized official telemetry references for Microsoft Defender, Entra ID, Google Security Operations, Cloud Armor, Splunk Enterprise Security, ArcSight CEF, OCSF and related platforms. Version-specific references are labelled where relevant.
- Retrieved the selected publisher or project pages and checked metadata for new GitHub repositories. This is a link and relevance review, not exhaustive tool testing, license review, or a guarantee of current compatibility. Unconfirmed candidates were left out.
- Kept a single categorized README with one-sentence descriptions and preserved the existing review queue.

## 0.3.0 — 2026-12-22

- Added 27 carefully selected links to official standards, publisher documentation, defensive open-source tools, and research datasets.
- Expanded SOC investigations: Sigma, ATT&CK detection strategies, Defender XDR, Entra ID, Google Security Operations, AWS and Google Cloud logs, network telemetry, and threat intelligence.
- Kept a single categorized README with one-sentence descriptions, plus the review queue.

## 0.2.0 — 2026-12-22

- Structural and editorial audit of all 273 original records and 291 resource rows.
- Attempted retrieval of 191 textual websites: 123 pages returned (including generic pages and redirects); 68 retrievals were inconclusive. Checked public metadata for all 32 distinct GitHub repositories. Repository and web retrieval results are not exhaustive content or safety reviews.
- Checked redirects and adopted matching publisher migrations; replaced malformed WhatsApp Web link with publisher article, normalized renamed GitHub repositories, and marked archived or superseded resources.
- Added official successor references: NIST SP 800-61 Rev. 3 and Volatility 3.
- Consolidated four duplicate or reference-only records; all 291 source rows remain represented in the audit. Retained 269 distinct historical records.
- Main list includes 150 links after editorial selection; 121 original records remain in the review queue (not recommended as verified).
- Simplified the repository to the categorized README, review queue, changelog and VERSION; previous structured catalog and import scripts remain in Git history.
- No files, binaries, malware samples, credentials, or restricted sharing URLs downloaded or executed. Direct archives, URL shorteners, selected social/sample links and file references were not automatically fetched. No exhaustive HTTP-status, license, or maintenance guarantee.

## 0.1.0 — 2026-12-22

- Imported the initial source into a 21-category catalog, deduplicated exact links and retained source row provenance.
