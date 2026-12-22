# DFIR Atlas

Open-source scripts, command-line utilities and supporting references for digital forensics, incident response, SOC investigations and threat hunting.

**322 resources** · Updated 22 December 2026 · [Changelog](CHANGELOG.md) · [Resources pending review](REVIEW.md)

Links are indexed from original publishers and repositories. Historical or archived resources are marked; a successful page or repository check does not establish safety, maintenance, licensing or production compatibility. Use tools and datasets only on authorized systems or isolated labs.

## Analyst workflow scripts & utilities

- [jd](<https://github.com/josephburnett/jd>) *(MIT)* — Compare structured JSON or YAML exports to identify changes between investigation snapshots and configuration versions.
- [lnav](<https://github.com/tstack/lnav>) *(BSD-2-Clause)* — Navigate, correlate and filter local log files and JSON Lines by time, search patterns or SQLite expressions.
- [sqlite-utils](<https://github.com/simonw/sqlite-utils>) *(Apache-2.0)* — Query CSV, JSON and SQLite exports locally with SQL; use evidence copies or in-memory queries for transformations.
- [yq](<https://github.com/mikefarah/yq>) *(MIT)* — Query and transform YAML, JSON and other structured files for detection-rule and automation workflows; preserve original evidence.
- [csvkit](<https://github.com/wireservice/csvkit>) *(MIT)* — Command-line CSV utilities for inspecting headers, cleaning malformed rows, calculating statistics and transforming tabular exports.
- [jq](<https://github.com/jqlang/jq>) *(MIT)* — Filter, transform and aggregate JSON or JSONL security exports locally from the command line.
- [Miller](<https://github.com/johnkerl/miller>) *(BSD-2-Clause)* — Filter, join, deduplicate and summarize CSV, TSV and JSON records without a SIEM.

## Standards & fundamentals

- [ASD ACSC best practices for event logging and threat detection](<https://www.cyber.gov.au/publication/best-practices-for-event-logging-and-threat-detection>) — Government guidance for collecting, protecting and using security telemetry across enterprise and cloud environments.
- [NIST Computer Forensics Tool Testing (CFTT)](<https://www.nist.gov/itl/csd/secure-systems-and-applications/computer-forensics-tool-testing-program-cftt>) — NIST test methodologies and reports for evaluating forensic tool capabilities and limitations.
- [NIST Cybersecurity Framework 2.0](<https://csrc.nist.gov/pubs/cswp/29/the-nist-cybersecurity-framework-csf-20/final>) — Framework for governing and managing cybersecurity risk throughout the incident lifecycle.
- [NIST National Software Reference Library (NSRL)](<https://www.nist.gov/itl/csd/secure-systems-and-applications/national-software-reference-library-nsrl>) — Reference file hashes and metadata for distinguishing known software from other evidence.
- [NIST SP 800-86](<https://csrc.nist.gov/pubs/sp/800/86/final>) **(historical)** — NIST's 2006 forensic integration guide; useful foundations, not modern platform instructions.
- [RFC3227 - Guidelines for Evidence Collection and Archiving](<https://www.rfc-editor.org/info/rfc3227/>) **(historical)** — Historical RFC on evidence collection and archiving; supplement with current policy.

## Incident response

- [Curated list of IR resources](<https://github.com/meirwah/awesome-incident-response>) — Community index of incident response resources.
- [DFIR-IRIS](<https://github.com/dfir-iris/iris-web>) — Collaborative incident response case management and investigation platform.
- [FIRST CSIRT Services Framework 2.1](<https://www.first.org/standards/frameworks/csirts/csirt_services_framework_v2.1>) — Service taxonomy for organizing incident handling and security response team responsibilities.
- [IR Playbooks](<https://github.com/austinsonger/Incident-Playbook/blob/main/Playbooks/MITRE-ATTACK/Initial%20Access/T1133-Unauthorized-VPN-and-VDI-Access.md>) — Community incident response playbook example; adapt to authorized environments.
- [Microsoft Defender for Endpoint response actions](<https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts>) — Official guidance for authorized device response actions and their prerequisites.
- [NIST SP 800-61 Rev. 3](<https://csrc.nist.gov/pubs/sp/800/61/r3/final>) — Current NIST incident response recommendations aligned with CSF 2.0; supersedes Rev. 2.
- [NIST SP 800-61 Rev. 2](<https://csrc.nist.gov/pubs/sp/800/61/r2/final>) **(superseded)** — Superseded incident handling guide; use Revision 3 for current guidance.
- [CCN-CERT BP/20 — Cyber crisis management (2020)](<https://www.ccn-cert.cni.es/informes/informes-ccn-cert-publicos/5428-ccn-cert-bp-20-buenas-pra-cticas-en-la-gestio-n-de-cibercrisis-1/file.html>) — Spanish-language guidance on coordinating cybersecurity crises, communications and response responsibilities.
- [CCN-CERT BP/21 — Ransomware incident management (2021)](<https://www.ccn-cert.cni.es/informes/informes-ccn-cert-publicos/5867-ccn-cert-bp-21-gestion-de-incidentes-de-ransomware-1/file.html?idU=1>) — Spanish-language guide for preparing for and managing ransomware incidents.
- [CCN-STIC 817 — Cyber incident management (2020)](<https://www.ccn-cert.cni.es/series-ccn-stic/800-guia-esquema-nacional-de-seguridad/988-ccn-stic-817-gestion-de-ciberincidentes/file.html>) **(historical)** — Spanish National Security Framework incident management guidance from the 2020 edition; consult applicable current requirements.
- [CrowdStrike DFIR incident response tracker](<https://www.crowdstrike.com/en-us/blog/crowdstrike-releases-digital-forensics-and-incident-response-tracker/>) — Publisher introduction to a spreadsheet template for organizing investigation tasks, evidence and response activities.
- [Microsoft Defender XDR incident cases](<https://learn.microsoft.com/en-us/defender-xdr/investigate-incident-cases>) — Official guidance for reviewing correlated incidents and evidence in the Defender portal.
- [Microsoft Incident Response Reference Guide](<https://www.microsoft.com/en-us/download/details.aspx?id=103148>) — Microsoft's download page for preparing and coordinating technical, operational and communications activities during incidents.

## Evidence acquisition & triage

- [hashdeep](<https://github.com/jessek/hashdeep>) *(public-domain / GPL-2.0 code)* — Recursively hash evidence files and compare against known manifests; prefer SHA-256 for integrity checks and validate this legacy utility.
- [Arsenal Image Mounter](<https://arsenalrecon.com/downloads/>) — Mount disk images for forensic examination.
- [BitLocker for DFIR – Part II](<https://arsenalrecon.com/insights/bitlocker-for-dfir-part-ii>) — Technical discussion of BitLocker considerations during forensic collection.
- [CyLR](<https://github.com/orlikoski/CyLR>) — Collects common system artifacts for incident triage.
- [DFIR-ORC](<https://github.com/DFIR-ORC/dfir-orc>) — Windows forensic artifact collection framework, useful for repeatable triage.
- [GRR Rapid Response](<https://github.com/google/grr>) — Remote live forensic collection and investigation framework for authorized endpoints.
- [Guymager](<https://guymager.sourceforge.io/>) — Open-source graphical forensic disk imager.
- [KAPE](<https://www.kroll.com/en/publications/cyber/kroll-artifact-parser-extractor-kape>) — Targeted endpoint artifact collection and parsing.
- [KAPE Files](<https://github.com/EricZimmerman/KapeFiles>) — Community artifact collection targets and processing modules for KAPE.
- [Logicube cloner](<https://www.logicube.com/shop/category/forensics-solutions/>) — Commercial forensic disk imaging and duplication hardware.
- [osquery documentation](<https://osquery.readthedocs.io/en/stable/>) — Operating-system instrumentation using SQL-style queries for endpoint visibility and investigation.
- [Velociraptor](<https://docs.velociraptor.app/docs/overview/>) — Endpoint visibility, forensic artifact collection and response on authorized systems.
- [Why cloning SSD disks is hard](<https://blog.elcomsoft.com/2019/01/life-after-trim-using-factory-access-mode-for-imaging-ssd-drives/>) — Explains SSD TRIM and limitations for forensic imaging.
- [Wintriage](<https://www.securizame.com/wintriage-la-herramienta-de-triage-para-el-dfirer-en-windows/>) — Spanish introduction to Windows forensic triage with WinTriage.
- [BitLocker for DFIR – Part I](<https://arsenalrecon.com/insights/bitlocker-for-dfir-part-i>) — Arsenal Recon explains common BitLocker volume states and their implications for authorized evidence acquisition.
- [Microsoft BitLocker recovery overview](<https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/recovery-overview>) — Official recovery concepts and prerequisites relevant to handling authorized encrypted evidence.

## Memory forensics

- [AVML](<https://github.com/microsoft/avml>) — Portable volatile memory acquisition for Linux.
- [LiME](<https://github.com/jtsylve/LiME>) — Linux kernel memory acquisition module; validate kernel compatibility.
- [Volatility 3](<https://github.com/volatilityfoundation/volatility3>) — Modern memory forensic analysis framework and successor to Volatility 2.
- [WinPmem releases](<https://github.com/Velocidex/WinPmem/releases>) — Official WinPmem release list for Windows memory acquisition; verify driver compatibility.
- [How to analyze a VMware memory image with Volatility](<https://andreafortuna.org/2019/04/03/how-to-analyze-a-vmware-memory-image-with-volatility/>) **(historical)** — Historical example of analyzing VMware memory with Volatility.
- [Linux, Mac  & FreeBSD Volatility Profiles](<https://github.com/nixu-corp/volatility-profiles/tree/master/Linux>) **(historical)** — Legacy Volatility 2 profiles for supported operating systems.
- [Rekall](<https://github.com/google/rekall>) **(archived)** — Discontinued memory forensic framework useful for historical research.
- [Volatility 2](<https://github.com/volatilityfoundation/volatility>) **(archived)** — Original Volatility 2 memory analysis framework; archived, retain for legacy images.
- [Volatility Command reference](<https://github.com/volatilityfoundation/volatility/wiki/Command-Reference>) **(historical)** — Command reference for Volatility 2, not Volatility 3.
- [WinPmem v4.0 RC1](<https://github.com/Velocidex/WinPmem/releases/tag/v4.0.rc1>) **(historical)** — Historical WinPmem release candidate; consult the release list instead for current use.

## Filesystems, storage & file recovery

- [INDXParse](<https://github.com/williballenthin/INDXParse>) *(Apache-2.0)* — Python command-line scripts for examining NTFS index and MFT records, including filesystem timeline output.
- [analyzeMFT](<https://github.com/rowingdude/analyzeMFT>) — Python-based NTFS MFT parser.
- [bulk\_extractor](<https://github.com/simsong/bulk_extractor>) — Extracts features from disk images and raw data without relying on file systems.
- [Dissect](<https://github.com/fox-it/dissect>) — Framework for accessing and analyzing forensic artifacts from disk and file formats.
- [FAT32 overview](<http://ntfs.com/fat_systems.htm>) *(HTTP)* — Reference for FAT12, FAT16 and FAT32 structures.
- [File Signatures (aka magic bytes)](<https://en.wikipedia.org/wiki/List_of_file_signatures>) — Common file magic bytes for file identification and carving.
- [MFT structure](<http://ntfs.com/ntfs-mft.htm>) *(HTTP)* — Technical reference for the NTFS Master File Table.
- [MFTECmd](<https://github.com/EricZimmerman/MFTECmd>) — Parses NTFS Master File Table records.
- [NTFS overview](<http://ntfs.com/ntfs_basics.htm>) *(HTTP)* — Overview of NTFS file system structures and features.
- [One byte makes the difference](<https://unminioncurioso.blogspot.com/2019/05/dfir-one-byte-makes-difference-mft.html>) — Illustrative investigation of resident data in an MFT record.
- [PhotoRec](<https://www.cgsecurity.org/wiki/PhotoRec_ES>) — Spanish documentation for signature-based file recovery.
- [R-Studio](<https://www.r-studio.com/Data_Recovery_After_Reformat_NTFS.shtml>) — Discussion of recovering data from reformatted NTFS disks.
- [Rawcopy](<https://github.com/jschicht/RawCopy>) — Raw file copying utility for Windows forensic collection.
- [Recuva](<https://www.ccleaner.com/recuva>) — File recovery utility; work on copies to preserve evidence.
- [Scalpel](<https://github.com/sleuthkit/scalpel>) — File carving utility for recovering data from disk images.
- [TestDisk](<https://www.cgsecurity.org/wiki/Undelete_files_from_NTFS_with_TestDisk>) — TestDisk guide to recovering deleted NTFS files.

## Timelines & timestamps

- [Daylight saving time](<https://en.wikipedia.org/wiki/Daylight_saving_time>) — Reference for daylight-saving offsets in timeline interpretation.
- [GMT](<https://en.wikipedia.org/wiki/Greenwich_Mean_Time>) — Background on GMT and its relationship to time standards.
- [Let's talk about time](<https://osdfir.blogspot.com/2021/06/lets-talk-about-time.html>) — Discussion of time handling during digital forensic investigations.
- [MAC times in Windows Forensic Analysis](<https://andreafortuna.org/2017/10/06/macb-times-in-windows-forensic-analysis/>) — Explains Windows file timestamp semantics and their forensic interpretation.
- [Manual Identification of Suspect Computer Time Zone](<https://www.digital-detective.net/time-zone-identification/>) — Practical considerations for identifying a computer's configured time zone.
- [Plaso](<https://github.com/log2timeline/plaso>) — Extracts and normalizes forensic events into timelines.
- [Timesketch](<https://github.com/google/timesketch>) — Collaborative investigation and forensic timeline analysis platform.
- [UTC](<https://en.wikipedia.org/wiki/Coordinated_Universal_Time>) — Background on coordinated universal time for event normalization.

## Windows forensics

- [AppCompatCacheParser](<https://github.com/EricZimmerman/AppCompatCacheParser>) *(MIT)* — Parse ShimCache records from an offline SYSTEM hive into CSV; individual entries do not independently establish program execution.
- [LECmd](<https://github.com/EricZimmerman/LECmd>) *(MIT)* — Extract metadata from Windows LNK shortcut artifacts into CSV or JSON for file and user activity investigations.
- [RBCmd](<https://github.com/EricZimmerman/RBCmd>) *(MIT)* — Parse Windows Recycle Bin metadata and export original paths, deletion timestamps and sizes for investigation.
- [AmcacheParser](<https://github.com/EricZimmerman/AmcacheParser>) *(MIT)* — Extracts Amcache application and file inventory data into CSV; inventory alone does not establish execution.
- [evtx_dump](<https://github.com/omerbenamram/evtx>) *(MIT / Apache-2.0)* — Fast command-line parser that exports offline Windows EVTX records as JSONL or XML without requiring Windows.
- [EVTXtract](<https://github.com/williballenthin/EVTXtract>) *(Apache-2.0)* — Attempts to reconstruct EVTX fragments from raw evidence; recovered records may be incomplete and need corroboration.
- [JLECmd](<https://github.com/EricZimmerman/JLECmd>) *(MIT)* — Parses Windows Jump Lists and exports recent item and destination metadata as CSV or JSON.
- [PECmd](<https://github.com/EricZimmerman/PECmd>) *(MIT)* — Command-line Prefetch parser that exports execution-related metadata and run timestamps to CSV or JSON.
- [RECmd](<https://github.com/EricZimmerman/RECmd>) *(MIT)* — Searches offline Registry hives and exports selected artifacts; replay transaction logs only on evidence copies.
- [regrippy](<https://github.com/airbus-cert/regrippy>) *(Apache-2.0)* — Python 3 Registry extraction framework with extensible plugins for scripted offline investigations.
- [Attack and Defense Around PowerShell Event Logging](<https://nsfocusglobal.com/attack-and-defense-around-powershell-event-logging/>) — Discussion of PowerShell event log coverage and defensive investigation.
- [Awesome EventID resources](<https://github.com/stuhli/awesome-event-ids>) — Community index of Windows event IDs and references.
- [Background Activity Moderator (BAM) - BAM Internals](<https://dfir.ru/2020/04/08/bam-internals/>) — Technical explanation of the Background Activity Moderator artifact.
- [Chainsaw](<https://github.com/WithSecureOpenSource/chainsaw>) — Rapid event log and artifact triage with detection-rule support.
- [Eric Zimmerman's Tools](<https://ericzimmerman.github.io/#!index.md>) — Eric Zimmerman's collection of forensic utilities, including Registry Explorer and EVTX tools.
- [Event Log Analysis Part 2 — Windows Forensics Manual 2018](<https://medium.com/@lucideus/event-log-analysis-part-2-windows-forensics-manual-2018-75710851e323>) — Continuation of the Windows Event Log analysis guide.
- [EventTranscript.db](<https://github.com/AndrewRathbun/EventTranscript.db-Research>) — Research into the Windows EventTranscript database.
- [Forensic Artifacts: evidences of program execution on Windows systems](<https://www.andreafortuna.org/2018/05/23/forensic-artifacts-evidences-of-program-execution-on-windows-systems/>) — Overview of Windows program execution artifacts.
- [Forensic Investigation : Prefetch File](<https://www.hackingarticles.in/forensic-investigation-prefetch-file/>) — Introduction to Windows Prefetch artifacts and execution evidence.
- [Forensics: PowerShell artifacts](<https://darizotas.blogspot.com/2018/10/forensics-powershell-artifacts.html>) — Overview of artifacts generated by PowerShell usage.
- [Greater Visibility Through PowerShell Logging](<https://cloud.google.com/blog/topics/threat-intelligence/greater-visibility/>) — Mandiant research on PowerShell logging for improved investigation visibility.
- [HowTo: Data Exfiltration](<http://windowsir.blogspot.com/2013/07/howto-data-exfiltration.html>) *(HTTP)* — Incident-response discussion of evidence associated with data exfiltration.
- [Introduction to Event Log Analysis Part 1 — Windows Forensics Manual 2018](<https://medium.com/@lucideus/introduction-to-event-log-analysis-part-1-windows-forensics-manual-2018-b936a1a35d8a>) — Introduction to Windows Event Log forensic analysis, part one.
- [Kstrike (UAL Parser)](<https://github.com/brimorlabs/KStrike>) — Parser for Windows User Access Logging data.
- [libevtx](<https://github.com/libyal/libevtx>) — Library and utilities for reading Windows XML Event Log files.
- [libregf](<https://github.com/libyal/libregf>) — Library and utilities for examining Windows Registry hive files.
- [LNK / Jumplist](<https://dfir.pubpub.org/pub/wfuxlu9v/release/1>) — Research on Windows Jump Lists and LNK file evidence.
- [Microsoft security audit event 4624](<https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4624>) — Windows 10 reference for successful logons, logon types and event attributes; verify applicability to the investigated host.
- [Microsoft security audit event 4688](<https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4688>) — Windows 10 reference for process creation audit events and field interpretation.
- [NetworkUsageView](<https://www.nirsoft.net/utils/network_usage_view.html>) — Displays network usage information stored in Windows SRUM data.
- [Previous Command History in PowerShell Console](<http://woshub.com/powershell-commands-history/>) *(HTTP)* — Background on locating PowerShell console history in authorized investigations.
- [Recycle Bin Forensics](<https://atalaysblog.wordpress.com/2019/03/19/recycle-bin-forensics/>) — Practical introduction to Recycle Bin analysis.
- [Regripper](<https://github.com/keydet89/RegRipper3.0>) — Plugin-based extraction and interpretation of Windows Registry artifacts.
- [Regshot](<https://sourceforge.net/projects/regshot/>) — Compares snapshots of Windows Registry state.
- [Restoring Powershell scripts from event logs](<https://evotec.xyz/blog/restoring-recovering-powershell-scripts-from-event-logs/>) — Examines forensic recovery of PowerShell script content from event logs.
- [Rifiuti2](<https://abelcheung.github.io/rifiuti2/>) — Parses Windows Recycle Bin metadata files.
- [SANS Windows Forensic Analysis poster](<https://www.sans.org/posters/windows-forensic-analysis>) — Visual reference for Windows artifacts and their investigative uses.
- [ShimCache / Amcache](<https://andreafortuna.org/2017/10/16/amcache-and-shimcache-in-forensic-analysis/>) — Introduces Amcache and Shimcache artifacts and interpretation limits.
- [SRUM Forensics #DFIR](<https://esmyl.medium.com/srum-forensics-dfir-aa9522a925c5>) — Introduction to the System Resource Usage Monitor forensic artifact.
- [SRUM-dump](<https://github.com/MarkBaggett/srum-dump>) — Extracts and reports System Resource Usage Monitor records.
- [Superfetch](<https://www.sans.org/blog/what-is-new-in-windows-application-execution/>) — Discussion of execution artifacts, including application activity evidence.
- [Sysmon](<https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon>) — Official documentation for Windows system activity telemetry and configuration.
- [UAL Thank Us Later: Leveraging User Access Logging for Forensic Investigations](<https://www.crowdstrike.com/blog/user-access-logging-ual-overview/>) — Explains User Access Logging as an investigative source.
- [USB Devices in Windows Forensic Analysis](<https://andreafortuna.org/2018/02/09/usb-devices-in-windows-forensic-analysis/>) — Overview of Windows USB-device artifacts.
- [USBDeview](<https://www.nirsoft.net/utils/usb_devices_view.html>) — Displays installed and previously connected USB devices.
- [When Windows was installed](<https://www.digitalcitizen.life/simple-questions-when-was-windows-installed-my-computer/>) — Methods for examining the reported Windows installation date.
- [Windows 10 and Windows Server 2016 security auditing and monitoring reference](<https://www.microsoft.com/en-us/download/details.aspx?id=52630>) — Microsoft reference for auditing Windows 10 and Server 2016.
- [Windows Event Log — wevtutil](<https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/wevtutil>) — Microsoft reference for authorized Windows event log querying, export and administration.
- [Windows Forensics: analysis of Recycle bin artifacts](<https://andreafortuna.org/2019/09/26/windows-forensics-analysis-of-recycle-bin-artifacts/>) — Explains Windows Recycle Bin artifacts and their evidentiary context.
- [Windows Logging cheatsheets](<https://www.malwarearchaeology.com/cheat-sheets>) — Practical Windows logging and auditing reference sheets.
- [Windows Management Instrumentation (WMI) Guide: Understanding WMI Attacks](<https://www.varonis.com/blog/wmi-windows-management-instrumentation>) — Overview of WMI and its security relevance.
- [Windows Registry Forensic Analysis Part 1 — Windows Forensics Manual 2018](<https://medium.com/@lucideus/windows-registry-forensic-analysis-part-1-windows-forensics-manual-2018-2cb4da210125>) — Introductory 2018 reference on Windows Registry analysis.
- [Windows Security Log Events](<https://www.ultimatewindowssecurity.com/securitylog/encyclopedia/>) — Searchable explanations of Windows Security log event IDs.
- [WinPrefetchView](<https://www.nirsoft.net/utils/win_prefetch_view.html>) — Displays information stored in Windows Prefetch files.
- [WinSearchDBAnalyzer](<http://moaistory.blogspot.com/2018/10/winsearchdbanalyzer.html>) *(HTTP)* — Utility for examining Windows Search database records.
- [Back in a Bit: Attacker Use of the Windows Background Intelligent Transfer Service](<https://cloud.google.com/blog/topics/threat-intelligence/attacker-use-of-windows-background-intelligent-transfer-service/?hl=en>) **(historical)** — Mandiant case research on BITS activity and forensic interpretation.
- [BitsParser](<https://github.com/fireeye/BitsParser>) **(archived)** — Archived parser for Background Intelligent Transfer Service artifacts.
- [Caching Out: The Value of Shimcache for Investigators](<https://cloud.google.com/blog/topics/threat-intelligence/caching-out-the-val>) **(historical)** — Mandiant research on using Shimcache evidence during investigations.
- [Digging Up the Past: Windows Registry Forensics Revisited](<https://cloud.google.com/blog/topics/threat-intelligence/digging-up-the-past-windows-registry-forensics-revisited>) **(historical)** — Mandiant research into Windows Registry evidence and interpretation.
- [Digging into the System Resource Usage Monitor (SRUM)](<https://docs.velociraptor.app/blog/2019/2019-12-31_digging-into-the-system-resource-usage-monitor-srum-afbadb1a375/>) **(historical)** — Original Velociraptor research on SRUM application and network usage evidence, including parsing limitations.
- [Finding Forensic Goodness in Obscure Windows Event Logs](<https://nasbench.medium.com/finding-forensic-goodness-in-obscure-windows-event-logs-60e978ea45a3>) — Original research by Nasreddine Bencherchali on less commonly examined Windows event channels and their investigative value.
- [Microsoft Audit Removable Storage (Windows 10)](<https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/audit-removable-storage>) **(version-specific)** — Audit policy reference for tracking object access on removable storage; evidence depends on audit settings.
- [Microsoft PowerShell logging on Windows (PowerShell 7.6)](<https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_logging_windows?view=powershell-7.6>) **(version-specific)** — Official explanation of available logging mechanisms and configuration for PowerShell on Windows.
- [Microsoft security audit event 1102 (Windows 10)](<https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-1102>) **(version-specific)** — Field definitions and monitoring considerations for the security audit log clearing event.
- [Microsoft security audit event 6416 (Windows 10)](<https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-6416>) **(version-specific)** — Field reference for external device recognition events; a device event alone does not establish file access.
- [Microsoft User Access Logging](<https://learn.microsoft.com/en-us/windows-server/administration/user-access-logging/get-started-with-user-access-logging>) — Windows Server guidance on collecting and interpreting User Access Logging information.
- [Microsoft Volume Shadow Copy Service](<https://learn.microsoft.com/en-us/windows/win32/vss/volume-shadow-copy-service-portal>) — Official VSS architecture and documentation for understanding shadow copies as potential evidence sources.
- [Microsoft Windows Event Forwarding for intrusion detection](<https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/use-windows-event-forwarding-to-assist-in-intrusion-detection>) — Official guidance for collecting Windows event telemetry with forwarding subscriptions to support investigations.
- [Velociraptor Windows.Forensics.Prefetch](<https://docs.velociraptor.app/artifact_references/pages/windows.forensics.prefetch/>) — Upstream artifact documentation for parsing Windows Prefetch execution-related records.
- [Velociraptor Windows.Forensics.Shellbags](<https://docs.velociraptor.app/artifact_references/pages/windows.forensics.shellbags/>) — Upstream artifact reference for extracting Shellbag records and interpreting folder navigation evidence.

## Linux & Unix forensics

- [pylast](<https://github.com/ForensicFoundry/pylast>) *(GPL-3.0-or-later)* — Single-file Python parser for wtmp, wtmpdb, auth.log and journal evidence with TSV or SQLite export; validate source formats against known fixtures.
- [Linux Audit userspace](<https://github.com/linux-audit/audit-userspace>) — Upstream audit subsystem utilities for collecting and interpreting Linux audit records.
- [Linux proc(5)](<https://man7.org/linux/man-pages/man5/proc.5.html>) — Linux manual describing process and kernel information exposed through the proc filesystem.
- [Red Hat Enterprise Linux 9 — System auditing](<https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/html/security_hardening/auditing-the-system_security-hardening>) — Vendor reference for Linux audit configuration, audit records and reporting.
- [systemd journal field reference](<https://www.freedesktop.org/software/systemd/man/latest/systemd.journal-fields.html>) — Upstream documentation for journal metadata and trusted event fields.
- [systemd journalctl](<https://www.freedesktop.org/software/systemd/man/latest/journalctl.html>) — Upstream reference for reading and filtering systemd journal logs.
- [UAC — Unix-like Artifacts Collector](<https://github.com/tclahr/uac>) — Incident response collection of forensic artifacts across Unix-like systems.

## macOS & mobile forensics

- [ALEAPP](<https://github.com/abrignoni/ALEAPP>) — Android artifact parser for logs, events and supported structured records.
- [Android security documentation](<https://source.android.com/docs/security>) — AOSP reference for Android security architecture and data protection mechanisms.
- [Apple Platform Security](<https://support.apple.com/en-euro/guide/security/welcome/web>) — Apple security architecture reference for interpreting protection, storage and platform evidence.
- [iLEAPP](<https://github.com/abrignoni/iLEAPP>) — iOS artifact parser for logs, events and property lists.
- [mac\_apt](<https://github.com/ydkhatri/mac_apt>) — Artifact parsing framework for examining macOS and supported iOS evidence.

## Browser forensics

- [BrowsingHistoryView](<https://www.nirsoft.net/utils/browsing_history_view.html>) — Aggregates browsing history from supported web browsers.
- [Chrome Forensics](<https://www.forensafe.com/blogs/googlechrome.html>) — Overview of Chrome browser artifacts.
- [Chromium-Based Microsoft Edge From A Forensic Point Of View](<https://www.forensicfocus.com/articles/chromium-based-microsoft-edge-from-a-forensic-point-of-view/>) — Explains Chromium-based Microsoft Edge forensic artifacts.
- [Firefox Forensics](<https://www.forensicfocus.com/articles/firefox-forensics/>) — Article describing Firefox forensic analysis.
- [Firefox Forensics](<https://kb.digital-detective.net/display/BF/Mozilla+Firefox>) — Technical reference for Mozilla Firefox browser artifacts.
- [Hindsight](<https://github.com/RyanDFIR/hindsight>) — Forensic analysis of Chromium-based browser evidence.
- [Internet Explorer Forensics](<https://www.forensafe.com/blogs/internetexplorer.html>) **(historical)** — Internet Explorer artifacts for historical Windows investigations.
- [Web Browsers Forensics](<https://nasbench.medium.com/web-browsers-forensics-7e99940c579a>) — Author's survey of browser profile artifacts and relevant forensic data sources; validate paths against browser versions.

## Email & BEC forensics

- [eml_parser](<https://github.com/GOVCERT-LU/eml_parser>) *(AGPL-3.0)* — Python parser that transforms local EML messages into structured JSON with headers, indicators and attachment metadata.
- [extract-msg](<https://github.com/TeamMsgExtractor/msg-extractor>) *(GPL-3.0)* — CLI and Python package for extracting Outlook MSG message content and attachment metadata; handle extracted files in isolation.
- [mail-parser](<https://github.com/SpamScope/mail-parser>) *(Apache-2.0)* — Command-line and Python email parser for analyzing malformed messages and exporting structured message details.
- [Email forensic investigations](<https://www.forensicfocus.com/articles/email-forensics-investigation-techniques/>) — Overview of techniques for email investigations.
- [Email Forensics](<https://www.metaspike.com/blog/>) — Publisher blog focused on email evidence and forensic analysis.
- [Email Forensics; 2. Headers and Body](<https://medium.com/@p.matkovski/email-forensics-2-headers-and-body-3e6280820983>) — Explains message headers and body examination.
- [Kernel PST Viewer](<https://www.nucleustechnologies.com/es/visor-de-pst.html>) — Viewer for examining PST mailbox contents.
- [Libpff](<https://github.com/libyal/libpff>) — Library and tools for accessing Outlook Personal Folder files.
- [Metaspike CTF – Week 1 – “It’s legit, honest!”](<https://thinkdfir.com/2020/12/21/metaspike-ctf-week-1-its-legit-honest/>) — Email forensics CTF walkthrough for controlled training.
- [Microsoft Defender for Office 365 anti-spam message headers](<https://learn.microsoft.com/en-us/defender-office-365/message-headers-eop-mdo>) — Vendor documentation for interpreting email filtering and authentication metadata.
- [Microsoft Defender for Office 365 Threat Explorer](<https://learn.microsoft.com/en-us/defender-office-365/threat-explorer-threat-hunting>) — Official guidance for investigating suspicious messages using authorized email telemetry.
- [Purview audit log: Exchange inbox rules](<https://learn.microsoft.com/en-us/purview/audit-log-search-mailbox-rules>) — Official procedure for investigating mailbox rule changes in authorized Microsoft 365 tenants.
- [RFC 6376 — DKIM](<https://www.rfc-editor.org/info/rfc6376/>) — DomainKeys Identified Mail signature format and validation reference.
- [RFC 7208 — SPF](<https://www.rfc-editor.org/info/rfc7208/>) — Sender Policy Framework specification for interpreting sending-domain authorization results.
- [RFC 9989 — DMARC](<https://www.rfc-editor.org/info/rfc9989/>) — Updated DMARC protocol specification for interpreting domain alignment and authentication policy.
- [RFC 9990 — DMARC aggregate reporting](<https://www.rfc-editor.org/info/rfc9990/>) — Updated specification for interpreting aggregate DMARC reports.
- [Forensic Analysis of a Business Email Compromise (I)](<https://www.securityartwork.es/2020/10/19/how-they-steal-e100000-without-blinking-i/>) — Security Art Work case study illustrating investigation of a business email compromise.

## Document, file & image analysis

- [base64dump.py](<https://github.com/DidierStevens/DidierStevensSuite/blob/master/base64dump.py>) *(author-declared public domain)* — Locate and decode encoded strings in local files for artifact analysis without executing the decoded content.
- [pdf-parser.py](<https://github.com/DidierStevens/DidierStevensSuite/blob/master/pdf-parser.py>) *(author-declared public domain)* — Inspect PDF objects, streams and metadata for further static analysis on an isolated evidence copy.
- [PDFiD (pdfid.py)](<https://github.com/DidierStevens/DidierStevensSuite/blob/master/pdfid.py>) *(author-declared public domain)* — Quick static triage of PDF structure and suspicious keywords without opening documents in a viewer; findings are indicators, not a verdict.
- [ssdeep](<https://github.com/ssdeep-project/ssdeep>) *(GPL-2.0)* — Calculate fuzzy hashes and compare files by approximate similarity for triage; not a cryptographic integrity check.
- [ExifTool](<https://github.com/exiftool/exiftool>) — Reads and inspects metadata across many file formats.
- [FLARE capa](<https://github.com/mandiant/capa>) — Static analysis tool for identifying capabilities in suspicious executables in controlled environments.
- [FLARE FLOSS](<https://github.com/mandiant/flare-floss>) — Static extraction of strings from suspicious binaries in isolated forensic analysis.
- [FOCA](<https://github.com/ElevenPaths/FOCA>) — Tool for document metadata inspection and hidden information discovery.
- [Image forensics](<https://github.com/GuidoBartoli/sherloq>) — Image forensic analysis toolkit for examining image characteristics.
- [oletools](<https://github.com/decalage2/oletools>) — Analyzes document structures and embedded content in Office files.
- [peepdf](<http://eternal-todo.com/tools/peepdf-pdf-analysis-tool>) *(HTTP)* — PDF structure analysis tool for examining suspicious documents.
- [YARA-X](<https://github.com/VirusTotal/yara-x>) — Rule-based file and memory classification engine written in Rust.

## Network forensics

- [aggregate6](<https://github.com/job/aggregate6>) *(BSD-2-Clause)* — Consolidate IPv4 and IPv6 prefix lists for analysis and review; verify coverage before using the output in blocking policies.
- [tcpflow](<https://github.com/simsong/tcpflow>) *(GPL-3.0)* — Reassembles TCP byte streams from authorized offline packet captures for examination; protect extracted sensitive content.
- [Checkpoint - Log fields Description](<https://support.checkpoint.com/results/sk/sk144192>) — Vendor reference for Check Point log field interpretation.
- [Fiddler](<http://www.telerik.com/fiddler>) *(HTTP)* — Web traffic inspection and HTTP troubleshooting proxy.
- [Making the Most Out of WLAN Event Log Artifacts](<https://www.sans.org/blog/making-the-most-out-of-wlan-event-log-artifacts/>) — Investigative use of Windows wireless network event logs.
- [My5tery solved](<https://www.securityartwork.es/2019/05/21/my5tery-solved/#more-28294>) — Spanish-language network forensic investigation walkthrough.
- [Palo Alto Networks traffic log fields](<https://docs.paloaltonetworks.com/ngfw/administration/monitoring/use-syslog-for-monitoring/syslog-field-descriptions/traffic-log-fields>) — Vendor field reference for NGFW traffic events; match the deployed PAN-OS version.
- [Suricata EVE JSON output (8.0.0)](<https://docs.suricata.io/en/suricata-8.0.0/output/eve/eve-json-output.html>) — Version-specific reference for IDS/IPS event types and JSON output.
- [Wireshark](<https://www.wireshark.org/>) — Packet capture and protocol analysis.
- [Wireshark User's Guide](<https://www.wireshark.org/docs/wsug_html_chunked/>) — Official packet analysis documentation covering capture files, display filters and protocol dissection.
- [Xplico](<http://www.xplico.org/>) *(HTTP)* — Network forensic analysis utility for captured network traffic.
- [Zeek common logs](<https://docs.zeek.org/en/current/reference/logs/index.html>) — Reference for interpreting structured network monitoring logs.

## Cloud, identity & virtualization

- [AWS CloudTrail](<https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html>) — Official reference for recording and investigating AWS account activity.
- [AWS GuardDuty findings](<https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_findings.html>) — Vendor reference for examining and contextualizing GuardDuty security findings.
- [AWS Security Incident Response User Guide](<https://docs.aws.amazon.com/security-ir/latest/userguide/>) — AWS guidance on incident response and preparation in cloud environments.
- [AWS VPC Flow Logs](<https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html>) — Official reference for network-flow records and traffic visibility in AWS.
- [Azure Monitor Activity Log](<https://learn.microsoft.com/en-us/azure/azure-monitor/fundamentals/activity-log>) — Azure control-plane event reference for investigating resource operations.
- [DFIR-O365RC](<https://github.com/ANSSI-FR/DFIR-O365RC>) — ANSSI module for Office 365 and Azure log collection.
- [Digital Forensic Analysisof Amazon Linux EC2 Instances](<https://www.giac.org/paper/gcfa/13310/digital-forensic-analysis-amazon-linux-ec2-instances/123500>) — Research paper on acquiring and analyzing Amazon EC2 Linux evidence.
- [Google Cloud Armor per-request logging](<https://docs.cloud.google.com/armor/docs/request-logging>) — Official reference for interpreting web security policy evaluations and request outcomes.
- [Google Cloud Audit Logs](<https://docs.cloud.google.com/logging/docs/audit/>) — Audit log types and coverage for Google Cloud resource activity.
- [Google Cloud Load Balancer logging](<https://docs.cloud.google.com/load-balancing/docs/https/https-logging-monitoring>) — Reference for HTTP(S) load-balancer request logs and response metadata.
- [Google Cloud VPC Flow Logs](<https://docs.cloud.google.com/vpc/docs/flow-logs>) — Network-flow logging documentation covering collection, metadata and sampling considerations.
- [Hawk](<https://github.com/T0pCyber/hawk>) — PowerShell-based collection of Microsoft 365 incident investigation artifacts.
- [How to conduct live network forensics in GCP](<https://cloud.google.com/blog/products/identity-security/how-to-use-live-forensics-to-analyze-a-cyberattack>) — Google Cloud case study on live network forensic investigation.
- [How to extract a RAM dump from a running VirtualBox machine](<https://andreafortuna.org/2017/06/23/how-to-extract-a-ram-dump-from-a-running-virtualbox-machine/>) — Historical guide to acquiring memory from VirtualBox guests.
- [Microsoft Entra ID audit logs](<https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-audit-logs>) — Reference for directory activity, administrative changes and identity investigation context.
- [Microsoft Entra ID sign-in logs](<https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins>) — Reference for interpreting sign-in observations during identity investigations.
- [Microsoft Purview audit log properties](<https://learn.microsoft.com/en-us/purview/audit-log-detailed-properties?view=o365-worldwide>) — Microsoft reference for detailed Unified Audit Log activity fields.
- [Microsoft Purview Audit solutions](<https://learn.microsoft.com/en-us/purview/audit-solutions-overview>) — Overview of Microsoft Purview Audit capabilities and coverage.
- [Microsoft Purview mailbox auditing](<https://learn.microsoft.com/en-us/purview/audit-mailboxes?view=o365-worldwide>) — Microsoft reference for mailbox audit configuration and supported actions.
- [NIST SP 800-201 — Cloud Computing Forensic Reference Architecture](<https://csrc.nist.gov/pubs/sp/800/201/final>) — NIST reference architecture for addressing forensic readiness and evidence in cloud environments.
- [Proxmox RAM dump](<https://forum.proxmox.com/threads/dump-guest-memory.63365/>) — Community discussion of collecting memory from Proxmox guests.
- [AWS secure collection of forensic artifacts into S3](<https://aws.amazon.com/blogs/security/a-framework-for-securely-collecting-forensic-artifacts-into-s3-buckets/>) — AWS architecture for controlled collection and storage of forensic artifacts across accounts.
- [Google Apigee API Monitoring](<https://docs.cloud.google.com/apigee/docs/api-monitoring>) — Official overview of monitoring API traffic, faults and performance during investigations.
- [Google Cloud Armor preconfigured WAF rules](<https://docs.cloud.google.com/armor/docs/waf-rules>) — Vendor reference for WAF rule families and sensitivity settings used when interpreting request matches.
- [How to automate forensic disk collection in AWS](<https://aws.amazon.com/blogs/security/how-to-automate-forensic-disk-collection-in-aws/>) — AWS reference architecture for authorized EBS evidence collection and preservation; review its storage and deployment limitations.
- [Microsoft Purview search the audit log](<https://learn.microsoft.com/en-us/purview/audit-search>) — Official workflow and prerequisites for searching unified audit records in Microsoft 365 investigations.
- [Okta System Log API](<https://developer.okta.com/docs/api/openapi/okta-management/management/tags/systemlog>) — Official event API schema for querying identity and administrative activity.
- [Oracle VirtualBox virtual storage (7.2)](<https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/storage.html>) **(version-specific)** — Official description of virtual disk formats, storage controllers and differencing images; not a forensic mounting procedure.

## Containers & Kubernetes forensics

- [Docker container logs](<https://docs.docker.com/engine/logging/>) — Official reference for container log access and logging-driver behavior.
- [Falco documentation](<https://falco.org/docs/>) — Upstream runtime security monitoring documentation for Linux and cloud-native workloads.
- [Kubernetes audit logging](<https://kubernetes.io/docs/tasks/debug/debug-cluster/audit/>) — Upstream documentation for Kubernetes API audit events, policies and backends.

## Application & remote access forensics

- [GoAccess](<https://github.com/allinurl/goaccess>) *(MIT)* — Analyze local web access logs to summarize requests, IPs, status codes and traffic patterns; configure the correct log format.
- [RDP Bitmap Cache parser.](<https://github.com/ANSSI-FR/bmc-tools>) — ANSSI parser for RDP bitmap cache artifacts.
- [RDP Forensics](<https://dfironthemountain.wordpress.com/2019/02/15/rdp-event-log-dfir/>) — Introduction to Remote Desktop Protocol forensic event logs.
- [Windows RDP-Related Event Logs: Identification, Tracking, and Investigation](<https://ponderthebits.com/2018/02/windows-rdp-related-event-logs-identification-tracking-and-investigation/>) — Reference for identifying and correlating RDP-related Windows events.
- [WhatsApp Web IndexedDB forensic research](<https://www.mdpi.com/1999-5903/12/11/184>) **(historical)** — 2020 study of IndexedDB artifacts associated with WhatsApp Web.

## Detection engineering & threat hunting

- [Plyara](<https://github.com/plyara/plyara>) *(Apache-2.0)* — Parse YARA rules into JSON or Python objects for batch review and tooling; validate rule behavior separately with the intended engine.
- [APT-Hunter](<https://github.com/ahmedkhlief/APT-Hunter>) *(GPL-3.0)* — Python EVTX triage CLI that generates CSV or Excel investigation timelines; validate detections and avoid external enrichment of sensitive evidence.
- [DeepBlueCLI](<https://github.com/sans-blue-team/DeepBlueCLI>) *(GPL-3.0)* — PowerShell scripts for identifying notable activity in saved Windows Event Logs; interpret matches in context.
- [Sigma CLI](<https://github.com/SigmaHQ/sigma-cli>) *(LGPL-2.1)* — Command-line rule conversion and validation with pySigma, including supported offline event-analysis workflows.
- [Takajō](<https://github.com/Yamato-Security/takajo>) *(AGPL-3.0)* — Processes Hayabusa results into focused timelines, event summaries and process relationships; keep optional online lookups disabled for sensitive evidence.
- [Google Security Operations UDM overview](<https://docs.cloud.google.com/chronicle/docs/event-processing/udm-overview>) — Official normalized event model reference for interpreting Chronicle telemetry.
- [Google Security Operations UDM search](<https://docs.cloud.google.com/chronicle/docs/investigation/udm-search>) — Official investigation search reference for normalized security events.
- [Google Security Operations YARA-L rules](<https://docs.cloud.google.com/chronicle/docs/yara-l/yara-l-2-0-examples>) — Official examples of single- and multi-event detection rules for defensive correlation.
- [Hayabusa](<https://github.com/Yamato-Security/hayabusa>) — Windows event log threat hunting and forensic timeline generation with Sigma-based detections.
- [Microsoft Defender XDR advanced hunting overview](<https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview>) — Official overview of exploring security telemetry through advanced hunting.
- [Microsoft Defender XDR advanced hunting schema](<https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables>) — Official table descriptions for interpreting endpoint, identity, email and other hunting telemetry.
- [MITRE ATT&CK Data Components](<https://attack.mitre.org/datacomponents/>) — Telemetry components that support investigative coverage and detection design.
- [MITRE ATT&CK Detection Strategies](<https://attack.mitre.org/detectionstrategies/>) — Official detection strategies for mapping threats to observable behavior.
- [MITRE D3FEND](<https://d3fend.mitre.org/>) — Knowledge base of defensive techniques and their relationship to digital artifacts.
- [Sigma documentation](<https://sigmahq.io/docs/>) — Portable detection-rule format for translating log-based detection logic across SIEMs.
- [SigmaHQ detection rules](<https://github.com/SigmaHQ/sigma>) — Canonical repository of portable detection rules; validate against local telemetry before deployment.
- [Splunk Security Content](<https://research.splunk.com/>) — Vendor research catalog of detection analytics and investigation context.
- [Microsoft Kusto Query Language overview](<https://learn.microsoft.com/en-us/kusto/query/?view=microsoft-fabric>) — Microsoft documentation for the query language underlying advanced hunting and related telemetry analysis.

## SOC platforms & log normalization

- [ArcSight Common Event Format (CEF)](<https://www.microfocus.com/documentation/arcsight/arcsight-smartconnectors-8.3/cef-implementation-standard/Content/CEF/Chapter%201%20What%20is%20CEF.htm>) — Version-specific vendor documentation explaining the CEF event format.
- [Elastic Common Schema (ECS)](<https://www.elastic.co/docs/reference/ecs>) — Vendor schema reference for interpreting normalized security and observability fields.
- [Google Security Operations UDM field list](<https://docs.cloud.google.com/chronicle/docs/reference/udm-field-list>) — Official field-level reference for normalized security events and entity attributes.
- [Microsoft Sentinel ASIM](<https://learn.microsoft.com/en-us/azure/sentinel/normalization>) — Microsoft reference for cross-source security event normalization.
- [Open Cybersecurity Schema Framework (OCSF)](<https://schema.ocsf.io/>) — Official schema browser for normalized cybersecurity event classes and attributes.
- [RFC 5424 — Syslog Protocol](<https://www.rfc-editor.org/info/rfc5424/>) — Protocol specification for syslog headers, timestamps and structured event data.
- [Security Onion 2.4 documentation](<https://docs.securityonion.net/en/2.4/>) — Maintainer documentation for network security monitoring, alerting and investigation workflows.
- [Splunk Common Information Model 8.9](<https://help.splunk.com/en/data-management/common-information-model/8.9/introduction/overview-of-the-splunk-common-information-model>) — Vendor reference for shared security data models and normalized fields; check deployed version.
- [Splunk Enterprise Security 8.7 investigations](<https://help.splunk.com/en/splunk-enterprise-security-8/user-guide/8.7/mission-control/start-investigations-in-splunk-enterprise-security>) — Official documentation for creating and managing investigations in the supported product version.
- [Google Security Operations default parsers and supported log types](<https://docs.cloud.google.com/chronicle/docs/ingestion/parser-list/supported-default-parsers>) — Vendor list of supported telemetry sources and default parsers for normalization into UDM.
- [Rapid7 InsightIDR Log Search](<https://docs.rapid7.com/insightidr/log-search/>) — Official guidance on querying collected logs, timestamp handling and interpreting results.
- [Rapid7 InsightIDR searchable log sets](<https://docs.rapid7.com/insightidr/log-sets-you-can-search/>) — Vendor reference for searchable event types and log sets used to scope investigations.

## Threat intelligence

- [PyMISPWarningLists](<https://github.com/MISP/PyMISPWarningLists>) *(BSD-3-Clause)* — Check indicators locally against MISP warning lists without a MISP server; matches require analyst review, not automatic exclusion.
- [tldextract](<https://github.com/john-kurkowski/tldextract>) *(BSD-3-Clause)* — Separate subdomains, registered domains and public suffixes for IOC grouping; configure the bundled or local suffix list for offline operation.
- [Unfurl](<https://github.com/RyanDFIR/unfurl>) *(Apache-2.0)* — Decode URL components, embedded timestamps and identifiers via its local CLI; keep remote lookups disabled for sensitive URLs.
- [iocsearcher](<https://github.com/malicialab/iocsearcher>) *(MIT)* — CLI and Python library for extracting and deduplicating defanged and plain indicators from local reports and documents.
- [PyMISP](<https://github.com/MISP/PyMISP>) *(BSD-2-Clause)* — Python API library and example scripts for integrating indicator workflows with authorized MISP instances.
- [CISA Known Exploited Vulnerabilities (KEV) data](<https://github.com/cisagov/kev-data>) — CISA's official repository mirror of the known exploited vulnerabilities catalog.
- [FIRST CVSS 4.0](<https://www.first.org/cvss/v4.0/>) — Official specification for communicating vulnerability severity; not a measure of local exposure.
- [FIRST EPSS](<https://www.first.org/epss/>) — Probability-based vulnerability exploitation forecast to support risk prioritization.
- [FIRST Traffic Light Protocol (TLP)](<https://www.first.org/tlp/>) — Official information-sharing labels for handling threat intelligence and incident information.
- [MISP Project](<https://www.misp-project.org/>) — Threat intelligence management and structured information sharing, including indicators and context.
- [MITRE ATT&CK STIX data](<https://github.com/mitre-attack/attack-stix-data>) — Official machine-readable ATT&CK datasets for defensive coverage and threat intelligence mapping.
- [OASIS STIX/TAXII documentation](<https://oasis-open.github.io/cti-documentation/>) — Standards and reference material for structured threat intelligence representation and exchange.

## Reporting & expert testimony

- [Writing DFIR Reports: A Primer](<https://www.forensicfocus.com/articles/writing-dfir-reports-a-primer/>) — Introduction to structuring digital forensic investigation reports.
- [Writing Tips for IT Professionals](<https://zeltser.com/writing-tips-for-it-professionals/>) — Advice for writing clear technical reports.
- [Cómo escribir informes de incidentes de seguridad](<https://www.securityartwork.es/2019/03/18/como-escribir-informes-de-incidentes-de-seguridad/>) — Spanish-language guidance on incident report structure, audiences and reporting phases from Security Art Work.
- [Cómo escribir informes técnicos y no morir en el intento (I)](<https://www.securityartwork.es/2019/02/18/como-escribir-informes-tecnicos-y-no-morir-en-el-intento-i/>) — Spanish-language author guidance on planning and writing clear technical reports.

## Forensic tool collections

- [Awesome list of digital forensic tools](<https://github.com/ivbeg/awesome-forensicstools>) — Community-maintained directory of forensic tools; check each linked resource.
- [CAINE](<http://www.caine-live.net/>) *(HTTP)* — Linux-based forensic live environment.
- [Didier Stevens - Software](<http://blog.didierstevens.com/my-software/>) *(HTTP)* — Author's security and forensic utility collection.
- [NirSoft Tools](<https://www.nirsoft.net/>) — Collection of Windows utilities; validate tool behavior before case work.
- [SIFT Workstation](<https://www.sans.org/tools/sift-workstation>) — SANS forensic workstation distribution and tool collection.
- [NIST Computer Forensics Tools & Techniques Catalog](<https://toolcatalog.nist.gov/>) — Searchable NIST catalog for identifying forensic tool capabilities; inclusion does not establish independent validation.

## Training & datasets

- [DFIR Artifact Museum](<https://github.com/AndrewRathbun/DFIRArtifactMuseum>) — Research collection of operating-system artifacts for parser validation and training.
- [Digital Corpora - Forensic Images & Scenarios](<https://digitalcorpora.org/>) — Public forensic image and scenario collections for research and training.
- [NIST Computer Forensic Reference Data Sets (CFReDS)](<https://www.nist.gov/programs-projects/computer-forensic-reference-data-sets>) — Official NIST project page for documented forensic datasets and validation resources.
- [OTRF Security Datasets](<https://github.com/OTRF/Security-Datasets>) — Example security telemetry datasets for detection development and analysis.
- [Publicly available PCAP files - Network forensics](<http://www.netresec.com/?page=PcapFiles>) *(HTTP)* — Index of publicly available packet captures for isolated training.
- [SANS Digital Forensics Cheatsheets](<https://www.sans.org/posters?focus-area=digital-forensics>) — Visual reference posters for forensic analysis and incident response.

## CTF & forensic challenges

- [And yet more forensics challenges](<http://www.forensicfocus.com/images-and-challenges>) *(HTTP)* — Collection of forensic practice images and exercises.
- [Belkasoft CTF](<https://belkasoft.com/ctf>) — Digital forensics competition resources from Belkasoft.
- [CyberDefenders - Blue Team CTF](<https://cyberdefenders.org/blueteam-ctf-challenges/>) — Blue-team and DFIR practice challenges.
- [DFRWS forensic challenges](<https://dfrws.org/forensic-challenges/>) — Research challenges and datasets from DFRWS.
- [Is better Windows or Linux for digital forensics?  See it for yourself](<https://www.securityartwork.es/2016/12/19/forensic-ctf-writeup-baud-james-baud-i/>) — Spanish-language walkthrough of a forensic CTF challenge.
- [Linux Forensics CTF](<https://www.ashemery.com/dfir.html#Challenge2>) — Datasets and digital forensic exercises curated by Ali Hadi.
- [Lone Wolf - Digital Corpora](<https://digitalcorpora.org/corpora/scenarios/2018-lone-wolf-scenario/>) — Digital Corpora's documented 2018 training scenario.
- [Magnet Users Summit 2019 — Mobile DFIR challenge](<https://www.securityartwork.es/2019/04/08/mus-ctf-dfir-mobile-nivel-1/>) — Spanish walkthrough of a mobile forensic training challenge.
- [Still have more forensic challenges for you](<http://www.amanhardikar.com/mindmaps/ForensicChallenges.html>) *(HTTP)* — Mind map of forensic training labs.
- [SANS Holiday Hack Challenge](<https://holidayhackchallenge.com/2020/>) **(historical)** — Archived 2020 security challenge edition for controlled practice.

## Books

- [Gestión de incidentes de ciberseguridad — Maite Moreno](<https://www.ra-ma.es/libro/gestion-de-incidentes-de-ciberseguridad_193368/>) — Spanish-language book on cybersecurity incident management.
- [File System Forensic Analysis — Brian Carrier (2005)](<https://www.informit.com/store/file-system-forensic-analysis-9780134439556>) **(historical)** — Foundational treatment of disk structures and filesystem evidence interpretation; use alongside modern filesystem documentation.
- [Forensic Discovery — Dan Farmer and Wietse Venema (2005)](<https://www.informit.com/store/forensic-discovery-9780201634976>) **(historical)** — Foundational discussion of host evidence, temporal analysis and forensic reasoning.
- [Incident Response & Computer Forensics (3rd ed., 2014)](<https://www.mheducation.com/highered/mhp/product/incident-response-computer-forensics-third-edition.html?viewOption=student>) **(historical)** — Luttgens, Pepe and Mandia cover incident preparation, investigation, preservation and remediation; supplement outdated platform guidance.
- [Intelligence-Driven Incident Response — Brown and Roberts (2nd ed., 2023)](<https://www.oreilly.com/library/view/intelligence-driven-incident-response/9781098120672/>) — Publisher reference for applying threat intelligence to investigation, analysis and response.
- [Network Forensics — Sherri Davidoff and Jonathan Ham (2012)](<https://www.informit.com/store/network-forensics-tracking-hackers-through-cyberspace-9780132565103>) **(historical)** — Foundational network evidence collection and analysis reference; supplement with current network and cloud protocols.
- [The Art of Memory Forensics — Ligh, Case, Levy and Walters (2014)](<https://volatilityfoundation.org/the-art-of-memory-forensics/>) **(historical)** — Authors' introduction to their foundational memory analysis book; its Volatility 2-era tooling requires modern equivalents.
- [Windows Forensic Analysis Toolkit — Harlan Carvey (4th ed., 2014)](<https://shop.elsevier.com/books/windows-forensic-analysis-toolkit/carvey/978-0-12-417157-2>) **(historical)** — Reference for Windows forensic investigation methods from the fourth edition; platform examples are legacy.
- [Windows Registry Forensics — Harlan Carvey (2nd ed., 2016)](<https://shop.elsevier.com/books/windows-registry-forensics/carvey/978-0-12-803291-6>) **(historical)** — Publisher reference for registry hive structure and forensic interpretation; verify artifacts on current Windows versions.

## Career & certifications

- [GCFA - GIAC Certified Forensic Analyst](<https://www.giac.org/certifications/certified-forensic-analyst-gcfa>) — GIAC certification information for advanced forensic analysts.
- [Introduction to DFIR](<https://sroberts.medium.com/introduction-to-dfir-d35d5de4c180>) — Introductory career and discipline overview for aspiring DFIR practitioners.

---

Initial source: *Incident Response - DFIR Rooted 2025*, tab *Hoja 1*. This independent index links to external resources; their materials remain the property of their respective authors. No original documents, binaries, forensic images or restricted share links are redistributed.
