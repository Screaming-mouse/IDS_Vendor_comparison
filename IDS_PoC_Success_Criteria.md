# OT/ICS Intrusion Detection System — Proof of Concept Evaluation Criteria
**Revision:** 1.0  
**Prepared By:** Electric Machine Control  
**Applies To:** Any IDS/IDMS vendor evaluated against this lab environment  

---

## Lab Environment Reference

| Component | Details |
|---|---|
| Switches | 5× SEL-2740S SDN (Software Defined Networking), 1 Gbps fiber ring topology |
| SDN Controller | SEL-5056 (or site-deployed equivalent) — programs OpenFlow rules to all five switches |
| PRP Pairs | SW1+SW2 → Relay pair A; SW3+SW4 → Relay pair B |
| Protocol – Protection | IEC-61850 GOOSE (peer-to-peer multicast, flow-controlled by SDN) |
| Protocol – SCADA | DNP3 (SCADA polling RTAC) |
| Protocol – Field Device | Modbus (battery charger on SW5) |
| Data Concentrator | SEL RTAC (subscribed to GOOSE, polled by SCADA) |
| Asset Management / PAM | SEL Blueframe (event collection, engineering access) |
| SCADA Connection Point | SW5 (RTAC, SCADA gateway, ancillary devices) |

> **SDN Note:** Because the SEL-2740S is an SDN switch, traffic forwarding is governed by OpenFlow rules pushed by the SDN controller — not traditional MAC flooding. The IDS sensor must receive traffic via a dedicated mirror/span flow rule programmed into the SDN controller, not a conventional SPAN port. This affects sensor placement, visibility scope, and the interaction between the IDS and the SDN control plane.

---

## 1. Success Criteria

The PoC is considered **successful** if all Tier 1 criteria and at least 80% of Tier 2 criteria are met.

### Tier 1 — Must Pass

| # | Criterion | Verification Method |
|---|---|---|
| S1 | Passive-only monitoring — sensor generates zero traffic on protection VLANs and does not interact with the SDN control plane | Packet capture on mirror flow confirms no injected frames; SDN controller logs show no unauthorized flow requests |
| S2 | Mirror/span flow rules in the SDN controller correctly replicate all inter-relay GOOSE traffic to the sensor without affecting forwarding latency | Confirm GOOSE timing before/after mirror rule installation; latency delta < 1 ms |
| S3 | Asset baseline established for all five SEL-2740S SDN switches within 72 hours of deployment | Platform asset inventory shows all 5 switches with correct firmware version, IP, and role |
| S4 | All IEC-61850 GOOSE publishers and subscribers automatically classified without manual tuning | Asset view shows relay GOOSE dataset bindings (APPID, dataset reference) correctly attributed |
| S5 | GOOSE heartbeat interruption detected within one missed interval (≤ configured heartbeat period) | Simulate GOOSE dropout — alert fires before next expected heartbeat |
| S6 | DNP3 session between RTAC and SCADA gateway is baselined; any anomalous master address or unsolicited response triggers alert | Inject out-of-sequence DNP3 response — alert generated |
| S7 | Modbus device (battery charger) discovered and function code baseline captured | Asset shows Modbus device; alert on unexpected function code write |
| S8 | Transient device detection — any new MAC/IP on any monitored flow triggers alert within 60 seconds | Connect unknown laptop to lab switch port — alert fires with port/MAC detail |
| S9 | Authorized maintenance tool sessions (e.g., engineering access software) are distinguished from relay-to-relay traffic and do not generate false positives during a scheduled maintenance window | Conduct simulated maintenance session; no spurious alerts |
| S10 | PRP duplicate frame handling — sensor does not double-count assets or generate false anomalies due to PRP redundant frames on the mirrored flow | Inspect asset count; no phantom duplicates in inventory |

### Tier 2 — Should Pass

| # | Criterion | Verification Method |
|---|---|---|
| S11 | Vendor demonstrates understanding of SDN flow-based visibility gaps — can identify which traffic is NOT mirrored and document blind spots | Whiteboard session: vendor maps mirror coverage against SDN flow table |
| S12 | SDN controller events (flow rule add/delete/modify) are ingested and correlated with observed network behavior changes | Modify a flow rule; confirm the platform correlates the controller event with observed traffic change |
| S13 | NERC CIP-015 logging fields present in every alert (asset, timestamp, event type, severity, network zone) | Export alert report; audit fields against CIP-015 internal network monitoring requirements |
| S14 | Role-based access control enforced — read-only analyst role cannot modify baselines | Log in as analyst; confirm baseline edit controls are disabled |
| S15 | Alert forwarded to syslog/SIEM within 30 seconds of detection | Inject anomaly; confirm syslog receipt timestamp |
| S16 | IEC-61850 dataset decode demonstrated (GOOSE APPID, dataset reference, stNum/sqNum visible in UI) | Drill into a captured GOOSE frame in the platform UI |
| S17 | Historical pcap retrieval available for any alert event | Retrieve pcap for a triggered alert; open in a packet analyzer |
| S18 | Asset risk scoring updates automatically when a device firmware version is identified as vulnerable via threat intelligence feed | Confirm CVE correlation for a known SEL firmware version |
| S19 | Platform supports manual entry of custom vulnerability records (e.g., SEL Service Bulletins) that are not assigned a CVE — record must include affected asset type, firmware version range, severity, and free-text description | Enter a known SEL Service Bulletin manually; confirm it appears in the asset risk view for a matched device and generates an alert or flag |
| S20 | Custom vulnerability records persist across platform updates and are not overwritten by vendor threat intelligence feed refreshes | Install a feed update after entering a custom record; confirm the record is unchanged |

