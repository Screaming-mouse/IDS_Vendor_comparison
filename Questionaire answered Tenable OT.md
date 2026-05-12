NERC CIP-015 Vendor Capability Questionnaire
Vendor Name: Tenable
Product: Tenable OT Security, SecurityCenter
Evaluated By:
Date: March 23, 2026
Glossary:
INSM: Internal Network Security Monitoring
IDS: Intrusion Detection system
SIEM: Security Information and Event Management
EMACS: Electronic Access Control or Monitoring Systems.
PACS: Physical Access Control Systems
SCI: Shared Cyber Infrastructure
ESP: Electronic Security Perimeter
Section 1: Acquisition and Installation
Hardware and Deployment
1.1 What device or devices do I need to purchase? List all hardware components
(sensors, appliances, servers, storage) and their specifications.
Required Components:
• ICP (Industrial Core Platform) - This is the primary management console
and analysis engine
• Can be deployed as a virtual machine (no hardware cost) on your own
hypervisor
• Can be purchased from Tenable as a turnkey appliance (IEI or Dell
hardware)
• Acts as the "brain" of the system, performing analysis and management
functions
Optional Components:
• Sensors - Extend visibility across multiple network segments
• Virtual sensors on your own hardware are available at no additional cost
• Can be purchased from Tenable as small form factor turnkey appliances
• Sensors collect traffic via SPAN/TAP and send data to the ICP for analysis
• OT Enterprise Manager - For managing multiple sites centrally• Typically deployed as a virtual machine at one site or in cloud (AWS/Azure)
• Required when managing a handful of sites or more
Documentation:
• Solution Architecture:
https://docs.tenable.com/OT-security/Content/Introduction/SolutionArchitecture.
htm
• Hardware Specifications:
https://docs.tenable.com/OT-security/Content/Hardware/HardwareSpecification
s.htm
1.2 Where do I need to physically install these devices? Describe placement
requirements relative to the ESP, network topology, and monitored assets.
Typical Deployment:
• ICP: Usually deployed at the plant/control center
• If physical appliance: Install in data center/server room with network access
• If virtual: Can run on any hypervisor (VMware, Hyper-V, Proxmox, KVM)
• Requires connectivity to management network and access to network
switch(es) for SPAN/mirror port traffic
• Sensors: Deploy at strategic monitoring points across the network
• Positioned to receive SPAN/TAP traffic from critical network segments
• Can be deployed inside the Electronic Security Perimeter (ESP) to monitor
OT traffic
• Can be deployed at multiple locations to extend visibility across zones
• Sensors centralize collected traffic and forward to the ICP for analysis
Network Placement:
• The ICP connects to a management network for administrative access and
sensor communication
• Monitoring interfaces (receiving SPAN/TAP traffic) should be on dedicated
network interfaces
• For multi-site deployments, sensors at each site communicate with central
ICP or local ICP instances
Reference: See attached "OT Security - Architecture One-Pager.pdf" and "OT
Security - Overview and Architecture.pdf" for deployment diagrams.
1.3 What are the network connectivity requirements? (SPAN ports, TAP locations,
switch configurations, firewall rules, etc.)
Traffic Collection Methods:• SPAN (Switch Port Analyzer) - Mirror traffic from switch ports to monitoring
interface
• RSPAN (Remote SPAN) - Mirror traffic across switches via VLAN
• TAP (Test Access Point) - Physical network tap device
• ERSPAN - Encapsulated Remote SPAN (compatible with Tenable OT)
Hardware Appliance Features:
• Tenable hardware appliances include multiple dedicated SPAN listening ports
• Can monitor many different incoming SPAN feeds simultaneously on a single
ICP
• Sensors can receive SPAN traffic at remote locations and centralize it to the
ICP
Network Configuration Requirements:
• Configure SPAN/mirror ports on network switches to copy traffic to monitoring
interfaces
• No inline deployment required - fully passive monitoring
• Sensors extend visibility by receiving SPAN traffic at distributed locations
• Management network connectivity between sensors and ICP (for data
forwarding and management)
Firewall Considerations:
• If sensors communicate with ICP across firewalls, appropriate firewall rules
must be configured
• Management access to web interface requires firewall rules for HTTPS (TCP
443)
• Syslog forwarding to SIEM (if used) requires firewall rules for syslog ports
Reference: See attached "OT Security - Architecture One-Pager.pdf" for
network connectivity diagrams.
1.4 What power, cooling, and rack space requirements exist for the hardware?
Tenable OT Security appliances are available in a number of OEM hardware
platforms: IEI and Dell, and in some cases OnLogic. The specific platform you
receive depends on region, availability, and timing of purchase.
Complete Hardware Specifications Available:
• IEI Appliance Specifications:
https://docs.tenable.com/early-access/ot-security/hardware-specs/IEI/Content/
Hardware/IEI_HardwareSpecifications.htm• Dell Appliance Specifications:
https://docs.tenable.com/early-access/ot-security/hardware-specs/Dell/Content/
Hardware/Dell_HardwareSpecifications.htm
General Requirements:
• Standard 19" rack mount form factor (1U or 2U depending on model)
• Standard AC power (110-240V, specifications in documentation above)
• Typical power consumption and heat dissipation ratings provided in spec
sheets
• Sensors are available in small form factor for space-constrained locations
Note: If deploying virtual appliances, power/cooling/rack requirements depend
on your existing virtualization infrastructure.
1.5 Do you offer virtual appliances or software-only deployments? What are the
host system requirements?
Yes. Tenable OT Security fully supports virtual appliance deployment with no
additional licensing cost for the virtualization.
Virtual Deployment Options:
• ICP (Industrial Core Platform) - Can be deployed as virtual machine
• Sensors - Can be deployed as virtual machines
• OT Enterprise Manager - Typically deployed as virtual machine
Host System Requirements:
Comprehensive virtualization requirements and guidelines are available at:
https://docs.tenable.com/OT-security/Content/GettingStarted/SystemRequirem
ents.htm#-ICP-System-Requirement-GuidelinesSupported Hypervisors:
• VMware vSphere/ESXi
• Microsoft Hyper-V
• Proxmox VE
• KVM
• Other Linux-based hypervisors
Tutorial Available:
Example deployment tutorial for Proxmox VM:
https://www.youtube.com/watch?v=u_lH0oQ71SE
Key Considerations:
• vCPU, memory, and storage requirements scale based on number of
monitored assets and traffic volume• Virtual deployment provides flexibility for scaling and disaster recovery
• Performance equivalent to physical appliances when properly sized
Data Sources and Collection
1.6 What data can your solution use as input? (Full packet capture,
NetFlow/sFlow/IPFIX, syslog, SNMP, API calls, etc.)
Primary Data Sources:
Passive Network Monitoring:
• Full packet capture via SPAN/TAP - Deep packet inspection of OT/ICS
protocols (primary method)
• Supports SPAN, RSPAN, ERSPAN for traffic mirroring
• Real-time protocol analysis without any network impact
Active Querying (Optional):
• SNMP (Simple Network Management Protocol) - Both passive listening
and active polling
• Active queries can be enabled per sensor and scheduled or run on-demand,
they are off by default.
• Supporting over 40 different protocols across major OEMs. (Link)
• Requires credentials for authenticated queries
File Import Options:
• CSV Import - Bulk import to create or update asset inventory
• Packet Capture Files (PCAP) - Import pre-recorded PCAP files for offline
analysis
• Rockwell Project Files - Import Rockwell Automation project files for
enhanced asset context
• SCD Substation Configuration Files - Import IEC 61850 Substation
Configuration Description files
• ICD Files - IEC 61850 IED (Intelligent Electronic Device) Capability
Description files
API Integration:
• REST API - All platform capabilities exposed via comprehensive REST API
• Programmatic access to asset data, vulnerabilities, events, policies, and
configuration
• Enables custom integrations and automation workflows
Additional Data Sources:
• TNM (Tenable Network Monitor) - Embedded for passive IT and
Infrastructure vulnerability detection.• IoT Connector Agents - For specialized IoT device data collection
• Tenable Nessus Integration – Able to perform vulnerability scans with
guardrails against specific assets.
Note: The solution does NOT currently support NetFlow/sFlow/IPFIX as these
flow-based protocols do not provide the deep packet inspection needed for
OT/ICS protocol analysis. Full packet capture is required for proper OT
security monitoring.
1.7 Does your solution support passive monitoring only, or does it require active
scanning? If active, how is this controlled to avoid disrupting OT devices?
Tenable OT Security supports both passive and active monitoring, with
passive monitoring as the primary method.
Passive Monitoring (Primary Method):
• Fully passive network monitoring via SPAN/mirror ports or network TAPs
• Deep packet inspection (DPI) of OT/ICS protocols without sending any
packets to the network
• Zero impact on operational technology devices - completely non-intrusive
• No credentials required for passive discovery and monitoring
• Continuously discovers assets, protocols, communications, and threats
through traffic observation
• Performs network topology mapping of L3 (IP) device connections.
• Safe for all OT environments including legacy devices and safety systems
Active Monitoring (Optional):
• Active queries are off-by-default, and only able to be enabled or configured
as an administrator.
• Active queries can be optionally enabled on a per-sensor basis
• Provides enhanced asset information beyond what passive monitoring can
discover
• Supported active query protocols
Safety Controls for Active Scanning:
• Disabled by default - must be explicitly enabled per sensor
• Credential-based - enables explicit configuration of authentication
credentials
• Scheduled queries - can be configured to run during maintenance windows
• Rate limiting - query frequency and intensity can be controlled
• Granular control - can be enabled/disabled for specific network zones or
asset groups• Read-only queries - active queries only read information, they do not
modify device configurations
Best Practice:
Start with passive-only monitoring to establish baseline, then selectively
enable active queries for specific assets where enhanced detail is needed and
has been tested/approved.
1.8 What protocols and industrial control system (ICS) protocols does your
solution understand? (Modbus, DNP3, IEC 61850, OPC, etc.)
Tenable OT Security provides comprehensive protocol support for
industrial control systems, SCADA, and building automation protocols.
Major ICS/OT Protocols:
• Modbus (Modbus TCP, Modbus RTU over TCP)
• DNP3 (Distributed Network Protocol)
• IEC 61850 - Substation automation with deep support:
• Parses SCD (Substation Configuration Description) files
• Parses ICD (IED Capability Description) files
• Understands GOOSE (Generic Object Oriented Substation Event) protocol
• Understands MMS (Manufacturing Message Specification)
• Maps logical nodes and data objects
• OPC (OPC DA, OPC UA)
• BACnet (Building Automation and Control Networks)
• Profinet (Siemens industrial Ethernet protocol)
• EtherNet/IP (Rockwell Automation/Allen-Bradley)
• CIP (Common Industrial Protocol)
Vendor-Specific Protocols:
• S7/S7comm (Siemens S7 communication)
• FINS (Omron Factory Interface Network Service)
• Melsec (Mitsubishi Electric)
• EGD (GE SRTP - Ethernet Global Data)
• UMAS (Schneider Electric Unity protocol)
• PCCC/DF1 (Allen-Bradley/Rockwell legacy protocols)
Additional SCADA and Utility Protocols:
• IEC 60870-5-104 (Telecontrol protocol for power systems)
• ICCP/TASE.2 (Inter-Control Center Communications Protocol)
• IEC 60870-6 (TASE.2)
• DLMS/COSEM (Smart meter protocol)Standard IT/Network Protocols:
• HTTP/HTTPS
• FTP/FTPS/SFTP
• Telnet/SSH
• RDP (Remote Desktop Protocol)
• VNC
• SMB/CIFS
• NFS
• SNMP
• And many more
Protocol Intelligence:
• Deep packet inspection extracts function codes, register addresses, and
command details
• Protocol-specific anomaly detection (e.g., unauthorized Modbus function
codes)
• Protocol policy enforcement (e.g., alert on write commands to specific
registers)
• Protocols organized into groups for easier policy management
Documentation:
Complete supported protocols list: See attached "OT Security - Supported
Devices and Protocols.pdf"
1.9 Can your solution parse and decode encrypted traffic? If so, how (SSL
inspection, key management, certificate requirements)?
Certificate and Encryption Visibility:
Tenable OT Security can identify and monitor encrypted connections with
the following capabilities:
• Certificate detection - Identifies SSL/TLS certificates in use, whether
signed or self-signed
• Encrypted connection tracking - Identifies which assets are using
encrypted protocols (HTTPS, OPC UA Security, etc.)
• Certificate expiration monitoring - Alerts on expiring certificates, services
running on expired certificates
• Weak encryption detection - Identifies weak cipher suites and SSL/TLS
versions
Deep Packet Inspection of Encrypted Traffic:For full decryption and inspection of encrypted OT protocol payloads,
deployment options include:
• Position before encryption - Deploy SPAN/TAP at network points where
traffic is unencrypted (e.g., between PLC and HMI before VPN gateway)
• SSL/TLS decryption appliance - Use third-party SSL decryption device
positioned inline, with Tenable OT monitoring decrypted mirror traffic
Important Considerations:
• Many OT protocols operate unencrypted by default (Modbus TCP, DNP3,
S7, EtherNet/IP, etc.), so encryption is less common in OT networks than IT
networks
• Where encryption is used (OPC UA Security, HTTPS to web-based HMIs),
monitoring strategy depends on architecture
• For IEC 61850 with GOOSE/MMS, these typically operate unencrypted,
though IEC 62351 adds security extensions
Recommendation:
For environments with extensive encrypted OT communications, consult with
Tenable to design the optimal monitoring architecture for your specific
protocols and encryption implementations.
1.10 What is the expected data volume per monitored device or network segment?
How much storage is required for baseline and ongoing monitoring?
Storage requirements vary based on network traffic volume, number of
assets, and retention policies.
Storage Components:
• Asset inventory database - Stores device information, configurations,
vulnerabilities
• Event database - Stores security events, policy violations, alerts, and
baseline deviations
• PCAP storage - Stores full packet captures for forensic analysis (optional,
configurable retention)
• System logs - Platform operational logs and audit trails
Factors Affecting Storage:
• Number of monitored assets - More devices = larger asset database
• Network traffic volume - Higher traffic = more events and larger PCAP
storage• PCAP retention policy - Full packet capture can consume significant
storage
• PCAP retention can be configured (e.g., 7 days, 30 days, 90 days)
• PCAP capture can be selective (e.g., only for specific protocols or security
events)
• Event retention policy - Length of time to retain security events and alerts
• Environment characteristics:
• Static OT environments generate fewer events than dynamic IT
environments
• Highly chatty protocols (like GOOSE) generate more traffic to process
General Guidelines:
• Small deployment (< 500 assets): 500 GB - 2 TB
• Medium deployment (500-2000 assets): 2 TB - 5 TB
• Large deployment (2000+ assets): 5 TB - 20+ TB
Storage Configuration:
• ICP appliances come with base storage that can be expanded
• Virtual deployments allow flexible storage allocation
• Storage management features under Settings > Environment Settings
• Automated cleanup policies to manage storage utilization
Recommendation:
Contact Tenable for detailed sizing guidance specific to your environment.
Provide:
• Number of devices to monitor
• Estimated network traffic volume (Mbps)
• Desired retention periods for PCAP and events
• Number of monitoring locations/sensors
Baseline Establishment
1.11 How do I establish a baseline of normal network behavior? Describe the
step-by-step process.
Tenable OT Security uses a policy-based approach to establish and enforce
network behavior baselines.
Step-by-Step Baseline Establishment Process:Step 1: Deploy and Begin Passive Monitoring
• Install ICP and sensors with SPAN/TAP connectivity
• Configure network zones and monitored networks in the platform, enable
passive monitoring
• System immediately begins discovering assets and communications
• Asset inventory populates automatically from observed network traffic
Step 2: Define Network Zones and Asset Groups
• Organize assets into logical zones (e.g., Control Network, SCADA Network,
Safety Systems)
• Create asset groups based on function (e.g., PLCs, HMIs, Engineering
Workstations)
• Define network boundaries and trust zones, create those as asset groups and
tags.
Step 3: Create Policies Corresponding to your zones
• Navigate to Policies section in web interface
• Create new policies or use policy templates
• Set policies to severity=LOW mode during baseline learning
• Policy types include:
• Communication policies - Allowed asset-to-asset communications
• Protocol policies - Allowed protocols per asset or zone
• Behavioral policies - Allowed activities (firmware changes, configuration
changes, etc.)
• User activity policies - Expected authentication and access patterns
• Threat Detection Policies
Step 4: Observe Normal Operations (Learning Period)
• Allow system to observe network for 2-4 weeks (see question 1.12)
• System learns:
• Which assets communicate with which other assets
• Which protocols are used between asset pairs
• Normal firmware versions and configurations
• Typical authentication patterns
• Expected network traffic patterns
• Review automatically discovered communications in the platform
Step 5: Refine and Approve Baseline
• Review discovered communications and behaviors
• Identify legitimate communications to whitelist in policies
• Identify unauthorized communications to investigate
• Define policy rules based on observed normal behavior
• Document expected communications that may not have been observed yet
(e.g., rarely used engineering access)
• On the network map in Tenable OT, click "Actions -> Set Baseline"Step 6: Create Policies associated with Baseline Deviation
• Using the asset groups from above, create baseline deviation policies for
each. Set the severity to "LOW" and enable it.
• Tune policies to reduce false positives, apply exclusions as needed for one-off
cases.
• Validate that expected deviations are properly detected
• Test the logic of the policy to ensure it is reporting when necessary
Step 7: Enable Policy Event Forwarding
• Switching from a mode where we only report this event internally, to
publishing it via syslog.
• The system now generates alerts for baseline deviations in realtime, going to
SIEM.
• Continue monitoring and tuning as needed
Step 8: Document Baseline
• Export policy configurations
• Generate baseline reports
• Document risk-based rationale for monitoring scope (CIP-015 R1.1
requirement)
1.12 How long does the baseline learning period take? Can I shorten or extend this
period?
Recommended Learning Period: 2-4 weeks
Rationale:
• OT/ICS environments are typically more static than IT environments
• Most routine communications patterns emerge within the first few days
• Extended period captures periodic activities:
• Weekly maintenance tasks
• Shift changes and operator rotations
• Batch process variations
• Scheduled engineering access
• Captures normal variations in operational states (startup, shutdown,
steady-state)
Can You Shorten the Period?
Yes, in certain scenarios:
• Very static environment with minimal activity variations
• Well-documented network where expected communications are already
known• Import existing baseline from documentation or previous system
• Pilot/test deployment where speed is prioritized over completeness
Minimum recommendation: 1 week to capture at least full business cycle
Should You Extend the Period?
Yes, consider extending in these cases:
• Complex environment with many operational modes
• Seasonal variations in operation (e.g., agricultural, weather-dependent
processes)
• Monthly activities that need to be captured (e.g., monthly reports,
maintenance cycles)
• Large-scale facility where different areas have different operational
schedules
• High-assurance baseline needed for critical infrastructure
Extended recommendation: 4-8 weeks for complex or seasonal operations
Flexibility:
• You control when to switch from "Monitor Only" to "Enforcement" mode
• Can leave policies in learning mode indefinitely if desired
• Policies can be switched back to "Monitor Only" mode at any time
• No hard cutoff - you decide when baseline is sufficiently established
Best Practice:
Heavily affected by the customer industry, YMMV. Use compliance-driven
approach: baseline period should be long enough to confidently identify
anomalous behavior while balancing operational need to begin active
monitoring.
1.13 What happens during planned maintenance windows or configuration
changes? Do I need to re-baseline?
No re-baselining required. Once a baseline has been set (per questions
1.11-1.12), any new traffic that occurs will be reported as a baseline deviation
policy event. There is no need to manually re-update the baseline afterwards.
However, the system will not continue to alert on that specific combination of
source asset, destination asset, port, and protocol once it has been observed
1.14 Can I manually define baseline behaviors or acceptable communications, or is
it purely automatic?Yes, manual baseline definition is fully supported. Tenable OT Security
provides both automatic learning and manual configuration.
Manual Baseline Definition Capabilities:
1. Manual Communication Policy Rules:
• Explicitly define allowed asset-to-asset communications
• Specify source asset, destination asset, and allowed protocols
• You can create rules before communications are ever observed
• Useful when you have network diagrams and know expected communications
in advance
2. Manual Protocol Allow-Lists:
• Define which protocols are allowed for specific assets or asset groups
• Example: "Engineering workstations may use Modbus TCP, but HMIs may
not"
• Create protocol groups (e.g., "Read-Only Protocols" vs "Write-Capable
Protocols")
3. Manual Asset Classification:
• Manually create and assign assets to groups
• Define asset roles, criticality, and expected behaviors
• Tag assets with custom attributes, custom fields, or asset group tags
4. Manual Import of Non-Networked Assets:
• Import asset inventory via CSV file
• Include expected attributes: IP address, device type, firmware version,
location, etc.
• Baseline starts with documented assets in addition to discovered network
assets
5. Configuration File Import:
• Import Rockwell project files to understand expected PLC configurations
• Import IEC 61850 SCD files to understand expected substation architecture
• System uses these to validate actual observed behavior against design
6. Manual Behavioral Rules:
• Define expected firmware update windows
• Define allowed configuration parameters
• Define expected authentication sources
• Define allowed remote access paths
Example "Unauthorized Conversation" policy:"All PLCs in Zone 3 may only communicate with HMIs in Zone 2 using Modbus
TCP. Any other communication is unauthorized and should generate an alert
immediately."
1.15 How does the baseline adapt over time to legitimate network changes? Is this
automatic or do I need to manually approve changes?
Tenable OT Security uses a supervised learning approach - changes are
detected and presented for review, not automatically incorporated.
Baseline Adaptation Model:
Detection of Changes:
• System continuously monitors for deviations from baseline
• New communications, protocols, assets, or behaviors are flagged as events
• Events are presented in the web interface for investigation
• Events include context: when detected, what changed, involved assets, etc.
Manual Approval Process:
• Security analyst reviews flagged deviations
• Analyst investigates: Is this a legitimate change or a security incident?
• If legitimate:
• Analyst can approve and add to baseline (update policy to allow)
• Change is documented with reason (audit trail)
• Future instances of this behavior will not generate alerts
• If unauthorized:
• Investigate as potential security incident
• Take corrective action
• Baseline remains unchanged
Why Manual Approval?
OT security best practice: Never auto-approve changes in critical
infrastructure
• Automatic baseline adaptation could allow attackers to gradually modify
environment
• All changes should be correlated with change management processes
• Human oversight ensures changes are authorized and expected
• Meets compliance requirements for change control
1.16 Can I import or export baselines between similar sites or systems?Tenable OT Security supports export of policies, asset inventory, zone and
network definitions, asset groups, and tags via the web interface or API. These
exports serve as valuable documentation and reference material when
deploying to similar sites. While policies cannot be directly imported into
another system, exported configurations provide a blueprint that can guide
manual configuration of new deployments, helping ensure consistency across
multiple locations. Some partners we work with will automatically generate a
series of their own policies specific to the environment that were configured or
defined by the integrator.
For organizations with many sites,OT Enterprise Manager provides
centralized management across all sites, allowing administrators to push
updates from a central console to multiple sites and maintain aggregate
visibility across the entire organization.
Initial Configuration
1.17 What initial configuration is required before the solution can start monitoring?
(Network maps, asset lists, user accounts, policies, etc.)
Tenable OT Security begins monitoring with minimal setup. The required
configuration is: (1) boot the ICP appliance or VM, (2) configure basic network
settings (IP, DNS, NTP), (3) activate license and create an admin account, and
(4) configure SPAN/mirror ports on network switches. At this point, passive
monitoring starts automatically. Assets are discovered from traffic, protocols are
identified, and the inventory populates without any asset lists, network maps, or
protocol configuration.
Recommended additional configuration includes: defining monitored
network ranges (CIDR blocks for your OT environment), creating logical zones
and asset groups for policy management, configuring user accounts with
role-based permissions, and establishing baseline policies for compliance. For
air-gapped or highly secured environments, configure syslog forwarding to your
SIEM for long-term event retention (required for CIP-015 R2). Optional
enhancements include active query credentials (SNMP, WMI), leveraging
Nessus for IT vulnerability scanning, and importing existing data (Rockwell
project files, IEC 61850 SCD files, or Packet Captures).
1.18 How long does initial setup and configuration typically take? What skill level is
required?
Initial deployment takes 4-8 hours on Day 1. Physical appliances: rack,
power, and connect to SPAN ports (2-4 hours). Virtual appliances: deploy VMon your hypervisor (1-2 hours). System configuration: boot appliance, configure
network settings via web interface, activate license, create admin account (1-2
hours). The system begins monitoring immediately. No additional setup
required. For sensors at remote sites, the pairing process is simple: boot
sensor with DHCP, generate API key from ICP, paste into sensor interface at
the time of pairing, done.
Week 1 setup (8-16 additional hours) includes defining network zones and
CIDR blocks, creating asset groups, configuring user accounts and RBAC,
setting up SIEM integration (syslog forwarding), and optionally configuring
Active Directory/LDAP/SSO authentication. Weeks 2-4 focus on baseline
establishment and policy development per questions 1.11-1.12.
Required skills: Network engineer (SPAN/mirror port configuration, basic
TCP/IP), OT security analyst (understands facility operations and can
distinguish legitimate changes from incidents), and optionally a system
administrator (VM deployment, backups). Product-specific training
recommended for analysts. A single qualified OT professional can deploy solo,
though a small team (network engineer + security analyst) accelerates the
process.
1.19 Do you provide configuration templates or wizards for common OT/ICS
environments?
Yes. Tenable OT Security includes an initial setup wizard (license, network,
admin account) and a sensor configuration wizard for easy sensor
pairing.Over 200 pre-built policy templates include unauthorized
conversation policies, baseline deviation policies, and network segmentation
enforcement. Compliance framework templates are available for NERC CIP
(including CIP-015), NIST CSF, IEC 62443, and ISO 27001, with pre-configured
requirements and report templates for audit evidence.
The platform includes pre-defined asset categories (PLCs, HMIs, RTUs,
engineering workstations, historians, safety systems, IEDs) with automatic
classification that attempts to assign discovered assets to appropriate
groups.Protocol group templates organize protocols by function
(monitoring/read-only vs control/write-capable) and by vendor (Siemens,
Rockwell, Schneider). Network zone templates support common architectures
like the Purdue Model (Levels 0-5) and ESP/IRA models. Built-in content
includes protocol decoders for 40+ OT/ICS protocols, device fingerprints for
thousands of OT devices (updated via live feed), and vulnerability signatures.
Policies can also be scripted via API for bulk creation. Tenable Professional
Services can create custom templates for highly specialized environments.1.20 What integration is required with existing infrastructure (Active Directory, SIEM,
firewalls, switches)?
Required: Configure SPAN/mirror ports on network switches to send traffic to
monitoring interfaces (SPAN, RSPAN, or ERSPAN). If sensors and ICP are
separated by firewalls, allow TCP 443 (HTTPS for web/API) and sensor-to-ICP
data forwarding ports (documented in deployment guide). No inline
deployment, routing changes, agent installation on OT devices, or device
configuration modifications required. In the case of SEL RTACs, a user account
is required to gain meaningful details from the device.
See:
https://community.tenable.com/s/article/Configuring-a-SEL-account-to-allow-forSEL-RTAC-detection-using-Tenable-ot
Strongly recommended:SIEM integration for CIP-015 R2 event retention and
centralized logging. Supports syslog forwarding (CEF) to Splunk, IBM QRadar,
ArcSight, LogRhythm, Chronicle, or any syslog-compatible SIEM. Forwards
security events, policy violations, asset changes, authentication events, and
system health. Alternative: REST API for bi-directional integration.Active
Directory/LDAP/SAML for centralized user management and SSO—Map AD
groups to Tenable OT roles, enable zone-based permissions.
Optional:Tenable Nessus (API integration for vulnerability correlation -
Combine passive monitoring with active scans).ITSM/Ticketing (ServiceNow,
JIRA) - Automatic ticket creation via REST API or webhooks.SOAR platforms
(Palo Alto Cortex XSOAR, Splunk SOAR, IBM Resilient) - Automated alert
enrichment and response workflows. Email/SMS/SNMP alerting for
notifications. NTP for time synchronization.OT Enterprise Manager for
multi-site deployments (centralized policy management and aggregate
visibility). Comprehensive REST API with key-based authentication for custom
dashboards, homegrown integrations, and automated configuration
management.
Section 2: Product Use and Operations
Air-Gapped and Isolated Environments
2.1 How do I update your solution in an air-gapped environment? Describe the
update process step-by-step.
Tenable OT Security is designed to operate in air-gapped environments. All
updates can be downloaded on a system with internet access, transferred viaapproved media, and uploaded through the web interface. There is no
requirement for the ICP (Industrial Control Processor) to have outbound
internet connectivity.
Update Categories:
Software Updates:
• ICP software (Tenable OT Security core platform)
• Sensor software (passive monitoring appliances)
• Enterprise Manager software (multi-site management console)
• Delivered as ISO files (~4.5GB for ICP)
• Released quarterly, with occasional service packs for critical bug fixes or
features
• SDLC policy:
https://docs.tenable.com/pdfs/product-lifecycle-management/tenable-software-r
elease-lifecycle-policy.pdf
Content Updates:
Content updates provide detection capabilities and vulnerability intelligence.
Three update files are available:
1.DFE Update (Device Firmware Enumeration) - 38.6MB
• Device catalog updates (new device models, vendors, firmware versions)
• New passive protocol decoders
2.Plugin Update - 787MB
• OT/ICS vulnerability plugins (PLCs, RTUs, HMIs, SCADA servers)
• IT/OS vulnerability plugins (Windows, Linux, network devices)
• Includes VPR (Vulnerability Priority Rating) scores for CVE prioritization
3.IDS Signatures Update - 13.8MB
• Suricata-based intrusion detection rules (over 36,000 available rules)
• Covers 200+ ransomware families and network threats
Air-Gapped Update Process:
Step 1: Download updates
• From a workstation with internet access, visit
https://www.tenable.com/downloads/tenable-appliance#tenable-core-+-tenableot-security-(ol8)
• Download the required software ISO and/or content update files
• Alternatively, access download links directly from the Tenable OT update page
(URLs can be copied and accessed from any internet-connected system)
Step 2: Transfer files• Copy downloaded files to approved transfer media (USB drive, CD, secure file
transfer per your organization's policies)
• Move files across the air gap following your site's procedures
Step 3: Upload to Tenable OT
• Connect to the Tenable OT web interface from your browser
• Navigate to Settings > Updates
• Select "Upload" for the appropriate update type (Software, DFE, Plugins, or
IDS Signatures)
• Choose the file from your local system or transfer media
• Click "Apply Update"
Step 4: Apply and verify
• Software updates require a system restart (planned maintenance window
recommended)
• Content updates apply immediately with no downtime
• Verify update success in the Updates page and review release notes for new
capabilities
Enterprise Manager Simplification:
For organizations with multiple sites,OT Enterprise Manager centralizes
update distribution:
• Download updates once to the Enterprise Manager
• Enterprise Manager pushes software and content updates to all managed
ICPs
• Enterprise Manager also distributes sensor software updates to sensors
beneath each ICP
• Significantly reduces update effort for multi-site deployments
2.2 What files or packages need to be transferred for updates? What is the typical
size and frequency?
Software Updates:
•File format: ISO image
•Size: ~4.5GB (ICP), varies for Sensor and Enterprise Manager
•Frequency: Quarterly releases, with occasional service packs
•Upload method: Web GUI via browser to Cockpit management interface
•Note: Software updates include the latest content updates (DFE, Plugins, and
IDS Signatures) at the time of release
Content Updates:
Three separate update files:
1.DFE Update (Device Firmware Enumeration)
• Size: ~38.6MB• Frequency: Twice weekly (but can be applied monthly based on air-gap
transfer schedule)
• Contains: Device catalog updates, new protocol decoders
2.Vulnerability Plugins Update
• Size: ~787MB
• Frequency: Daily (but can be applied weekly or monthly based on air-gap
transfer schedule)
• Contains: New OT/ICS/IT vulnerability checks, updated VPR scores
3.IDS Signatures Update
• Size: ~13.8MB
• Frequency: Daily (but can be applied weekly or monthly based on air-gap
transfer schedule)
• Contains: Suricata IDS rules for threat detection
Download Methods:
Option 1: Direct download from internet-connected system
• Visit
https://www.tenable.com/downloads/tenable-appliance#tenable-core-+-tenableot-security-(ol8)
• Download all required files
• Transfer to air-gapped environment via approved media
Option 2: Copy download links from Tenable OT interface
• Log into the air-gapped Tenable OT web interface
• Navigate to Settings > Updates
• Each update type shows a download link
• Copy the link and paste into a browser on an internet-connected system
• Download the file and transfer it across the air gap
Option 3: Enterprise Manager automated distribution
• For multi-site deployments, OT Enterprise Manager can download updates
once
• Enterprise Manager then pushes updates to all managed sites
• Eliminates need to manually transfer files to each site
Recommended Air-Gap Update Schedule:
•Plugin and IDS updates: Weekly or monthly, depending on your change
control process
•DFE updates: Monthly
•Software updates: Quarterly or as needed for critical patches2.3 Can threat intelligence, signatures, or detection rules be updated independently
from the core software?
Yes. Content updates (vulnerability plugins, IDS signatures, and device
catalog) are completely independent from core software updates. You can
apply content updates on their own schedule without updating the software.
Additionally, when you do apply a software update, it automatically includes the
latest content updates at the time of that software release.
Key benefits:
•No downtime: Content updates apply immediately with no system restart
required
•Flexible scheduling: You can update software quarterly but apply content
updates weekly or monthly
•Selective updates: You can choose to update only plugins, only IDS
signatures, or only DFE based on your needs
•Backward compatibility: New content updates work with previous software
versions (within the supported release window per SDLC policy)
Update scope control:
•Per-site updates: Each ICP can be updated individually on its own schedule
•Centralized updates: OT Enterprise Manager can push content updates to
multiple managed sites from a central console
•Granular control: Upload each of the three content update files
independently (DFE, Plugins, IDS) as needed
This separation of content from core software ensures that you can keep threat
detection capabilities current without the operational risk and change control
burden of frequent software upgrades.
2.4 If your solution uses cloud-based threat intelligence or machine learning
models, how does it function when completely isolated from the internet?
Tenable OT Security does not rely on cloud connectivity for core detection
functionality. All threat intelligence, vulnerability data, and detection logic is
delivered through the offline content update files described in questions
2.1-2.3.
VPR (Vulnerability Priority Rating) scores:
Tenable's VPR system provides predictive risk scoring for every CVE. VPR
scores (0-10) predict the likelihood of a vulnerability being exploited or
weaponized within the next 28 days. These scores are:
• Calculated nightly by Tenable's cloud-based research infrastructure• Delivered through thePlugin Update file (~787MB, updated daily)
• Updated with each plugin feed you apply
Impact of air-gap on VPR:
If you choose not to apply plugin updates regularly, VPR scores can become
stale:
• Scores are accurate as of the last plugin update you applied
• New vulnerabilities discovered after your last update will not have VPR scores
• Existing VPR scores do not expire, but newer threat intelligence may change
the risk landscape
Recommended approach:
Apply plugin updates on a regular schedule (weekly or monthly) to keep VPR
scores current. This ensures your vulnerability prioritization reflects the latest
threat intelligence without requiring real-time cloud connectivity.
Machine learning:
Tenable OT Security uses limited machine learning, primarily for behavioral
anomaly detection. These models:
• Are trained and delivered through content updates
• Do not require cloud connectivity for inference
• Operate entirely within your air-gapped environment
2.5 Can your solution operate in a fully on-premises mode with no internet
connectivity required? What functionality is lost?
Yes. Tenable OT Security operates fully in air-gapped, on-premises
environments with no internet connectivity required. Over 30% of our
Tenable OT Security customers deploy in completely offline environments.
Core functionality with no internet:
All monitoring, detection, and alerting capabilities work identically in air-gapped
mode:
• Passive network monitoring via SPAN/TAP
• Active querying via SNMP/WMI (optional)
• Deep packet inspection for 40+ OT/ICS protocols
• Policy-based event detection (200+ pre-built policies)
• IDS threat detection (200+ ransomware signatures)
• Asset discovery and inventory
• Vulnerability scanning and assessment
• Risk scoring and prioritization
• SIEM integration (syslog, SNMP, API)
• Web-based management interface
• Reporting and compliance documentationWhat changes in air-gap mode:
•Update method: Instead of automated internet downloads, you manually
transfer update files across the air gap (see questions 2.1-2.2)
•Update frequency: Plugin and IDS updates are published daily, but
air-gapped customers typically apply them weekly or monthly based on change
control windows
•VPR freshness: Vulnerability priority ratings reflect the date of your last plugin
update rather than real-time threat intelligence (see question 2.4)
No functionality is permanently lost. As long as you apply content updates
on a reasonable schedule (weekly or monthly), your air-gapped deployment
maintains the same detection capabilities as internet-connected deployments.
Deployment flexibility:
Tenable OT Security supports mixed environments:
• Some sites can be internet-connected for automated updates
• Other sites can be air-gapped with manual update processes
• Enterprise Manager can manage both types of sites from a central console
Threat Detection Capabilities
2.
6
Can your solution detect threats in on-premises-only mode without cloud
connectivity? What threats can and cannot be detected?
Yes. Tenable OT Security operates fully in on-premises/air-gapped mode with
complete threat detection capabilities. All detection logic, threat intelligence, and
signatures are delivered through offline content updates (see questions 2.1-2.5).
No cloud connectivity is required for threat detection.
Detection Engines:
1.Policy-Based Detection
• 200+ pre-built policies across major OT vendors (Siemens, Rockwell,
Schneider, GE, ABB, Emerson, Yokogawa, etc.)
• Five policy categories: Controller Activities, Controller Validation, Network
Events, Network Threats, SCADA Events
• Detects configuration changes, code modifications, firmware updates,
unauthorized protocol usage, device state changes
• Mapped to MITRE ATT&CK for ICS framework (16 techniques across 7 tactics)
2.IDS Threat Detection (Suricata)
• 200+ ransomware family signatures• Network-based intrusion detection rules
• Protocol anomaly detection
• Malicious payload identification
3.Behavioral Anomaly Detection
• Baseline deviation detection (new connections, protocols, ports)
• Asset behavior anomalies (devices acting outside normal patterns)
• Network traffic anomalies (unexpected communication patterns)
4.Vulnerability Detection
• Passive vulnerability identification (no scanning required)
• Active vulnerability scanning via SNMP/WMI (optional)
• CVE mapping with VPR (Vulnerability Priority Rating) scores
• Configuration weakness identification
Threats Detected:
• Malware and ransomware (signature-based)
• Unauthorized configuration changes (PLC code, firmware, parameters)
• Lateral movement (Program Download - T0843)
• Persistence mechanisms (Project File Infection - T0873, Modify Program -
T0889)
• Process control manipulation (Unauthorized Command Message - T0855)
• Reconnaissance activity (Remote System Discovery - T0846, Network
Connection Enumeration - T0840)
• Device manipulation (Device Restart/Shutdown - T0816, Service Stop - T0881)
• Data collection (Program Upload - T0845, Point & Tag Identification - T0861)
• Protocol violations and misuse
• Unauthorized network connections
• Known CVE exploits
What Cannot Be Detected Without Cloud:
Nothing is permanently lost. All detection capabilities function identically in
air-gapped mode. The only difference is update freshness:
• New ransomware signatures discovered after your last IDS update will not be
detected until you apply the next update
• New CVE vulnerability checks published after your last plugin update will not be
identified until you apply the next update
• VPR scores reflect threat intelligence as of your last plugin update
As long as you apply content updates on a regular schedule (weekly or monthly),
your air-gapped deployment maintains the same detection capabilities as
internet-connected deployments.
2.
7
How does your solution detect zero-day threats or unknown attacks in an isolated
environment?Tenable OT Security does not claim to prevent or block zero-day exploits.
However, our policy-driven and anomaly-based approach provides visibility into
activities that often accompany zero-day attacks, even when the specific exploit is
unknown.
Detection Approach for Unknown Threats:
1.Policy-Based Activity Monitoring
• Detect what is happening to OT assets regardless of how it's happening
• If an attacker (or zero-day exploit) downloads code to a PLC, policy "Controller
Code Modification Detected" fires
• If firmware is changed, policy "Firmware Version Change Detected" fires
• If a device is restarted unexpectedly, policy "Device Status Modification
Detected" fires
• This approach detects unauthorized actions even when the attack vector is
unknown
2.Baseline Deviation Detection
• Any new network connection, protocol, or port usage generates a baseline
deviation event
• If a zero-day creates new network communication patterns (e.g.,
command-and-control traffic), it triggers alerts
• Effective for detecting reconnaissance, lateral movement, and exfiltration
attempts
3.Protocol Anomaly Detection
• Deep packet inspection of 40+ OT/ICS protocols identifies malformed or
unexpected protocol behavior
• Zero-day exploits that abuse protocol implementations may generate protocol
anomaly events
• Suricata IDS engine detects traffic patterns that don't conform to protocol
specifications
4.Configuration Change Monitoring
• Any change to controller logic, network settings, user accounts, or device
parameters is logged
• Zero-day attacks that modify configurations (persistence mechanisms,
backdoors) generate events
• Changes are visible even if the method used is unknown
Philosophy and Reality:
Most OT environments struggle with known vulnerabilities (day-300, day-500,
even older CVEs) due to patching challenges in operational systems. The priority
should be:
• Visibility into what changes are occurring in your environment• Detection of unauthorized activities regardless of the exploit method
• Timely patching of known vulnerabilities when possible
A properly monitored, policy-driven approach ensures that deviations from
standard operations, unauthorized changes, and anomalous behavior are noticed
and investigated - whether they result from known exploits, zero-days, insider
threats, or operational errors.
2.
8
What is the detection latency from when an anomaly occurs to when an alert is
generated?
Detection and event generation is near real-time, typically within seconds of the
activity occurring on the network.
Latency Factors:
1.Network capture and processing
• Passive monitoring via SPAN/TAP captures packets in real time
• Deep packet inspection and protocol decoding occur as packets arrive
• Events are generated immediately upon detecting policy violations or
anomalies
• Typical latency: Subsecond to 2-3 seconds on properly spec'd systems
2.System load and hardware specs
• Detection speed depends on ICP hardware specifications (CPU, RAM, disk I/O)
• High-traffic environments or under-spec'd systems may experience slightly
longer processing times
• Disk IOPS and speed are particularly important for writing events to the
database
• On slower or heavily loaded systems: May take a few additional seconds
before events register in the web interface
3.Alert forwarding
• Once an event is generated, alert forwarding to SIEM (syslog), email, or SNMP
traps occurs immediately
• Forwarding latency depends on network connectivity and receiving system
responsiveness
• Typically adds less than 1 second
Example Timeline:
•T+0 seconds: Unauthorized PLC code download occurs on the network
•T+1-2 seconds: Tenable OT captures packets, decodes protocol, matches policy,
generates event
•T+2-3 seconds: Event visible in web interface; syslog message sent to SIEM
•T+3-5 seconds: Email notification sent (if configured); SIEM creates incident
ticketImportant Note:
Detection latency is not the same as response time. Tenable OT Security
operates in detective/alerting mode only; it does not actively block traffic. Detection
latency measures how quickly you are notified of an event, not how quickly the
activity is stopped. Stopping unauthorized activity requires integration with
firewalls, switches, or manual intervention based on alert notifications.
2.
9
How do you handle false positives? What tools exist for tuning detection
sensitivity?
Two Approaches for False Positives:
1.Detection Error (True False Positive)
• If you believe a policy is incorrectly triggering due to a detection logic error (not
legitimate activity, but an actual bug or misidentification)
•Action: Open a support case with Tenable
•Process: Tenable has a clearly defined SOP with technical support and the
research team. Depending on the policy type, specific data is collected (packet
captures, device details, protocol logs) to investigate.
•Resolution: If Tenable confirms a detection error, an updated policy or
detection logic is published in the next content feed (Plugin or IDS update). If
investigation determines it is not a detection error, Tenable provides guidance on
how to handle it via exclusions.
2.Legitimate Activity Flagged (Not a False Positive, But Unwanted Alerting)
• Most "false positives" in OT environments are actually legitimate detections
of authorized activities (e.g., scheduled maintenance, approved engineering
changes)
•Action: Create policy exclusions to suppress alerts for known-good activities
•Goal: Reduce alert noise from authorized operations while ensuring genuine
security events remain visible
Tuning Tools - Policy Exclusions:
Exclusions allow you to whitelist specific behaviors so they no longer generate
alerts. Exclusion criteria include:
•Source host/IP: Exclude only when this specific source is involved (e.g.,
"engineering workstation 192.168.10.50")
•Destination host/IP: Exclude only when this specific destination is involved (e.g.,
"PLC-Floor-3")
•Port: Exclude only when this port is used
•Protocol: Exclude only when this protocol is used (e.g., "Modbus TCP")•Time window: Exclude only during specific times (e.g., "Sundays 2-4 AM" for
maintenance windows)
•Specific operation/action: Exclude only this specific activity (e.g., "PLC Go
Online," "SIMATIC Code Download," "Modbus Write to register 400001")
Exclusion Specificity:
•More checkboxes = more specific exclusion: Excludes only the exact scenario
(e.g., "PLC Code Download from workstation-01 to PLC-Floor-3 on Sundays 2-4
AM")
•Fewer checkboxes = broader exclusion: Excludes wider range of similar
scenarios (e.g., "PLC Code Download from any source to any destination at any
time")
Tuning Workflow:
1. Enable policies and observe events
2. Investigate each event to determine if it represents legitimate or suspicious
activity
3. For legitimate, authorized activities, create an exclusion
4. Start with specific exclusions and broaden only if needed
5. Document why each exclusion was created (change management)
6. Review exclusions periodically (quarterly) to ensure they remain appropriate
Best Practices:
•Start specific: Narrow exclusions prevent accidentally excluding malicious
activity
•Use time windows: For scheduled maintenance, use time-based exclusions
rather than permanent exclusions
•Document rationale: Track why each exclusion was applied (e.g., "Authorized
weekly backup," "Approved vendor maintenance")
•Export for audit: Exclusions can be exported via web interface or REST API for
compliance documentation
Important Distinction:
Tenable OT Security operates in a read-only alerting mode; there is no
"enforcement mode" that actively blocks traffic. All policies generate alerts when
triggered. Tuning focuses on reducing alert noise from known-good activities while
ensuring genuine security events remain visible.
2.
10
Can your solution detect insider threats or authorized users performing
unauthorized actions?
Yes. Tenable OT Security detects actions and activities, not the identity or intent
of the actor. This makes it equally effective at detecting insider threats,compromised credentials, authorized users exceeding their permissions, and
external attackers.
How Detection Works:
Tenable OT Security monitors what is happening on the network and to OT
devices, regardless of who is performing the action:
• If an authorized engineer downloads PLC code outside of an approved
maintenance window, policy "Controller Code Modification Detected" fires
• If a compromised HMI account is used to restart a controller, policy "Device
Status Modification Detected" fires
• If an insider exfiltrates controller logic, policy "Controller Code Upload Detected"
fires
• If a legitimate account accesses a system it shouldn't, baseline deviation alerts
trigger for the new connection
Key Characteristics:
1.Activity-based detection, not identity-based
• All events and activities are logged and generate alerts (unless tuned via
exclusions)
• Detection does not require knowing whether the actor is authorized or
malicious
• Source and destination assets are recorded for every event
2.Policy-driven monitoring
• 200+ policies detect specific actions: code changes, firmware updates,
configuration modifications, protocol operations
• Policies trigger regardless of whether the action is performed by an insider,
contractor, compromised account, or external attacker
3.Context for investigation
• Each event records: source IP/hostname, destination IP/hostname, timestamp,
protocol, specific operation performed
• Investigators can correlate events with access logs, badge swipes, or SIEM
data to determine who performed the action
• PCAP export allows forensic analysis of the exact network traffic
Example Insider Threat Scenarios:
•Malicious insider downloading PLC logic: Policy "Controller Code Upload
Detected" (T0845 - Program Upload) fires. Event shows source workstation,
destination PLC, and timestamp. Investigation reveals the action was performed by
an employee scheduled to resign.•Authorized user making unauthorized changes: Maintenance engineer
modifies PLC code outside approved window. Policy "Controller Code Modification
Detected" (T0843 - Program Download, T0889 - Modify Program) fires. Event
logged for review.
•Compromised credentials: Attacker uses stolen HMI credentials to explore the
network. Baseline deviation policies fire for new connections from the HMI to
systems it doesn't normally access.
•Contractor exceeding scope: Third-party vendor accesses PLCs outside their
authorized scope of work. Events logged for all controller interactions, providing
audit trail.
Tuning for Insider Threat Detection:
• Use exclusions carefully: Only exclude activities that are clearly authorized and
routine
• Time-bound exclusions: For maintenance windows, use time-based exclusions
so activities outside those windows still trigger alerts
• Source-specific exclusions: Exclude authorized engineering workstations during
maintenance windows, so other workstations performing the same actions still alert
Integration for Context:
Tenable OT Security provides the "what" and "when." Integrate with other systems
for "who":
•Active Directory/LDAP: Correlate source IP with logged-in user
•Physical access systems: Correlate events with badge swipes to identify who
was on-site
•SIEM: Aggregate OT events with IT logs, authentication records, and other
security telemetry
•ITSM/ticketing: Correlate detected activities with approved change requests
The combination of activity-based detection and integration with identity/access
systems enables effective insider threat detection and investigation.
2.
11
What specific attack techniques can your solution detect? (Lateral movement,
privilege escalation, data exfiltration, malware, ransomware, etc.)
Tenable OT Security provides comprehensive threat detection aligned to
theMITRE ATT&CK for ICS framework, covering16 ICS-specific techniques
across 7 tactical categories: Collection, Discovery, Execution, Lateral Movement,
Persistence, Impair Process Control, and Inhibit Response Function.
Detection Capabilities:Controller Activities (200+ Policies): Vendor-specific deep packet inspection
detects code downloads/uploads, firmware changes, PLC start/stop operations, I/O
forcing, configuration modifications, and online sessions across major platforms
including Siemens, Rockwell, Schneider Electric, Emerson DeltaV, GE, ABB, and
Yokogawa.
SCADA Protocol Monitoring: Cross-vendor protocol detection for Modbus TCP,
DNP3, IEC 61850, ICCP, and MMS, identifying unauthorized write operations,
control commands, and configuration changes.
Network Threats (200+ Signatures): Suricata-based IDS detects reconnaissance
(port scanning, enumeration), exploitation attempts (CVE exploits, buffer
overflows), ransomware (WannaCry, NotPetya, Ryuk, Locky, and 200+ families),
malware (including OT-specific threats like TRITON, Industroyer, Havex), worms
(Conficker, Stuxnet indicators), and crypto miners.
Behavioral Anomalies: Baseline deviation detection identifies new network
connections, unexpected communication patterns, new assets, and deviations
from normal operational behavior—effective for detecting unknown threats and
lateral movement.
Vulnerability & Configuration Issues: Identifies known CVEs with VPR scoring,
weak/default credentials, unencrypted protocols, security misconfigurations, and
weak SSL/TLS certificates.
Specific Attack Scenarios Detected:
•Lateral movement: Unauthorized zone-to-zone connections, program downloads
across multiple controllers (T0843), credential reuse patterns
•Privilege escalation: Engineering-level access from unexpected sources,
unauthorized mode changes
•Data exfiltration: Program uploads from controllers (T0845), unusual outbound
file transfers, communication to external IPs
•Insider threats: Unauthorized code/firmware changes, configuration
modifications outside maintenance windows, unexpected I/O forcing
These are techniques mapped directly to our out of the box policies in Tenable OT
Security:
Technique ID Technique Name Tactics
-------------- ---------------- ---------
T0801 Monitor Process State Collection
T0816 Device Restart/Shutdown Inhibit Response Function
T0821 Modify Controller Tasking ExecutionT0835 Manipulate I/O Image Inhibit Response Function
T0839 Module Firmware Persistence,Impair Process Co
T0840 Network Connection Enumeration Discovery
T0843 Program Download Lateral Movement
T0845 Program Upload Collection
T0846 Remote System Discovery Discovery
T0855 Unauthorized Command Message Impair Process Control
T0857 System Firmware
Persistence,Inhibit Response
Function
T0861 Point & Tag Identification Collection
T0873 Project File Infection Persistence
T0881 Service Stop Inhibit Response Function
T0888
Remote System Information
Discovery Discovery
T0889 Modify Program Persistence
Day-to-Day Operations
2.12 What does daily operation look like? How much time does an engineer need to
spend monitoring and responding to alerts?
Time investment depends heavily on tuning maturity. During initial
deployment (first 2-4 weeks), expect 1-2 hours daily for active
tuning—reviewing dozens to hundreds of events, determining what's normal
versus anomalous, and creating exclusions for legitimate operations. After
tuning, mature environments require 5-10 minutes every other day for
routine review: checking new assets, verifying configuration changes match
change management records, investigating high-severity findings, and
acknowledging resolved events.
The main dashboard provides immediate visibility into latest vulnerabilities,
recent events, code changes, policy violations, highest risk assets, and newly
discovered devices. Daily tasks include reviewing new assets (catch rogue
devices), checking configuration changes (verify authorized), reviewing
high-severity findings, and acknowledging resolved events. Weekly tasks
include vulnerability assessment, health checks (sensors online, disk space,
PCAP functioning), policy effectiveness review, and integration verification
(SIEM receiving events, email alerts working).Best practice: Set up SIEM integration, email notifications, or both to enable
event-driven operations rather than daily manual dashboard review. Operators
respond to notifications and periodically verify system health. In steady-state
with integrations, operators work reactively - signing in periodically to verify
sensors are healthy, check for new findings, and ensure integrations function
properly.
2.13 How are alerts presented to operators? (Dashboard, email, SYSLOG, SNMP
traps, API integration)
Tenable OT Security provides multiple configurable alert delivery methods:Web
Dashboard (real-time findings view with severity filtering, search, and
drill-down), Email Notifications (configurable per policy with event details and
link to interface), Syslog Forwarding (CEF, LEEF, JSON formats to any SIEM
like Splunk, QRadar, ArcSight), SNMP Traps (for legacy network management
systems), and REST API (for custom integrations with ServiceNow, JIRA,
SOAR platforms).
Each of the 200+ policies can be individually configured for severity level
(Critical/High/Medium/Low), syslog forwarding, email notification, SNMP traps,
and alerting schedule. Most customers use a multi-tiered approach:
Critical/High events forward to SIEM and email on-call staff; Medium events
forward to SIEM only for daily review; Low events remain in Tenable OT for
investigation as needed. All events are retained indefinitely in Tenable OT for
compliance (CIP-015 R2).
Example configurations:
• "PLC Stop" policy: Severity=High, forward to SIEM, send email to OT team
• "Code Upload" policy: Severity=Low, forward to SIEM only, no email
• "Firmware Download" policy: Severity=High, forward to SIEM, email to OT
and security teams
2.14 What is the typical alert volume in a steady-state OT environment? How many
alerts per day should I expect?
Alert volume varies significantly based on environment size, industry,
operational tempo, and tuning maturity.Pre-tuning (initial 2-4 weeks), expect
dozens to hundreds of events daily as all legitimate operational activities trigger
policies until exclusions are created: small facilities (< 100 assets) see 50-100
events/day, medium facilities (100-500 assets) see 100-300 events/day, and
large facilities (500+ assets) see 200-500+ events/day. Industry matters;
shipping ports have very few events due to static infrastructure, while
manufacturing plants see hundreds per day due to frequent production
changes and multiple shifts with engineering activity.Post-tuning (steady-state), expect a handful of alerts per day (typically
fewer than 10-20 policy violation alerts daily requiring investigation). In very
stable, mature environments, this drops to only a handful per week. Typical
tuning progression: Week 1 = 300 events/day (raw), Week 2 = 150 events/day
(initial exclusions), Week 4 = 30-50 events/day (substantial tuning), Month 2 =
10-20 events/day (mature), Month 3+ = <10 events/day (stable).
Understanding terminology: Events = raw activities logged (everything
observed); Policy Violations = events matching enabled policies; Findings =
deduplicated policy violations in UI (e.g., 10 identical events become 1 finding);
Alerts = policy violations forwarded to external systems. Deduplication
dramatically reduces investigation burden - operators see one consolidated
finding rather than individually acknowledging dozens of identical events.
2.15 How do I investigate an alert? Walk through the workflow from alert notification
to resolution.
Operators receive notifications via email, SIEM, dashboard, or automated
tickets, then log into Tenable OT to navigate to the Findings or Events view.
The event detail page displays event description, source/destination assets,
protocol/port, timestamp, triggered policy, MITRE ATT&CK mapping (e.g.,
T0843 - Program Download), suggested mitigations, and severity. Operators
can drill into asset details (firmware version, vulnerabilities, network
connections, risk score, historical changes), view related events to check for
patterns, review network topology for anomalous connections, and access
packet captures for forensic analysis.
PCAP access: Right-click event to "Export Conversation as PCAP" (extracts
only the specific conversation that triggered the policy) or download full
PCAP.gz files from Data Collection section (all traffic for a time range).
Hardware appliances dedicate 2TB for PCAP storage with rolling retention
providing days to weeks of history. After reviewing context, operators determine
legitimacy: Is this authorized activity (check change management)? Normal
operational behavior (scheduled backup, routine inspection)? Or a security
concern (unauthorized access, unexpected change)?
Resolution actions: If legitimate and should be excluded, create an exclusion
rule directly from the event (configure specificity: narrow for exact
source+destination+time+operation, or broad for general activity type). If
legitimate but should continue alerting, add comments, mark as Resolved, and
reference work order number. If security concern, escalate to security team,
create incident ticket, keep event Open until resolved, and use PCAP as
forensic evidence. All events remain in database indefinitely with full audit trail
(who resolved, when, resolution notes) for CIP-015 R2 compliance. Open
events affect asset risk scores; resolving events reduces risk impact.2.16 Can multiple operators work on the same investigation? Is there collaboration
or case management functionality?
Yes, multiple operators can collaborate through built-in features: multi-user
access (all users see same events/findings with role-based permissions),
comments and notes (visible to all users for investigation coordination), audit
trails (tracks who resolved events and created exclusions), event status
tracking (Open vs. Resolved), and user account management (Admin, Analyst,
Read-Only roles). Operators can add comments like "Checking with
engineering team" or "Verified against change ticket #12345 - authorized" to
coordinate work and prevent duplicate investigations.
For formal case management beyond Open/Resolved status, integrate with
external systems via syslog or REST API: SIEM integration (Splunk, QRadar,
ArcSight) provides formal incident creation, case assignment, and workflow
states; Ticketing integration (ServiceNow, JIRA) automatically creates
incident tickets for High/Critical events with assignment to on-call engineers;
SOAR integration (Cortex XSOAR, Splunk SOAR) enables automated
playbooks and orchestrated response across multiple tools.
Best practice: Use Tenable OT for technical investigation (event details, PCAP
analysis, asset context) and SIEM/ITSM for case workflow (assignment,
approvals, SLA tracking, formal documentation). Document investigation
progress in comments, reference external ticket numbers in resolution notes
(e.g., "Resolved - see INC0012345"), and conduct daily standup reviews to
coordinate open findings across the team.
Maintenance and Updates
2.17 How often do I need to update the software? What is the release cadence for
patches, features, and signatures?
Software Updates: Quarterly releases with occasional service packs between
major versions. Service packs typically address phase-2 improvements to
features released in the previous minor version, or customer-facing bugs
requiring immediate patching. Customers have full flexibility on update
timing—you can apply updates quarterly, wait a year between them, or longer
depending on your operational needs and change control requirements. Our
Software Development Lifecycle (SDLC) is documented and publicly available
at:
https://docs.tenable.com/pdfs/product-lifecycle-management/tenable-software-r
elease-lifecycle-policy.pdfContent Updates (published cadence): DFE (Device Firmware Enumeration)
updates are published twice weekly. Vulnerability Plugin updates and IDS
Signature updates are both published daily.
Recommended update schedule for air-gapped environments: Software
updates quarterly or as needed for critical patches; Plugin and IDS updates
weekly or monthly depending on change control process; DFE updates
monthly. Content updates can be applied independently from software updates
with no downtime—they take effect immediately without system restart.
2.18 What is the update process? Can updates be scheduled during maintenance
windows? How long does an update take?
Update Process: For air-gapped environments, download update files (ISO for
software, or DFE/Plugin/IDS files for content) on an internet-connected system,
transfer via approved media, then upload through the Tenable OT web
interface. Updates can be applied immediately, scheduled for a specific
date/time, or initiated via REST API or command line interface (CLI). Software
updates to Tenable OT Security require temporarily shutting down the service
during the update—typically no system reboot required unless performing Linux
kernel updates or critical OS patches.
Update Duration:
•Software ISO upload: 5-10 minutes depending on connection speed
•Software update application: 15 minutes to 1 hour depending on site age,
hardware specs, and version gap
•Plugin updates: Up to 1 hour for indexing after upload
•DFE and IDS updates: Instantaneous after upload
Multi-Component Updates: Update the ICP first, then use the ICP web
interface to initiate sensor updates (individually or in bulk). For linked OT
Agents, upload an Agent update file to the ICP to bring agents to the latest
version.
Monitoring Downtime: During software updates to the ICP or sensors,
monitoring is temporarily unavailable for the duration of the upgrade process
(typically 15-60 minutes). Content updates (DFE, Plugins, IDS) apply with no
monitoring downtime. Plan software updates during scheduled maintenance
windows to minimize operational impact.2.19 Have updates ever caused monitoring gaps or outages? What risks exist during
the update process?
Historical Issues: Yes, there have been problematic releases that caused
performance issues or instability due to specific protocols or features being
used. When this occurs, Tenable releases a service pack as quickly as possible
to address the issue. This is one reason we recommend piloting updates on a
test site before broad deployment.
Monitoring Gaps: Any network traffic that occurs while the Tenable OT service
is stopped during an update will not be analyzed and is lost—there is no
buffering or queuing of traffic during the update process. Plan software updates
during off-peak hours or scheduled maintenance windows to minimize the
impact of this monitoring gap (typically 15-60 minutes).
Mitigation and Rollback: All updates can be rolled back, and customers can
apply downgrades or upgrades to specific versions via command line. If an
update fails mid-process, the system automatically detects the failure and
reverts to the previously installed version. All configuration (policies, exclusions,
settings) and data are preserved during updates, downgrades, and
upgrades—no data loss occurs between versions.
Best Practices to Reduce Risk:
• Take a backup of all sites using the Tenable Core Cockpit backup utility before
updating
• Identify a pilot site for testing updates before rolling out to production sites
• Update during maintenance windows or off-peak operational hours
• If issues occur, contact Tenable Support with diagnostic information for
troubleshooting
Version Compatibility: The ICP should run a newer or equal version
compared to its sensors. If a sensor is already linked and running a newer
version than the ICP, it will continue to function without issue.
2.20 How do I back up the configuration and monitoring data? What is the recovery
process if the system fails?
Backup Scope: The Tenable Core Cockpit backup utility creates a complete
snapshot of the system including all asset details, vulnerabilities, events, and
configurations. PCAP data is excluded due to size. Restoring from a backup
returns the system to the exact state at the time of backup.Backup Methods: Backups can be run manually or scheduled using standard
Linux cron jobs/services. Backups can be stored locally on the appliance and
downloaded periodically, but best practice is to configure remote storage
(file server) so backups are automatically transferred at the time of generation.
Typical backup file size ranges from 1.5 to 5 GB.
Recovery Process: Restore from backup via the Cockpit web interface by
uploading the backup tarball. The restore process takes approximately 30
minutes. Backups can be restored to any other system—hardware appliance to
virtual machine or vice versa—with no compatibility issues. If an ICP appliance
fails completely, restore the backup to replacement hardware or a new VM.
Sensor Backups: Sensors do not require backups. Sensors act as forwarding
devices for SPAN traffic or active query brokers—they do not store data of
value. All monitoring data is stored on the ICP.
Enterprise Manager: OT Enterprise Manager does not currently have backup
capability. Each managed ICP should be backed up individually.
2.21 What ongoing maintenance is required? (Database cleanup, storage
management, health checks, etc.)
Automated Maintenance: Tenable OT Security performs nightly cleanup and
hygiene tasks automatically to maintain stability and index performance.
Database maintenance is automatic—users can optionally remove events older
than a certain age, but this is typically unnecessary.
Storage Management: For very large sites (thousands of assets), storage
expansion may be required after several months as tens of thousands of
gigabytes of asset data accumulates. Expand VM storage or migrate to a larger
appliance model as needed. PCAP data uses dedicated rolling retention
storage (2TB on hardware appliances). System logs rotate automatically and
can be forwarded to external syslog servers for long-term retention.
Health Monitoring: Built-in health alerts notify administrators when disk space
reaches thresholds, licenses approach expiration, or other system issues occur.
Monitor sensor health to ensure they are receiving SPAN traffic appropriately
and remain connected to the networks they are assigned to monitor.
Certificate Management: SSL/TLS certificates on the appliance should be
renewed yearly or on a regular cycle. Certificate management can be
performed directly through the web interface.Maintenance Frequency: Ongoing maintenance is infrequent and typically
performed only when errors or performance issues arise. Weekly review of
system health status and sensor connectivity is recommended as part of
routine operations (see question 2.12).
Tuning and Optimization
2.22 How often does your solution require tuning to maintain effective detection?
What triggers the need for tuning?
Plugin & IDS Ruleset Updates: Updating Tenable Nessus plugins and
Intrusion Detection System (IDS) Engine Ruleset to the latest versions ensures
that OT Security monitors your assets for all the latest known vulnerabilities.
OT Security provides an option to update classification, family, and coverage
through the Dynamic Fingerprinting Engine (DFE) Cloud Updates. You can
perform updates through the cloud, both automatically and manually, and
offline as well.
Tuning Frequency: Tenable publishes plugin updates as soon as a CVE listing
is available for a given vulnerability to ensure customers have accurate
detection. Customers can choose to update automatically for cutting edge
detection. In addition, customers can select an update frequency that meets
their own risk thresholds.
See: https://docs.tenable.com/OT-security/4_5/Content/Settings/Updates.htm
2.23 What is involved in the tuning process? Can non-expert operators perform
tuning or does it require vendor support?
Tuning Process: See:
https://docs.tenable.com/OT-security/4_5/Content/Settings/Updates.htm
Does it Require Vendor Support: Vendor support can be helpful in learning
the basics of the platform, but is not required.
2.24 How do I whitelist legitimate communications that are flagged as anomalous?
Whitelisting: Findings in Tenable OT can either be marked as “Resolved” or
“Excluded from Policy” depending on the analyst’s view of the issue. Resolved
findings will return as an anomalous finding in the event that the rule for the
event is triggered again. Excluding a finding from Policy permanently removes
detection for that issue.
See:
https://docs.tenable.com/OT-security/4_5/Content/Vulnerabilities/PolicyViolatio
ns.htm#Resolve-a-finding2.25 Can tuning be exported from one system and applied to similar systems to
reduce effort?
Tuning Exporting: Each Tenable OT appliance independently manages their
own Plugin and Policy rule sets. There is no current ability to create and export
custom policy sets between environments.
Section 3: Compliance and Reporting
3.1 What reports does your solution generate for CIP-015 compliance? Can you
provide examples?
CIP-015 Reports: Tenable OT does not provide pre-made reports for CIP-015
compliance reporting. However, we do offer a Compliance Dashboard for CIP
that allows in-product monitoring of compliance adherence. See:
https://docs.tenable.com/OT-security/4_5/Content/Dashboards/ComplianceDas
hboard.htm
3.2 How do I document the risk-based rationale for selecting which network
segments to monitor (R1.1 requirement)?
R1 – Network Security Monitoring
To satisfy the requirements of NERC CIP-015, organizations must implement a
comprehensive monitoring solution. Tenable OT Security is purpose-built to
help you address R1 by enabling you to:
● Gain complete visibility with continuous, real-time monitoring of all
network traffic, including both north-south and lateral (east-west)
communications between critical assets, to ensure no activity goes
unseen.
● Automatically discover all of your OT assets and map your entire OT
asset inventory, including IoT assets and shadow IT, to create
comprehensive and continuously updated inventory — a foundational
step for any compliance initiative.
● Detect advanced threats by establishing a dynamic baseline of normal
network behavior and leveraging advanced detection methods to
automatically identify and alert on any deviation, generating events
whenever a deviation from normal, established network behavior is
detected. This allows you to move beyond traditional signature-based
detection to uncover novel threats. generating security alerts or log
entries whenever a deviation from normal, established network behavior
is detected.
● Track and analyze device configuration changes and their associated
communication streams, providing a critical audit trail for change
management.● Contextualize OT risk intelligence with deep packet inspection (DPI) to
gain detailed situational awareness. This enriches alerts with critical
context, enabling a more informed and rapid response.
● Prioritize with Risk-Based Vulnerability Management by automatically
identifying vulnerabilities and assigning a Vulnerability Priority Rating
(VPR) for each, so you can prioritize remediation efforts on the most
critical exposures first.
3.3 How do I prove data retention for anomalous events (R2 requirement)? What
reports or logs demonstrate this?
R2 – Data Retention
Effective incident response and forensic investigations depend on reliable,
protected data. Tenable OT Security ensures you have the evidence you need
when it matters most by:
● Maintaining a comprehensive audit trail: Log all network traffic metadata
and industrial control system (ICS) device activities to support forensic
investigations and security evaluations.
● Tracking configuration changes: Implement configuration file version
control that automatically detects and highlights changes between a
device's current and previous configurations, providing a clear audit trail
for change management.
● Integrating with your enterprise IT ecosystem: Securely export event
data to external Syslog, SMTP, and SIEM platforms, enabling long-term
storage and seamless integration with your existing security operations.
Reports and Logging: All data collected by the Tenable OT platform are
stored under the Vulnerabilities heading (for Plugin-based detection of
vulnerabilities) or the Findings heading (for Policy-based violations of device
configurations or traffic). All data collected by the platform is retained
indefinitely.
3.4 How do I prove data protection from unauthorized modification or deletion (R3
requirement)?
R3 – Data Protection
The security and integrity of the monitoring data itself is a key component of
NERC CIP-015. Tenable OT Security helps you protect this data from
unauthorized access or alteration by allowing you to:
● Enforce least privilege: Create custom, role-based access management
policies to define precisely who can access the platform and what
actions they can perform.
● Monitor for policy violations: Configure real-time alerts on attempts to
bypass security policies, change configurations, or access sensitive
data, helping you prevent unauthorized access.● Establish clear accountability: Leverage a detailed audit trail that
establishes clear responsibility and accountability for all activities on the
network, simplifying compliance audits and post-incident analysis.
3.5 Does your solution maintain audit logs of who accessed monitoring data, when,
and what they did?
Audit Logs: Platform Audit Logging for Tenable OT can be found under the
Settings menu. Audits include the time an event took place, a brief description
of the event, and the user who took the action. All Audit Logs can be sent to a
Syslog server if desired.
See:
https://docs.tenable.com/OT-security/4_5/Content/Settings/SystemLog.htm
3.6 Can I generate reports showing the baseline establishment process and how it
evolved?
Baseline Establishment: Tenable OT offers two methods of baseline
establishment, either via our Network Baseline functionality or our Policy
Engine.
Network Baselines help define normal network traffic, which can then trigger
our Network Baseline Deviation Policies. More here:
https://docs.tenable.com/OT-security/4_5/Content/Network/NetworkMap.htm#S
et-a-Network-Baseline
Tenable OT’s Policy Engine allows administrators to define several different
alerts against set baselines, including:
● Configuration Events
● Network Events
● SCADA Event Policies
● Network Threats Policies
More on specific Policy configurations can be found here:
https://docs.tenable.com/OT-security/4_5/Content/Policies/Policies.htm#PolicyCategories-and-Sub-Categories
There are no reports that outline how baselines are set and how baselines are
changed over time. Audit Logs provide an inventory of all changes made on the
platform, including to Policy settings. We also cover this earlier in Section 1.14.
3.7 What evidence does your solution provide for NERC audits? Can reports be
exported in PDF or other auditor-friendly formats?
NERC Audit Exports: We currently do not have a pre-built PDF export for
NERC Audits, specifically. However, Tenable OT offers both an ExecutiveSummary report in PDF format as well as a raw export of events, findings, and
asset inventory to CSV from their respective panes in product.
Section 4: Expanded Scope - EACMS, PACS, SCI
Note: CIP-015-2 will extend monitoring requirements beyond the ESP to include
EACMS, PACS, and SCI. Expected compliance around 2029-2030.
4.1 Can your solution monitor authentication servers (Active Directory, RADIUS,
TACACS+) that sit outside the ESP?
Answer: Tenable offers specialized tooling to monitor Authentication Services,
found both in Tenable Identity Exposure and Cloud Security. Either or both of
these tools can be purchased in a Tenable ONE platform alongside Tenable
OT, providing a comprehensive and unified view of technical risk.
More on Tenable Identity Exposure:
https://docs.tenable.com/identity-exposure.htm
More on Tenable Cloud Security: https://docs.tenable.com/cloud-security.htm
4.2 Can your solution monitor VPN gateways and remote access infrastructure?
What visibility do you have into VPN sessions?
VPN Gateway Monitoring: This capability is out of scope for our products
Visibility into VPN Sessions: This capability is out of scope for our products
4.3 Can your solution monitor jump hosts or bastion hosts? Can you track who
connects and what they access?
Monitoring Jump/Bastion Hosts: Both Tenable OT, Vulnerability
Management, and Security Center have the ability to scan these kinds of hosts
for weaknesses and vulnerabilities, but active monitoring of these targets is
outside of scope for our products.
Tracking Connections to Jump/Bastion Hosts and Access: This capability
is out of scope for our products
4.4 Can your solution monitor physical access control systems (badge readers,
door controllers)? What integration methods are supported?
Monitoring PACS:
Integration Methods:
4.5 Can you correlate cyber events with physical access events? For example, can
you alert if someone swipes in and immediately establishes a suspicious
network connection?Answer: This capability is out of scope for our products
4.6 Can your solution monitor virtualized infrastructure (hypervisors, virtual
switches, VM-to-VM traffic)?
Monitoring Virtualized Infrastructure: Tenable OT has the ability to monitor
traffic from VM devices to OT solutions. However, the product is not designed
to conduct traditional IDS/IPS in the same manner as a firewall or similar
solution.
4.7 On shared networks with both CIP and non-CIP assets, can you filter
monitoring to only CIP-relevant communications?
Answer: We only monitor CIP assets with our solution. Traffic monitoring for
non-CIP assets is out of scope.
4.8 How do you identify which EACMS/PACS communications are in-scope vs.
out-of-scope? What configuration or tagging is required?
4.9 If I deploy your solution for the expanded scope, what additional hardware,
storage, or licensing is required?
Licensing for Additional Tenable Products/Solutions:
Tenable Identity Exposure, Cloud Security, and Tenable ONE are all
cloud-hosted SaaS solutions. Licensing for each of these products is handled
as follows:
● Tenable Identity Exposure: Licensed per user in the authentication
service (AD/Azure AD.) This includes service accounts, etc.
● Tenable Cloud Security: Licensed per Billable Asset. Billable Assets
vary based on the type of asset in the cloud. A guide with finer details
can be found here:
https://www.tenable.com/downloads/api/v1/public/pages/cloud-security/d
ownloads/24652/download?i_agree_to_tenable_license_agreement=tru
e
● Tenable ONE: Licensed per asset, regardless of asset type. Includes all
assets seen by any deployed sensor product.
Section 5: Support and Training
5.1 What training do you provide? How long is the training and what format
(on-site, virtual, self-paced)?Answer: Tenable provides a variety of training depending on level of skill and
desired skills acquisition.
● Tenable OT Security Introduction (1hr duration, virtual, self-paced):
This on-demand course, offered at no charge, consists of a series of
short videos that outline the foundational building blocks you need to
deploy, configure and operate Tenable’s Operational Technology (OT)
platform. Designed for individuals new to the solution and seeking a
basic level of proficiency, this course is a recommended prerequisite for
the instructor-led Tenable OT Security Specialist course. (More:
https://static.tenable.com/ps/DS_OT_Intro_Course.pdf)
● Tenable OT Security Specialist (2-day, 16hrs, Remote): In this
instructor-led, fast paced, two-day course, you will learn how to deploy,
configure and operate Tenable’s Operational Technology (OT) platform.
Content includes policy configuration, integration with Tenable Security
Center and troubleshooting. This course is great preparation if you are
seeking the Tenable OT Security Specialist certification. (More:
https://www.tenable.com/education/courses/ot-security-specialist)
○ Instructor Led Training: $2,200 MSRP (75% discount offered to
Partners)
○ Practical Exam: $325 MSRP
○ Written Exam: $215 MSRP
5.2 What level of expertise is needed to operate your solution effectively? (Network
security basics, ICS/OT knowledge, vendor-specific training?)
Answer: Network Security basics as well as a base of ICS/OT knowledge is
enough to begin basic installation and administration of the solution. Our
training offerings are designed to assist users with basic understanding as well
as deeper configuration knowledge specific to the product.
Use of the product is improved with a deeper understanding of the threat
landscape and hands-on experience in deploying and managing ICS/OT
Networks.
5.3 What ongoing support is included? (24/7 hotline, email support, on-site visits,
remote assistance?)
Post Sales Support: Purchase of a Tenable product includes 12x5 support.
Support is available via chat and tickets. Tickets can be opened with support
via the Tenable Connect portal. Tenable Connect access is provided upon
purchase and can be granted to additional users as needed. Remote sessions
are available on a case-by-case basis.
On-Site Support: Not currently offered via any included or supplementary
support packages.5.4 What is your typical response time for support tickets? Do you offer premium
support options?
Support Response Times: Email/Connect-based tickets have a default 24hr
SLA for response from support engineers. However, responses can be quicker
based on escalating case priority (P1 - P4) depending upon the product’s
working condition and impact to customer production sites.
Premium Support Options: Tenable offers several enhanced support options
to meet the needs of a wide variety of customers. Pricing on these options must
be obtained from your sales rep:
● Advanced Support:
○ 24x7x365 support with reduced SLAs on response times (24hr
P4, 12hr P3, 4hr P2, 2hr P1)
○ Adds Inbound Phone Support
● Premier Support:
○ Builds on the benefits of Advanced Support
○ Shortens SLA times for responses to 12hr P4, 6hr P3, 2hr P2, 1hr
P1
○ Adds skip to Tier II support by default
○ Ability to add a Technical Account Manager for environment
planning and strategic guidance at an additional cost
● Elite Support:
○ Builds on the benefits of Premier Support
○ Replaces Tier II Support with a named Elite Engineer
○ Includes environment mapping to best understand optimal
product deployment
○ Environment health checks & proactive support
○ Early Access to new product features and releases
○ Ability to add a Technical Account Manager at an additional cost
● Dedicated Elite Support:
○ All the benefits of Elite Support, but with a named Elite Engineer
dedicated to your account
○ Technical Account Manager at an additional cost
5.5 Do you provide professional services for initial deployment, configuration, and
tuning? What does that cost?
Professional Services: Tenable offers both standardized and customized
professional services for deployment, configuration, and initial tuning of any of
our products.
● Quick Start Onsite Implementation - $25,200 MSRP
● Quick Start Remote Implementation - $20,800 MSRP
● Health Check Onsite - $13,600MSRP
● Health Check Remote - $9,600 MSRP● Custom engagements are available. Cost will vary depending on
scope.
5.6 Is there a user community, knowledge base, or documentation portal available?
User Community & Knowledge Base: Tenable’s user community and
knowledge base can both be found at Connect.tenable.com. The Connect site
includes useful technical articles for specific issues and troubleshooting, a
management portal for your licensing, and the ability to discuss issues with
other Tenable customers.
Documentation: Tenable offers a wide variety of documentation on their
product offerings. Some documentation, such as proprietary data about
products, requires authentication to our platforms to view.
● Docs.tenable.com - Product documentation and quick start guides for
initial deployment & configuration of Tenable products.
● https://www.tenable.com/partners/technology - A listing of all of our
technology partners we integrate with, including references to
documentation and a listing of whether Tenable or the third party vendor
is responsible for maintaining the integration.
● Developer.tenable.com - Tenable’s API explorer and list of API
endpoints. Provides guidance on building API calls to our products using
the coding language of your choosing as well as parameters and limits
of calls to a given endpoint.
● Plugins.tenable.com - A full listing of what vulnerabilities and
weaknesses Tenable products can detect in addition to the required
pre-requisites for detection. Also contains our “Plugins Pipeline,” which
shows all active plugin detections in development by our development
team.
● https://github.com/tenable/pyTenable - Tenable’s documentation and
repository for PyTenable, our own unique pythonic interface to Tenable’s
RESTful API endpoints.
Section 6: Costs and Licensing
6.1 What is the licensing model? (Per device, per sensor, per monitored asset, per
network segment, flat fee?)
Licensing Model:
[DH Notes]
- Licensed based on live assets, minimum 12 month license.
- License is for Tenable OT Security
- Hardware, if needed, is all optional and one-time cost.
- You can supply your own suitable HW. (BYO-HW)
- Licensing discount resembles Tenable One (per asset progressive)- We do offer a partner assessment license for free. (Internal docs
linked here)
- [FINAL] Tenable OT Security Assessment Playbook - P…
- Tenable OT Assessment License - PARTNER FACING V…
6.2 What are the upfront capital costs for hardware and software?
Software Costs:
● MSSP Partner Owned Licensing Model (Partner discount is initially
20% with the ability to grow to higher discount levels)
○ $55/asset for 100-1000 assets MSRP
○ $30.51/asset for 1000+ MSRP
● MSSP Customer Owned Licensing Model (Partner discount is initially
10% with the ability to grow to higher discount levels)
○ $55/asset for 100-1000 assets MSRP
○ Licenses over 1000 assets use a progressive formula to increase
discounts on the assets above 1000
Hardware Costs: (Core Appliance & Sensor)
● Configurable Sensor - $1500 each MSRP
● Core Platform - $7500 MSRP
● Mini Core Platform Hardware - $4000
● Extra Large Core Platform - $20,000
6.3 What are the annual recurring costs? (Maintenance, support, subscription,
threat intelligence feeds?)
Annual Recurring Costs: (We do not charge independently for threat
intelligence feeds)
6.4 Are there additional costs for professional services, training, or deployment
assistance?
Professional Services & Deployment Assistance: See section 5.5 for a
review of our Professional Services offerings and associated costs.
Training: Please see section 5.1 for a review of our training offerings for
Tenable OT and the associated costs.
6.5 What happens if I need to expand monitoring to additional sites or assets? How
does pricing scale?
Expansion Quoting & Pricing: We can increase license size at any time. We
would coterm and prorate the cost of the additional assets.
6.6 Are there any hidden costs? (Storage expansion, additional modules,
integration costs, etc.)Hidden Costs: Tenable prides itself on being transparent and straightforward
in pricing. Hardware Appliance costs, annual licensing costs, and any additional
Professional Services/Training/Support pricing are provided at request and up
front to the customer. Tenable OT also includes all functionality baked into the
software; there is not an additional cost to enable specific modules or
functionality.
Section 7: Architecture and Integration
7.1 Can your solution integrate with our existing SIEM? What integration methods
are available (syslog, API, agent)?
Available Integrations: Tenable OT integrates with a variety of products,
including: ticketing solutions, SIEM tools, and network monitoring appliances. A
full list can be filtered for Tenable OT and by product type at
https://www.tenable.com/partners/technology
Integration Methods: Integration methods vary by tool type, but most
commonly, these integrations either call on our RESTful API or Tenable OT’s
GraphQL API to interact with Tenable OT.
7.2 Can alerts trigger actions in other systems (firewall rules, switch port shutdown,
incident tickets)?
Answer: The actions that the third party solutions take vary between solutions.
Please visit the documentation per a given integration at the
Partners/Technology site to view the details about specific integration.
7.3 How does your solution handle distributed deployments across multiple control
centers or substations?
Distributed Deployments: Tenable OT offers the Enterprise Manager, which
allows for a deployment of an OT instance and sensors at individual sites with
the Enterprise Manager aggregating management and reporting from all child
sites. More here:
https://docs.tenable.com/OT-security/enterprise-manager/4_5/Content/Introduct
ion/Introduction.htm
MSSP Portal for Estate Environments: For sufficiently large customers
looking to utilize Tenable ONE across multiple child environments with
segmented data storage and RBAC, Tenable’s MSSP Portal can be a viable
solution. The MSSP Portal provides centralized back-end access to multiple
cloud instances from a single SSO login. In addition, data in each child
environment remains compartmentalized from each other instance connected
to the portal. This can be useful for mergers & acquisitions, where Enterprise
customers can simply adopt the Tenable environment from a new company into
their portal to give their IT teams immediate ability to start working.7.4 Can monitoring data be centralized for enterprise-wide visibility? What are the
bandwidth requirements between sites and the central system?
Enterprise-wide Data Monitoring: This can be handled via either of the
methods described in 7.3.
Bandwidth Requirements: There is not a firm bandwidth requirement
between a local ICP Server and the Enterprise Manager.
7.5 What are the single points of failure in your architecture? How do you achieve
high availability?
Single Points of Failure: For hardware based deployments, single points of
failure can include the OT Sensor or OT ICP Server. However, cloud and virtual
appliance deployments can provide additional resiliency vs. a hardware-based
installation of the ICP Server.
High-Availability Setup: Tenable OT does not currently support High
Availability.
7.6 Does your solution support disaster recovery or geographic redundancy?
Disaster Recovery: Tenable OT supports the ability to backup and recover the
ICP Server in the event of a catastrophic failure when deployed as either the
hardware appliance or as a virtual machine. More information can be found
here:
https://docs.tenable.com/OT-security/4_5/Content/Settings/RestoreBackupUsin
gCLI.htm
Geographic Redundancy: Since Tenable OT products are installed on the
customer’s site, there is no geographic redundancy built in.
7.7 What APIs or integration points are available for custom workflows or
automation?
API Endpoints: Tenable OT offers a GraphQL endpoint, which can be
interacted with via the GraphiQL Playground. More information on configuring
the Playground here:
https://developer.tenable.com/docs/ot-graphiql-playground
Tenable ONE Integration: For data flowing from Tenable OT to Tenable ONE,
you gain the ability to query that data from Tenable ONE’s unified inventory.
Queries made to Tenable ONE are RESTful, with a full list of available
endpoints at developer.tenable.com
Additional Notes, Concerns, or Limitations