# DFIR Atlas

A curated list of resources for digital forensics, incident response, SOC investigations and threat hunting.

**177 resources** · Updated 22 December 2026 · [Changelog](CHANGELOG.md) · [Resources pending review](REVIEW.md)

Links are indexed from original publishers and repositories. Historical or archived resources are marked; a successful page or repository check does not establish safety, maintenance, licensing or production compatibility. Use tools and datasets only on authorized systems or isolated labs.

## Standards & fundamentals

- [NIST Cybersecurity Framework 2.0](<https://csrc.nist.gov/pubs/cswp/29/the-nist-cybersecurity-framework-csf-20/final>) — Framework for governing and managing cybersecurity risk throughout the incident lifecycle.
- [NIST SP 800-86](<https://csrc.nist.gov/pubs/sp/800/86/final>) **(historical)** — NIST's 2006 forensic integration guide; useful foundations, not modern platform instructions.
- [RFC3227 - Guidelines for Evidence Collection and Archiving](<https://www.rfc-editor.org/info/rfc3227/>) **(historical)** — Historical RFC on evidence collection and archiving; supplement with current policy.

## Incident response

- [Curated list of IR resources](<https://github.com/meirwah/awesome-incident-response>) — Community index of incident response resources.
- [DFIR-IRIS](<https://github.com/dfir-iris/iris-web>) — Collaborative incident response case management and investigation platform.
- [IR Playbooks](<https://github.com/austinsonger/Incident-Playbook/blob/main/Playbooks/MITRE-ATTACK/Initial%20Access/T1133-Unauthorized-VPN-and-VDI-Access.md>) — Community incident response playbook example; adapt to authorized environments.
- [NIST SP 800-61 Rev. 3](<https://csrc.nist.gov/pubs/sp/800/61/r3/final>) — Current NIST incident response recommendations aligned with CSF 2.0; supersedes Rev. 2.
- [NIST SP 800-61 Rev. 2](<https://csrc.nist.gov/pubs/sp/800/61/r2/final>) **(superseded)** — Superseded incident handling guide; use Revision 3 for current guidance.

## Evidence acquisition & triage

- [Arsenal Image Mounter](<https://arsenalrecon.com/downloads/>) — Mount disk images for forensic examination.
- [BitLocker for DFIR – Part II](<https://arsenalrecon.com/insights/bitlocker-for-dfir-part-ii>) — Technical discussion of BitLocker considerations during forensic collection.
- [CyLR](<https://github.com/orlikoski/CyLR>) — Collects common system artifacts for incident triage.
- [Guymager](<https://guymager.sourceforge.io/>) — Open-source graphical forensic disk imager.
- [KAPE](<https://www.kroll.com/en/publications/cyber/kroll-artifact-parser-extractor-kape>) — Targeted endpoint artifact collection and parsing.
- [KAPE Files](<https://github.com/EricZimmerman/KapeFiles>) — Community artifact collection targets and processing modules for KAPE.
- [Logicube cloner](<https://www.logicube.com/shop/category/forensics-solutions/>) — Commercial forensic disk imaging and duplication hardware.
- [Velociraptor](<https://docs.velociraptor.app/docs/overview/>) — Endpoint visibility, forensic artifact collection and response on authorized systems.
- [Why cloning SSD disks is hard](<https://blog.elcomsoft.com/2019/01/life-after-trim-using-factory-access-mode-for-imaging-ssd-drives/>) — Explains SSD TRIM and limitations for forensic imaging.
- [Wintriage](<https://www.securizame.com/wintriage-la-herramienta-de-triage-para-el-dfirer-en-windows/>) — Spanish introduction to Windows forensic triage with WinTriage.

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
- [LNK / Jumplist](<https://dfir.pubpub.org/pub/wfuxlu9v/release/1>) — Research on Windows Jump Lists and LNK file evidence.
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

## Browser forensics

- [BrowsingHistoryView](<https://www.nirsoft.net/utils/browsing_history_view.html>) — Aggregates browsing history from supported web browsers.
- [Chrome Forensics](<https://www.forensafe.com/blogs/googlechrome.html>) — Overview of Chrome browser artifacts.
- [Chromium-Based Microsoft Edge From A Forensic Point Of View](<https://www.forensicfocus.com/articles/chromium-based-microsoft-edge-from-a-forensic-point-of-view/>) — Explains Chromium-based Microsoft Edge forensic artifacts.
- [Firefox Forensics](<https://www.forensicfocus.com/articles/firefox-forensics/>) — Article describing Firefox forensic analysis.
- [Firefox Forensics](<https://kb.digital-detective.net/display/BF/Mozilla+Firefox>) — Technical reference for Mozilla Firefox browser artifacts.
- [Hindsight](<https://github.com/RyanDFIR/hindsight>) — Forensic analysis of Chromium-based browser evidence.
- [Internet Explorer Forensics](<https://www.forensafe.com/blogs/internetexplorer.html>) **(historical)** — Internet Explorer artifacts for historical Windows investigations.

## Email & BEC forensics

- [Email forensic investigations](<https://www.forensicfocus.com/articles/email-forensics-investigation-techniques/>) — Overview of techniques for email investigations.
- [Email Forensics](<https://www.metaspike.com/blog/>) — Publisher blog focused on email evidence and forensic analysis.
- [Email Forensics; 2. Headers and Body](<https://medium.com/@p.matkovski/email-forensics-2-headers-and-body-3e6280820983>) — Explains message headers and body examination.
- [Kernel PST Viewer](<https://www.nucleustechnologies.com/es/visor-de-pst.html>) — Viewer for examining PST mailbox contents.
- [Libpff](<https://github.com/libyal/libpff>) — Library and tools for accessing Outlook Personal Folder files.
- [Metaspike CTF – Week 1 – “It’s legit, honest!”](<https://thinkdfir.com/2020/12/21/metaspike-ctf-week-1-its-legit-honest/>) — Email forensics CTF walkthrough for controlled training.
- [Purview audit log: Exchange inbox rules](<https://learn.microsoft.com/en-us/purview/audit-log-search-mailbox-rules>) — Official procedure for investigating mailbox rule changes in authorized Microsoft 365 tenants.

## Document, file & image analysis

- [ExifTool](<https://github.com/exiftool/exiftool>) — Reads and inspects metadata across many file formats.
- [FLARE FLOSS](<https://github.com/mandiant/flare-floss>) — Static extraction of strings from suspicious binaries in isolated forensic analysis.
- [FOCA](<https://github.com/ElevenPaths/FOCA>) — Tool for document metadata inspection and hidden information discovery.
- [Image forensics](<https://github.com/GuidoBartoli/sherloq>) — Image forensic analysis toolkit for examining image characteristics.
- [oletools](<https://github.com/decalage2/oletools>) — Analyzes document structures and embedded content in Office files.
- [peepdf](<http://eternal-todo.com/tools/peepdf-pdf-analysis-tool>) *(HTTP)* — PDF structure analysis tool for examining suspicious documents.
- [YARA-X](<https://github.com/VirusTotal/yara-x>) — Rule-based file and memory classification engine written in Rust.

## Network forensics

- [Checkpoint - Log fields Description](<https://support.checkpoint.com/results/sk/sk144192>) — Vendor reference for Check Point log field interpretation.
- [Fiddler](<http://www.telerik.com/fiddler>) *(HTTP)* — Web traffic inspection and HTTP troubleshooting proxy.
- [Making the Most Out of WLAN Event Log Artifacts](<https://www.sans.org/blog/making-the-most-out-of-wlan-event-log-artifacts/>) — Investigative use of Windows wireless network event logs.
- [My5tery solved](<https://www.securityartwork.es/2019/05/21/my5tery-solved/#more-28294>) — Spanish-language network forensic investigation walkthrough.
- [Palo Alto Networks traffic log fields](<https://docs.paloaltonetworks.com/ngfw/administration/monitoring/use-syslog-for-monitoring/syslog-field-descriptions/traffic-log-fields>) — Vendor field reference for NGFW traffic events; match the deployed PAN-OS version.
- [Suricata EVE JSON output (8.0.0)](<https://docs.suricata.io/en/suricata-8.0.0/output/eve/eve-json-output.html>) — Version-specific reference for IDS/IPS event types and JSON output.
- [Wireshark](<https://www.wireshark.org/>) — Packet capture and protocol analysis.
- [Xplico](<http://www.xplico.org/>) *(HTTP)* — Network forensic analysis utility for captured network traffic.
- [Zeek common logs](<https://docs.zeek.org/en/current/reference/logs/index.html>) — Reference for interpreting structured network monitoring logs.

## Cloud, identity & virtualization

- [AWS CloudTrail](<https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html>) — Official reference for recording and investigating AWS account activity.
- [AWS Security Incident Response User Guide](<https://docs.aws.amazon.com/security-ir/latest/userguide/>) — AWS guidance on incident response and preparation in cloud environments.
- [DFIR-O365RC](<https://github.com/ANSSI-FR/DFIR-O365RC>) — ANSSI module for Office 365 and Azure log collection.
- [Digital Forensic Analysisof Amazon Linux EC2 Instances](<https://www.giac.org/paper/gcfa/13310/digital-forensic-analysis-amazon-linux-ec2-instances/123500>) — Research paper on acquiring and analyzing Amazon EC2 Linux evidence.
- [Google Cloud Audit Logs](<https://docs.cloud.google.com/logging/docs/audit/>) — Audit log types and coverage for Google Cloud resource activity.
- [Hawk](<https://github.com/T0pCyber/hawk>) — PowerShell-based collection of Microsoft 365 incident investigation artifacts.
- [How to conduct live network forensics in GCP](<https://cloud.google.com/blog/products/identity-security/how-to-use-live-forensics-to-analyze-a-cyberattack>) — Google Cloud case study on live network forensic investigation.
- [How to extract a RAM dump from a running VirtualBox machine](<https://andreafortuna.org/2017/06/23/how-to-extract-a-ram-dump-from-a-running-virtualbox-machine/>) — Historical guide to acquiring memory from VirtualBox guests.
- [Microsoft Entra ID sign-in logs](<https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins>) — Reference for interpreting sign-in observations during identity investigations.
- [Microsoft Purview audit log properties](<https://learn.microsoft.com/en-us/purview/audit-log-detailed-properties?view=o365-worldwide>) — Microsoft reference for detailed Unified Audit Log activity fields.
- [Microsoft Purview Audit solutions](<https://learn.microsoft.com/en-us/purview/audit-solutions-overview>) — Overview of Microsoft Purview Audit capabilities and coverage.
- [Microsoft Purview mailbox auditing](<https://learn.microsoft.com/en-us/purview/audit-mailboxes?view=o365-worldwide>) — Microsoft reference for mailbox audit configuration and supported actions.
- [Proxmox RAM dump](<https://forum.proxmox.com/threads/dump-guest-memory.63365/>) — Community discussion of collecting memory from Proxmox guests.

## Application & remote access forensics

- [RDP Bitmap Cache parser.](<https://github.com/ANSSI-FR/bmc-tools>) — ANSSI parser for RDP bitmap cache artifacts.
- [RDP Forensics](<https://dfironthemountain.wordpress.com/2019/02/15/rdp-event-log-dfir/>) — Introduction to Remote Desktop Protocol forensic event logs.
- [Windows RDP-Related Event Logs: Identification, Tracking, and Investigation](<https://ponderthebits.com/2018/02/windows-rdp-related-event-logs-identification-tracking-and-investigation/>) — Reference for identifying and correlating RDP-related Windows events.
- [WhatsApp Web IndexedDB forensic research](<https://www.mdpi.com/1999-5903/12/11/184>) **(historical)** — 2020 study of IndexedDB artifacts associated with WhatsApp Web.

## Detection engineering & threat hunting

- [Google Security Operations UDM overview](<https://docs.cloud.google.com/chronicle/docs/event-processing/udm-overview>) — Official normalized event model reference for interpreting Chronicle telemetry.
- [Google Security Operations UDM search](<https://docs.cloud.google.com/chronicle/docs/investigation/udm-search>) — Official investigation search reference for normalized security events.
- [Hayabusa](<https://github.com/Yamato-Security/hayabusa>) — Windows event log threat hunting and forensic timeline generation with Sigma-based detections.
- [Microsoft Defender XDR advanced hunting schema](<https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables>) — Official table descriptions for interpreting endpoint, identity, email and other hunting telemetry.
- [MITRE ATT&CK Data Components](<https://attack.mitre.org/datacomponents/>) — Telemetry components that support investigative coverage and detection design.
- [MITRE ATT&CK Detection Strategies](<https://attack.mitre.org/detectionstrategies/>) — Official detection strategies for mapping threats to observable behavior.
- [MITRE D3FEND](<https://d3fend.mitre.org/>) — Knowledge base of defensive techniques and their relationship to digital artifacts.
- [Sigma documentation](<https://sigmahq.io/docs/>) — Portable detection-rule format for translating log-based detection logic across SIEMs.

## Threat intelligence

- [MISP Project](<https://www.misp-project.org/>) — Threat intelligence management and structured information sharing, including indicators and context.
- [OASIS STIX/TAXII documentation](<https://oasis-open.github.io/cti-documentation/>) — Standards and reference material for structured threat intelligence representation and exchange.

## Reporting & expert testimony

- [Writing DFIR Reports: A Primer](<https://www.forensicfocus.com/articles/writing-dfir-reports-a-primer/>) — Introduction to structuring digital forensic investigation reports.
- [Writing Tips for IT Professionals](<https://zeltser.com/writing-tips-for-it-professionals/>) — Advice for writing clear technical reports.

## Forensic tool collections

- [Awesome list of digital forensic tools](<https://github.com/ivbeg/awesome-forensicstools>) — Community-maintained directory of forensic tools; check each linked resource.
- [CAINE](<http://www.caine-live.net/>) *(HTTP)* — Linux-based forensic live environment.
- [Didier Stevens - Software](<http://blog.didierstevens.com/my-software/>) *(HTTP)* — Author's security and forensic utility collection.
- [NirSoft Tools](<https://www.nirsoft.net/>) — Collection of Windows utilities; validate tool behavior before case work.
- [SIFT Workstation](<https://www.sans.org/tools/sift-workstation>) — SANS forensic workstation distribution and tool collection.

## Training & datasets

- [DFIR Artifact Museum](<https://github.com/AndrewRathbun/DFIRArtifactMuseum>) — Research collection of operating-system artifacts for parser validation and training.
- [Digital Corpora - Forensic Images & Scenarios](<https://digitalcorpora.org/>) — Public forensic image and scenario collections for research and training.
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

## Career & certifications

- [GCFA - GIAC Certified Forensic Analyst](<https://www.giac.org/certifications/certified-forensic-analyst-gcfa>) — GIAC certification information for advanced forensic analysts.
- [Introduction to DFIR](<https://sroberts.medium.com/introduction-to-dfir-d35d5de4c180>) — Introductory career and discipline overview for aspiring DFIR practitioners.

---

Initial source: *Incident Response - DFIR Rooted 2025*, tab *Hoja 1*. This independent index links to external resources; their materials remain the property of their respective authors. No original documents, binaries, forensic images or restricted share links are redistributed.
