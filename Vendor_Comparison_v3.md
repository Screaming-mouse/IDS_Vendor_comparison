# IDS Vendor Evaluation — Comparative Scorecard v3
**Vendors:** Forescout eyeInspect vs. Tenable OT Security  
**Criteria Reference:** IDS_PoC_Success_Criteria.md v1.0  
**Prepared By:** Electric Machine Control  
**Date:** 2026-05-12  

> **Scope Note:** The lab uses SEL-2740S SDN switches for network segmentation. SDN is the transport infrastructure, not the focus of this evaluation. The IDS sensor receives traffic via a mirror flow rule programmed into the SDN controller — functionally equivalent to a traditional SPAN port from the sensor's perspective. This evaluation focuses on OT/ICS monitoring capability, protocol depth, operational fit, and CIP-015 compliance support.

> **Rating Key:** ✅ Confirmed &nbsp; ⚠️ Partial / Needs Clarification &nbsp; ❌ Not Supported / Not Addressed &nbsp; ❓ Unknown — requires vendor response

> **Reference Key:** *Criteria IDs* refer to IDS_PoC_Success_Criteria.md (S# = Success, F# = Failure, U# = Usage). *Q refs* refer to questionnaire section numbers in the vendor response documents (e.g., Q1.7 = Section 1, Question 7).

---

## 1. Passive Monitoring & Network Safety

The most important baseline for any IDS in a protection relay environment is that it cannot affect operations. Both vendors claim passive monitoring as their primary mode, but the implementations differ.

| Aspect | Forescout | Tenable OT | Criteria / Q Ref |
|---|---|---|---|
| Primary monitoring method | Passive DPI via SPAN/TAP | Passive DPI via SPAN/TAP | S1 · Q1.7 |
| Active scanning default state | **On by default** — SNMP polling, CLI/SSH to switches, DHCP fingerprinting, 802.1x monitoring | **Off by default** — must be explicitly enabled per sensor by an administrator | S1 · F1 · F7 · Q1.7 |
| Can active features be fully disabled? | Yes, configurable | Yes, not applicable by default | S1 · F1 · Q1.7 |
| Risk to protection VLANs | ⚠️ Active features must be explicitly disabled before deployment on relay segments | ✅ Passive by default; lower risk | S1 · F1 · F7 · Q1.7 |
| Traffic generated toward monitored devices | ⚠️ Risk unless configured off | ✅ Zero during normal passive operation | S1 · F1 · Q1.7 |

**Verdict:** Tenable's passive-first architecture is a better fit for a protection relay environment where injecting any traffic toward relays is unacceptable. Forescout can be made safe but requires deliberate configuration and verification.

---

## 2. IEC-61850 / GOOSE Protocol Depth

This is the most critical protocol in the lab. GOOSE carries relay protection signals between SEL relays across the PRP pairs, and the RTAC subscribes as a data concentrator.

| Capability | Forescout | Tenable OT | Criteria / Q Ref |
|---|---|---|---|
| IEC-61850 / GOOSE DPI | ✅ Claimed (300+ protocol library) | ✅ Claimed (explicit support) | S4 · Q1.8 |
| GOOSE APPID identification | ⚠️ Not specifically confirmed | ⚠️ Not specifically confirmed | S4 · S16 · Q1.8 |
| Dataset reference / logical node mapping | ❓ Not described | ✅ Imports SCD and ICD files — maps logical nodes and data objects before traffic is observed | S4 · S16 · Q1.8 |
| stNum / sqNum decode visible in UI | ❓ Not addressed | ⚠️ Likely given SCD support — requires lab confirmation | S16 · Q1.8 |
| GOOSE heartbeat / dropout detection | ❓ Not addressed | ⚠️ Baseline deviation would detect dropout — per-publisher heartbeat interval tracking not confirmed | S5 · F3 · Q1.8 |
| MMS support | ✅ Listed | ✅ Listed | Q1.8 |
| ICD file import (IED capability) | ❌ Not mentioned | ✅ Explicitly supported | S4 · Q1.6 |
| SCD file import (substation configuration) | ❌ Not mentioned | ✅ Explicitly supported | S4 · Q1.6 |

**Verdict:** Tenable OT has a materially stronger IEC-61850 story. The ability to import SCD and ICD files means the platform understands the substation architecture before it sees the first packet — GOOSE dataset bindings, logical nodes, and IED relationships are pre-populated. Forescout's GOOSE support is asserted but not substantiated with the same depth. Both need lab verification for stNum/sqNum and heartbeat detection.

---

## 3. Other OT Protocol Support

| Protocol | Forescout | Tenable OT | Criteria / Q Ref |
|---|---|---|---|
| DNP3 | ✅ Claimed | ✅ With unauthorized command / master address alerting | S6 · Q1.8 |
| Modbus TCP | ✅ Claimed | ✅ Per-function-code and per-register alerting explicitly described | S7 · Q1.8 |
| OPC UA / DA | ✅ | ✅ | Q1.8 |
| IEC 60870-5-104 | ✅ | ✅ | Q1.8 |
| ICCP / TASE.2 | ✅ | ✅ | Q1.8 |
| Protocol anomaly detection depth | ⚠️ General anomaly detection described | ✅ Function codes, register addresses, command details extracted per protocol | S6 · S7 · F8 · Q1.8 |
| Number of OT protocols supported | 300+ | 40+ (deep decode) | Q1.8 |

**Verdict:** Forescout claims a larger protocol library (300+), but Tenable provides more specific evidence of depth for the protocols that matter in this environment (Modbus per-register, DNP3 unauthorized master). Breadth vs. depth tradeoff. For this lab, depth on a small set of protocols matters more than breadth.

---

## 4. PRP (Parallel Redundancy Protocol) Handling

Switches 1–4 are in PRP pairs carrying relay GOOSE traffic. A sensor on a mirrored PRP ring will see two copies of every frame. Incorrect handling produces phantom assets or chronic false positives.

| Aspect | Forescout | Tenable OT | Criteria / Q Ref |
|---|---|---|---|
| PRP mentioned in questionnaire response | ❌ | ❌ | S10 · F5 · Key Question 5 |
| PRP frame deduplication | ❓ Unknown | ❓ Unknown | S10 · F5 |
| Risk of phantom assets from duplicate frames | ❓ Unassessed | ❓ Unassessed | F5 |
| PRP supervision frame handling | ❓ Unknown | ❓ Unknown | S10 · Key Question 5 |

**Verdict:** This is a shared gap. Neither vendor addressed PRP. Given the lab topology, this must be a pre-PoC question for both vendors. If either platform double-counts PRP frames, it will fail F5 (persistent duplicate assets) immediately.

---

## 5. Transient Device Detection

| Capability | Forescout | Tenable OT | Criteria / Q Ref |
|---|---|---|---|
| New asset detection from traffic | ✅ Near real-time | ✅ Near real-time (seconds) | S8 · F4 · Q1.11 |
| Alert content (MAC, port, timestamp) | ✅ | ✅ | S8 · Q2.13 |
| Detection without active scanning | ✅ | ✅ | S8 · Q1.7 |
| Estimated detection latency | Near real-time (seconds) | Subsecond to 2–3 seconds | S8 · F4 · Q2.8 |

**Verdict:** Comparable. Both detect new devices from passive traffic observation within seconds.

---

## 6. Baselining and False Positive Management

| Aspect | Forescout | Tenable OT | Criteria / Q Ref |
|---|---|---|---|
| Baseline learning approach | Automatic learning mode with rule creation | Policy-based with supervised approval — deviations presented for human review | S3 · Q1.11 |
| Automatic vs. manual approval of new patterns | Automatic (configurable) | **Manual approval required** — no auto-acceptance of new patterns | S3 · Q1.15 |
| Baseline adaptation philosophy | Auto-evolves; user can override | OT best practice: never auto-approve; all changes correlated with change management | Q1.15 |
| Manual baseline definition | ✅ Can blacklist/whitelist | ✅ Explicitly define allowed communications before they are observed | Q1.14 |
| Maintenance window suppression | ✅ Configurable | ✅ Time-based exclusions per source/destination/protocol/operation | S9 · U2 · Q1.13 |
| Exclusion granularity | Broad (IP, subnet, device type) | Fine-grained (source IP + destination IP + port + protocol + time window + specific operation) | S9 · U2 · Q2.24 |
| Typical steady-state alert volume | <200/day per 100k endpoints | <10–20/day post-tuning in stable environment | F6 · Q2.14 |
| Baseline import/export between sites | ⚠️ Via BigFix plugin — complex | ⚠️ Export as documentation; direct import not supported | Q1.16 |
| Re-baselining required after maintenance | No — auto-adapts | No — maintenance activities generate deviation events that can be whitelisted | S9 · Q1.13 |

**Verdict:** Tenable's manual approval model is more appropriate for a CIP environment — automatic baseline adaptation could theoretically allow an attacker to gradually normalize malicious behavior. Forescout's automatic model is operationally easier but philosophically misaligned with change management discipline in a protection environment. Tenable's exclusion granularity (down to specific operation type within a time window) is notably better.

---

## 7. Alert Investigation & Forensics

| Capability | Forescout | Tenable OT | Criteria / Q Ref |
|---|---|---|---|
| Per-event PCAP export | ❓ Not described | ✅ Right-click any event → "Export Conversation as PCAP" | S17 · Q2.15 |
| Full PCAP download (time range) | ❓ Not described | ✅ Download PCAP.gz files from Data Collection section | S17 · Q2.15 |
| PCAP storage capacity (hardware) | Not stated | ✅ 2 TB dedicated rolling storage | S17 · Q1.10 |
| PCAP retention configurability | ❓ | ✅ 7 / 30 / 90 day options or selective capture | S17 · Q1.10 |
| Alert detail (source, dest, protocol, operation) | ✅ Standard fields | ✅ + MITRE ATT&CK technique ID, suggested mitigations | S13 · Q2.13 |
| MITRE ATT&CK for ICS mapping | ⚠️ Not explicitly described | ✅ 16 techniques across 7 tactics, mapped to built-in policies | Q2.11 |
| Collaboration (multiple analysts) | ✅ Case management, comments, ServiceNow/JIRA integration | ✅ Shared event status, comments, audit trail; external ITSM via API | Q2.16 |
| Event retention | 3 days default (configurable) | **Indefinite** — all events retained until manually removed | S13 · CIP R2 · Q2.13 |

**Verdict:** Tenable is significantly stronger for incident investigation. Per-event PCAP export is a material capability for CIP-015 R2 evidence and forensic investigation. Forescout's 3-day default event retention is a concern for CIP-015 R2 compliance — extended retention requires SIEM integration. Tenable retains events indefinitely.

---

## 8. Custom Vulnerability Management (SEL Service Bulletins)

SEL publishes Service Bulletins for security issues in their devices that frequently have no CVE assigned. The IDS must be able to flag affected devices regardless of CVE availability.

| Capability | Forescout | Tenable OT | Criteria / Q Ref |
|---|---|---|---|
| CVE-based vulnerability detection | ✅ Industrial Threat Library, monthly updates | ✅ Daily plugin updates with VPR scoring | S18 · Q2.3 |
| OT/ICS-specific CVE library | ✅ | ✅ | S18 · U11 · Q2.3 |
| Custom non-CVE vulnerability records | ⚠️ Custom threat feeds supported (CSV, STIX/TAXII, YARA) — asset/firmware matching unclear | ❌ Vulnerability system is plugin/CVE-based; no non-CVE custom record capability described | S19 · Q2.3 |
| Match custom record to specific firmware version on matched asset | ❓ Unconfirmed | ❌ Not supported | S19 · Key Question 6 |
| Custom records persist across threat feed updates | ❓ Unconfirmed | ❌ Not mentioned | S20 · Key Question 6 |
| Vulnerability priority / risk scoring | ✅ Risk scoring by asset | ✅ VPR score (0–10), updated daily, predicts exploitation likelihood | S18 · Q2.6 |

**Verdict:** Neither vendor fully satisfies S19/S20 as written. Forescout is closer — custom threat content imports exist and may be adaptable to SEL Service Bulletins, but firmware-version matching against a specific asset is unconfirmed. Tenable's plugin architecture does not appear to support non-CVE custom records. This requires direct clarification from both vendors before PoC.

---

## 9. CIP-015 Compliance Support

| Requirement | Forescout | Tenable OT | Criteria / Q Ref |
|---|---|---|---|
| R1 — Internal network security monitoring | ✅ Asset discovery, traffic analysis, anomaly detection | ✅ Continuous passive monitoring, policy-based detection | S13 · Q3.2 |
| R2 — Data retention for anomalous events | ⚠️ 3-day default on-platform; requires SIEM for extended retention | ✅ Indefinite on-platform retention; SIEM integration for off-platform | S13 · Q3.3 |
| R3 — Data protection from unauthorized modification | ✅ Audit logs, RBAC | ✅ Audit logs, RBAC, role-based zone permissions | S14 · Q3.4 |
| Audit logs (user, timestamp, action) | ✅ Username, IP, timestamp, action, success/fail | ✅ Time, description, user — exportable to syslog | S13 · Q3.5 |
| Pre-built CIP-015 reports | ✅ CIP-015 mapped dashboards and compliance reports | ⚠️ Compliance Dashboard available; no pre-built CIP-015 PDF report | Q3.1 |
| Report export formats | ✅ PDF, CSV, DOCX | ⚠️ Executive Summary PDF + raw CSV; no dedicated CIP audit PDF | Q3.7 |
| Evidence for NERC auditors | ✅ Policy log, compliance status, multi-site export | ⚠️ CSV export of events/findings; no auditor-ready formatted report | Q3.7 |

**Verdict:** Forescout has a stronger compliance reporting story — pre-built CIP-015 mapped reports exportable as PDF/DOCX are a meaningful advantage when preparing for a NERC audit. Tenable's compliance tooling requires more manual assembly of evidence. Forescout's 3-day on-platform event retention is a notable weakness for R2 — this must be solved with SIEM integration.

---

## 10. Air-Gapped Operation

Both platforms are deployed in an isolated lab environment with no internet connectivity.

| Aspect | Forescout | Tenable OT | Criteria / Q Ref |
|---|---|---|---|
| Operates fully air-gapped | ✅ | ✅ | Q2.5 |
| License validation without internet | ⚠️ Requires internet or proxy **daily** for license authentication; license revoked after 30 days without validation | ✅ No internet required for licensing or core operation | Q2.5 |
| Threat intelligence updates (air-gapped) | ✅ Manual file transfer; quarterly + hotfixes | ✅ Manual file transfer; 4 update packages (ISO, DFE, Plugins, IDS sigs) | U11 · Q2.1 · Q2.2 · Q2.3 |
| Update file sizes | Not stated | ISO ~4.5 GB; Plugins ~787 MB; IDS sigs ~13.8 MB; DFE ~38.6 MB | Q2.2 |
| Core functionality loss without internet | Minor (license validation only) | None — over 30% of customers run fully air-gapped | Q2.5 |
| Monitoring gap during software update | Minimal (runtime updates no downtime; core upgrades brief restart) | **15–60 minutes** monitoring gap during software updates — explicitly acknowledged | U9 · Q2.18 · Q2.19 |

**Verdict:** Tenable has a stronger air-gapped story with no licensing dependency on internet connectivity. Forescout's daily license validation requirement against an internet-accessible server is a meaningful operational concern for a fully isolated substation environment. Tenable's 15–60 minute monitoring gap during software updates is a known limitation but manageable if scheduled during maintenance windows.

---

## 11. High Availability & Resilience

| Aspect | Forescout | Tenable OT | Criteria / Q Ref |
|---|---|---|---|
| High availability supported | ✅ Active/standby HA pairing — failover typically within 10 minutes | ❌ HA not currently supported | Q7.5 |
| Single point of failure | Mitigated by HA pairing | ⚠️ ICP is a single point of failure | Q7.5 |
| Remote appliance autonomy during manager outage | ✅ Appliances retain policy/config locally | N/A | Q7.5 |
| Disaster recovery | ✅ HA pairs, remote recovery, AES-256 encrypted backups via SFTP/SCP | ✅ Backup/restore via Cockpit; backup size 1.5–5 GB; restores to any hardware or VM | Q2.20 · Q7.6 |
| Geographic redundancy | ✅ Multi-region cluster failover | ❌ Not built in | Q7.6 |

**Verdict:** Forescout wins on resilience. Tenable OT has no HA — the ICP is a single point of failure. For a production substation environment, this would need to be addressed (redundant ICP as a VM on existing infrastructure, or relying on the backup/restore process). In a lab PoC context this is acceptable, but it needs to be in scope for a production decision.

---

## 12. Support & Operational Cost

| Aspect | Forescout | Tenable OT | Criteria / Q Ref |
|---|---|---|---|
| Base support tier | 24/7/365 included | 12×5 only (business hours) | U10 · Q5.3 |
| Severity 1 response time (base) | <1 hour | 24 hours (default) | U10 · Q5.4 |
| Severity 1 response time (premium) | <1 hour (included) | <2 hours (Advanced), <1 hour (Premier) — additional cost | U10 · Q5.4 |
| 24/7 support availability | ✅ Included | ⚠️ Requires premium add-on | U10 · Q5.3 |
| On-site support | ✅ Available | ❌ Not offered | Q5.3 |
| Training format | Instructor-led (3–5 day courses), self-paced Academy | 1-hr self-paced intro (free) + 2-day instructor-led ($2,200 MSRP) | Q5.1 · Q5.2 |
| Professional services (remote deployment) | Available — pricing via partner | $20,800 MSRP (Quick Start Remote) | Q5.5 |
| Licensing model | $28,500 per 1,000 devices (minimum) | $55/asset (100–1,000 assets); ~$30/asset above 1,000 | Q6.1 · Q6.2 |
| Lab-scale cost (est. ~20 assets) | ~$28,500 minimum (1,000-device floor) | ~$1,100 | Q6.2 |
| User community / knowledge base | ✅ Forescout Customer Portal, documentation portal | ✅ Connect.tenable.com, docs.tenable.com, developer portal, GitHub | Q5.6 |

**Verdict:** Forescout's 24/7 support included at base is a significant advantage for a protection environment where incidents are always Severity 1. At lab scale, Tenable's per-asset pricing is far more cost-effective. At production scale (hundreds of assets), the gap narrows. Forescout's 1,000-device floor means there's a cost floor regardless of how few assets are being monitored.

---

## 13. Expanded Scope (CIP-015-2 Future Requirements)

CIP-015-2 is expected to extend monitoring to EACMS, PACS, and SCI around 2029–2030.

| Scope | Forescout | Tenable OT | Criteria / Q Ref |
|---|---|---|---|
| Authentication servers (AD, RADIUS, TACACS+) | ✅ Native integration, monitors authentication events | ⚠️ Tenable Identity Exposure (separate product, additional cost) | Q4.1 |
| VPN gateways / remote access | ✅ Native integration with Cisco, Palo Alto, Fortinet VPN | ❌ Out of scope for Tenable OT | Q4.2 |
| Jump / bastion hosts | ✅ Monitors network posture and connections | ⚠️ Vulnerability scanning only; active monitoring out of scope | Q4.3 |
| Physical access control systems (PACS) | ⚠️ Custom scripting / API; no native integration | ❌ Not addressed | Q4.4 |
| CIP-EACMS/PACS filtering on shared networks | ✅ Asset tagging and policy filtering | ⚠️ Monitors OT assets only; non-CIP traffic out of scope | Q4.7 |

**Verdict:** Forescout has a meaningfully stronger position for CIP-015-2 expanded scope requirements. Tenable OT is explicitly scoped to OT assets — expanded monitoring for EACMS, PACS, and SCI would require separate Tenable products at additional cost.

---

## 14. Summary Scorecard

| Category | Forescout | Tenable OT | Winner | Key Criteria |
|---|---|---|---|---|
| Passive monitoring safety | ⚠️ Requires configuration | ✅ Passive by default | **Tenable** | S1 · F1 · F7 |
| IEC-61850 / GOOSE depth | ⚠️ Asserted, not substantiated | ✅ SCD/ICD import, logical node mapping | **Tenable** | S4 · S5 · S16 · F8 |
| Other OT protocol depth | ⚠️ Breadth over depth | ✅ Per-function-code, per-register detail | **Tenable** | S6 · S7 |
| PRP handling | ❓ Not addressed | ❓ Not addressed | **Tie — both must answer** | S10 · F5 |
| Transient device detection | ✅ | ✅ | **Tie** | S8 · F4 |
| Baseline / false positive management | ⚠️ Auto-evolves | ✅ Manual approval, granular exclusions | **Tenable** | S9 · F6 · U2 |
| Forensics / PCAP per event | ❓ Not confirmed | ✅ Right-click export, 2 TB rolling | **Tenable** | S17 |
| Custom non-CVE vulnerability records | ⚠️ Partial | ❌ Not supported | **Forescout** | S19 · S20 |
| CIP-015 compliance reporting | ✅ Pre-built reports, PDF/DOCX export | ⚠️ CSV + executive summary only | **Forescout** | Q3.1 · Q3.7 |
| CIP-015 R2 data retention | ⚠️ 3-day default; SIEM required | ✅ Indefinite on-platform | **Tenable** | S13 · Q3.3 |
| Air-gapped licensing | ⚠️ Daily internet validation required | ✅ No internet dependency | **Tenable** | Q2.5 |
| High availability | ✅ Active/standby HA | ❌ Not supported | **Forescout** | Q7.5 |
| Support SLA (24/7 Sev 1) | ✅ Included at base | ⚠️ Premium add-on required | **Forescout** | U10 · Q5.3 · Q5.4 |
| Future CIP-015-2 expanded scope | ✅ EACMS/PACS/VPN capability | ⚠️ OT-only; additional products required | **Forescout** | Q4.1–Q4.7 |
| Lab-scale cost | ⚠️ High (1,000-device floor) | ✅ Per-asset pricing | **Tenable** | Q6.1 · Q6.2 |

**Overall:** Tenable OT leads on OT/ICS monitoring depth, passive safety, and forensic capability — the things that matter most in a relay protection environment. Forescout leads on platform maturity, resilience, compliance reporting, support SLA, and future-scope readiness.

---

## 15. Recommendation

**For this PoC, Tenable OT is the stronger candidate for core IDS evaluation** based on:
- Safer passive posture for a protection relay environment
- Deeper IEC-61850/GOOSE support including SCD/ICD file import
- Per-event PCAP export for CIP-015 R2 evidence
- Indefinite on-platform event retention
- Honest, specific responses about capabilities and limitations

**If the evaluation scope expands to EACMS/PACS (CIP-015-2 preparation) or if HA is a hard requirement for production, Forescout must be revisited.** Forescout also has a stronger path for SEL Service Bulletin tracking via custom threat feed ingestion.

**Pre-PoC actions required for both vendors:**
1. Confirm how the sensor receives traffic from an SDN mirror flow rule (confirm SPAN-equivalent behavior from the sensor's perspective) — *S1 · S2*
2. Confirm PRP frame deduplication capability — provide documented test results or reference deployment — *S10 · F5*
3. Clarify custom non-CVE vulnerability record support with asset/firmware-version matching — *S19 · S20 · Key Question 6*
4. Forescout: provide written confirmation that all active polling (SNMP, CLI, DHCP, 802.1x) is disabled before connection to protection VLANs — *S1 · F1 · F7 · Q1.7*
5. Tenable: provide written confirmation of GOOSE stNum/sqNum decode visibility in the platform UI — *S16 · Q1.8*

---

*v3 — Added criteria and questionnaire section references to all comparison rows*  
*v2 — Revised to focus on OT/ICS monitoring capability; SDN noted as transport infrastructure only*  
*Based on written questionnaire responses — no lab testing conducted*