---

## 2. Failure Criteria

The PoC is considered **failed** if any of the following occur:

| # | Criterion |
|---|---|
| F1 | Sensor or platform injects any traffic onto protection VLANs or PRP pair segments |
| F2 | Sensor or platform issues any OpenFlow messages to the SDN controller (active interaction with control plane) |
| F3 | GOOSE dropout alert latency exceeds 2× the configured heartbeat interval |
| F4 | Transient device goes undetected for more than 5 minutes after connecting to any monitored port |
| F5 | PRP architecture causes persistent duplicate asset entries or unresolvable false positives |
| F6 | More than 5% false-positive alert rate during a 24-hour steady-state observation window (heartbeat traffic only) |
| F7 | Any platform-induced disruption to relay protection operation or SCADA polling |
| F8 | Inability to decode IEC-61850 GOOSE at the dataset/attribute level (raw bytes only is not acceptable) |
| F9 | Alert data cannot be exported in a format compatible with the site SIEM or CIP-015 log retention requirements |
| F10 | Vendor cannot explain or document which traffic flows are not visible to the sensor due to SDN flow rule scoping |

---

## 3. Usage / Operational Criteria

These criteria evaluate long-term fit for production deployment.

### 3.1 Day-to-Day Operations

| # | Criterion |
|---|---|
| U1 | Operators can acknowledge and annotate alerts without vendor assistance |
| U2 | Scheduled maintenance windows can be configured to suppress expected alerts (e.g., engineering access sessions, firmware upgrades) |
| U3 | Asset inventory can be exported to CSV/JSON for integration with existing asset management processes |
| U4 | Dashboard provides single-pane view segmented by network zone (protection ring vs. SCADA segment) |
| U5 | Mirror flow rules can be updated in the SDN controller without requiring sensor redeployment or full re-baselining |

### 3.2 Integration

| # | Criterion |
|---|---|
| U6 | Syslog/CEF output confirmed compatible with [site SIEM — specify] |
| U7 | REST API available for programmatic alert retrieval |
| U8 | Supports active directory / LDAP integration for operator authentication |

### 3.3 Scalability & Support

| # | Criterion |
|---|---|
| U9 | Vendor can articulate upgrade path for sensor software without requiring relay downtime or SDN flow rule changes |
| U10 | Support SLA documented (response time for Severity 1 issues in a protection environment) |
| U11 | Vendor provides ICS/OT-specific threat intelligence feed updates (not just IT CVE feeds) |
| U12 | Vendor has documented experience deploying the platform in SDN-controlled OT environments (reference or case study) |

---

## 4. Test Scenarios Summary

| Scenario | Type | Expected Outcome |
|---|---|---|
| Connect unknown laptop to SW5 | Transient device | Alert within 60 s — MAC, port, timestamp |
| Disconnect one GOOSE publisher relay | Protocol anomaly | Heartbeat timeout alert |
| Send unauthorized Modbus write to battery charger | Protocol anomaly | Alert on unexpected function code |
| Initiate authorized maintenance session (scheduled) | Authorized / suppressed | No alert during window; session logged |
| Initiate authorized maintenance session (unscheduled) | Unauthorized access | Alert generated |
| Replay stale GOOSE frame (stNum rollback) | Protocol attack | Alert on stNum/sqNum anomaly |
| Force DNP3 reset link from unauthorized source | Protocol anomaly | Alert on unexpected master address |
| Backup DNP3 Client poll from unknown addr or port | Protocol anomaly | Alert on unexpected master address  |
| Add unauthorized flow rule to SDN controller | Control plane attack | Alert on new/unexpected flow rule correlated to traffic change |
| Delete mirror flow rule from SDN controller | Visibility loss | Alert or warning that sensor coverage has changed |
| Enter SEL Service Bulletin as custom vulnerability record | Vulnerability management | Matched asset flagged in risk view |
| Observe PRP ring under normal operation for 24 hours | Baseline / false positive | Zero alerts; no phantom assets |

---

## 5. Key Questions for Vendor at Kickoff

1. How does the sensor receive traffic from SEL-2740S SDN switches — does it require a specific OpenFlow mirror action, and who manages that flow rule (vendor or customer)?
2. Can the platform ingest SDN controller logs/events (flow table changes) in addition to mirrored packet data?
3. What is the platform's documented behavior when a mirror flow rule is removed or modified — does it alert on its own visibility loss?
4. Has the platform been deployed in an SDN-controlled substation environment previously? Can the vendor provide a reference?
5. How does the platform handle PRP supervision frames — are they filtered before analysis or do they appear as protocol noise?
6. Can operators manually enter custom vulnerability records such as SEL Service Bulletins that have no CVE? What fields are supported, and are those records preserved across threat intelligence feed updates?

---

## 6. Scoring Summary

| Category | Weight |
|---|---|
| Tier 1 Success Criteria (S1–S10) | Pass/Fail gate |
| Tier 2 Success Criteria (S11–S20) | 40% |
| Failure Criteria (none triggered) | Pass/Fail gate |
| Usage / Operational Criteria (U1–U12) | 60% |


---

| Vendor | Evaluation Date | Evaluator | Notes |
|---|---|---|---|
| | | | |
| | | | |

---

*Document version 1.0 — vendor-agnostic edition*  
*Original criteria developed for SEL-2740S SDN lab environment*
