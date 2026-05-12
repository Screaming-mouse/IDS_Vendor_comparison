NERC CIP-015 Vendor Capability Questionnaire
Vendor Name: Forescout
Product:
Evaluated By:
Date:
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
You do not need to purchase hardware—the Forescout solution can be
deployed using your own hardware, virtual machines on platforms like VMware,
Hyper-V, or KVM, or cloud infrastructure such as AWS, Azure, or GCP.
However, if you choose to use Forescout-branded hardware appliances, the
following options are available:
Appliance Models:
Forescout 6120, 6140, 6160 (1U 19" rack servers) — Designed for large
deployments with throughput up to 1.5 Gbps (6120), 2 Gbps (6140), or 5-10
Gbps (6160). Specifications include processors ranging from 1x Intel 4410Y
12C/24T (6120) to 2x Intel 5418Y 48C/96T (6160), 64-128 GB RAM, and
NVMe storage (RAID-1+HS) with 3x 960GB drives.
Forescout 5120, 5140, 5160 (rack servers) — Support 1,000 (5120), 5,000
(5140), or 20,000 (5160) devices under management.
Forescout 4130 (industrial PC) — Medium-sized deployments supporting up to
800 Mbps throughput. Specifications include Gen 8 Intel Core i5-8500T 6C/6T
CPU, 32GB DDR4 RAM, 512GB SSD, and 4x 10/100/1000 Mbps Ethernet
monitoring interfaces. Operates in harsh environments (-40°C to +50°C).Forescout 2130 (lightweight sensor) — Small deployments supporting up to
500 Mbps throughput, designed for harsh environments with short-depth rack
or DIN-rail mounting options.
Virtual Appliance Specifications:
If deploying virtually, minimum requirements are 4 vCPUs, 12GB RAM, and
400GB storage. CPUs and memory must be dedicated to the appliance. Virtual
appliances are supported on VMware ESXi, Microsoft Hyper-V, Linux KVM, and
Nutanix AHV. Additional requirements include maximum disk latency of 5ms,
I/O Read/Write of 200MB/s or higher, and minimum 2.0 GHz CPU with no CPU
over-commitment.
Sensors:
Sensors can be deployed as physical appliances, virtual machines, or
containers on supported network devices. Network taps and packet brokers
(e.g., Gigamon) can be leveraged for broader asset discovery.
Console Requirements:
You must supply a non-dedicated machine to host the Forescout Console
application with 2GB RAM, 1GB disk space, and an operating system such as
Windows, Linux RHEL/CentOS, or macOS.
1.2 Where do I need to physically install these devices? Describe placement
requirements relative to the ESP, network topology, and monitored assets.
Forescout appliances and sensors must be positioned at network locations
where they can see vital traffic and protect connected devices. The specific
placement depends on your deployment goals and network topology: Relative
to the ESP (Electronic Security Perimeter): For environments with defined
ESPs, sensors should be deployed to monitor access points and
communication within these perimeters. This enables continuous monitoring of
ESP access points and maintains detailed logs of all activities for auditing
purposes. Network Topology Considerations: At connection points between
network segments — Position appliances at the boundary between the internal
network and other network areas to protect against infection and attack
attempts from different segments (e.g., contractor segments)Behind VPN
concentrators — Place sensors where encrypted VPN channels are decrypted
and traffic enters your network Behind remote access servers — Deploy where
remote access users enter your network Within broadcast domains — For
admission control policies, position appliances within broadcast domains,
preferably mirroring trunk ports Between segments or VLANs — For Virtual
Firewall functionality, place appliances between network segments or VLANs
Relative to Monitored Assets: Sensors can be placed physically near control
rooms, edge nodes, data centers, distributed substations, or plants dependingon asset location and criticality. The platform supports flexible placement based
on: Bandwidth of ingested (monitored) traffic Environmental deployment
requirements (temperature, humidity)Availability of virtual or managed switches
Asset density and risk levels Traffic Capture Methods: Physical placement
depends on your chosen traffic capture method: Connection to switch
SPAN/Mirror ports RSPAN/ERSPAN for VLAN mirror or routed mirror traffic
from remote locations Local TAP or visibility plane using intelligent network taps
In-line TAPs or optical splitter Central packet brokers. The platform supports
monitoring multiple VLANs (tagged traffic), tagged ports (802.1Q), single
VLANs (untagged), or single ports (untagged). It's recommended to monitor
authentication traffic between end users and authentication servers, and HTTP
traffic between end users and the Internet/Intranet for web-based notifications.
Deployment Flexibility: Sensors can be deployed as physical appliances
(including ruggedized form factors for industrial settings), virtual appliances on
VMware ESXi or Microsoft Hyper-V, or containerized sensors running directly in
switches, routers, packet brokers, and other edge devices. This enables
distributed monitoring without dedicated hardware in some scenarios.
1.3 What are the network connectivity requirements? (SPAN ports, TAP locations,
switch configurations, firewall rules, etc.)
Our platform requires the following network connectivity configurations: SPAN
Port Requirements: SPAN ports can be optionally configured to monitor
network traffic for enhanced device discovery and classification. We analyze
SPAN traffic to capture HTTP traffic, banners, and communication patterns
between devices. For east-west traffic visibility between devices on the same
VLAN, SPAN ports should be configured at appropriate network switch
locations to capture both north-south and east-west traffic flows. Note that
SPAN traffic is not supported when Appliances are deployed in cloud
environments. TAP Locations: We support TAP configurations as an alternative
to SPAN ports for traffic analysis. TAPs can be deployed to monitor network
segments for device discovery, classification, and behavioral visibility. Switch
Configurations: We integrate with network switches using SNMP (v1, v2, v3)
and CLI/SSH access to poll switches for device connectivity information
including ARP tables and MAC address tables. Each Appliance requires a
single management connection to the network with an IP address on the local
LAN. We support over 40 different network device manufacturers including
Cisco Catalyst, Nexus, HP, Nortel, Juniper, Linksys, Meraki, and others,
working with both legacy and modern network infrastructure without requiring
network uplifts or reconfigurations. Firewall Rules and Port
Requirements:22/TCP (SSH): Required from the platform for remote inspection
of OS X and Linux endpoints and communication with network
switches/routers; required to the platform for command line interface
access2222/TCP (SSH): Required to the platform for High Availability physicalAppliance access25/TCP (SMTP): Required from the platform to access
enterprise mail relay53/UDP (DNS): Required from the platform to resolve
internal IP addresses13000/TCP: Required from machines running the
Forescout Console to the Appliance management connection SSL ports:
Required for Appliance-to-Appliance communications HTTPS: Required for
reporting functionality Additional communication requirements include NTP,
HTTP/HTTPS (based on your PKI configuration), NetFlow data reception,
SNMP trap reception from switches and controllers, 802.1x RADIUS
monitoring, and DHCP request monitoring. Plugin-specific integrations may
require additional ports depending on use cases.
1.4 What power, cooling, and rack space requirements exist for the hardware?
Physical appliances require rack space, power, and cooling infrastructure.
Specific power requirements vary by appliance model: Forescout 4130 (OT
Monitoring Sensor): Nominal input 24VDC with 100-240 VAC power supply (up
to 120W, 50-60Hz). Maximum power consumption is 52.8W. Forescout 5120,
5140, 5160: 2 x 750W AC redundant power supply units, 100-240 VAC, 50-
60Hz, auto-ranging. Forescout 6120, 6140, 6160: Rack-mounted servers
requiring standard data center power and cooling (specific wattage not detailed
in available specifications). The 4130 sensor has compact dimensions (280mm
x 210mm x 80.5mm, 4.8kg) and can be mounted via DIN rail or wall mount.
Operating temperature range is -40°C to +50°C, making it suitable for harsh
environments. Virtual appliances eliminate physical rack space, power, and
cooling requirements, as they run on existing virtualization infrastructure.
1.5 Do you offer virtual appliances or software-only deployments? What are the
host system requirements?
Yes. We offer virtual appliances that can be deployed on VMware ESXi,
Microsoft Hyper-V, Linux KVM, and Nutanix AHV. Virtual appliances are
available in multiple sizes (extra-small, small, medium, large, and extra-large)
and can be deployed on-premises or in public cloud environments including
AWS, Azure, and Google Cloud. Host System Requirements: Maximum disk
latency of 5msRecommended I/O Read 200MB/s or higher, I/O Write 200MB/s
or higher Minimum 2.0 GHz CPU (Skylake or equivalent or newer
recommended)No CPU over-commitment on virtual hosts CPUs and memory
must be dedicated or reserved to the virtual appliance Minimum storage of
200GB (300GB minimum recommended for newer versions, with 400GB
recommended for future upgrades)Up to 2TB of virtual storage supported for
local debug logs. We also offer software-only deployments through container or
embedded options for lightweight edge use cases, enabling distributed
monitoring without dedicated hardware.Data Sources and Collection
1.6 What data can your solution use as input? (Full packet capture,
NetFlow/sFlow/IPFIX, syslog, SNMP, API calls, etc.)
Our solution can use the following data as input:
NetFlow/sFlow/IPFIX: We support NetFlow, sFlow, Flexible NetFlow, and IPFIX
for traffic flow analysis.
Syslog: Syslog data collection is supported
SNMP: We collect SNMP traps and perform SNMP queries to endpoints and
network devices.
API calls: We integrate via REST APIs, public/private cloud APIs (AWS, Azure),
infrastructure APIs, and direct vendor connectors.
SPAN traffic (Deep Packet Inspection): We monitor SPAN ports for HTTP useragent, TCP fingerprinting, DHCP requests, and support DPI of over 350
protocols including medical and OT/ICS protocols.
DHCP: DHCP fingerprinting via IP-helper or SPAN.
RADIUS: RADIUS authentication requests
TCP headers: TCP fingerprinting and header analysis
HTTP headers: HTTP user-agent data
Additional protocols: WMI, RPC, SMB for Windows devices; SSH for macOS
and Linux; and SQL for external database queries
1.7 Does your solution support passive monitoring only, or does it require active
scanning? If active, how is this controlled to avoid disrupting OT devices?
We support both passive monitoring and active scanning, with passive
monitoring as the primary method for OT environments. Passive Monitoring:
Our platform uses Deep Packet Inspection (DPI) of 300+ industrial protocols
including Modbus, DNP3, S7, Ethernet/IP, Step7, and OPC to continuously
discover devices, detect vulnerabilities, and assess risks without touching or
interfering with devices. This passive visibility enables continuous risk
assessment while maintaining operational continuity—no scans, probes, or
commands are sent to production devices during normal operation. Active
Scanning Controls: When deeper inspection is required, such as confirming
firmware versions, patch status, or device responsiveness, we can use
targeted active queries. These active queries are: Vendor-approved and
protocol-compliant. Rate-limited to minimize network and device impact Highly
targeted and configurable based on any device or network attributes Scheduled
to run only during maintenance windows to ensure production systems are notdisrupted. We also provide a passive group feature that can be populated
based on any device or network attributes and can be populated manually. This
passive grouping feature is commonly used by our healthcare customers to
ensure patient care is not at risk. Administrators can fine-tune or disable
scanning on specific IP addresses, subnets, or device types, safeguarding
sensitive equipment that might otherwise be disrupted by active probes. This
approach ensures environments remain in compliance with OT safety and
reliability standards, such as IEC 62443 and NIST 800-82.
1.8 What protocols and industrial control system (ICS) protocols does your solution
understand? (Modbus, DNP3, IEC 61850, OPC, etc.)
We support over 300 OT, IT, IoT, and IoMT protocols through deep packet
inspection. For industrial control system (ICS) protocols specifically, we support
all the protocols mentioned in your question, including: Modbus (Modbus TCP,
Modbus RTU, Modbus ASCII)DNP3IEC 61850 (MMS - IEC61850,
GOOSE)OPC (OPC Classic/DCOM and OPC UA)Additional standard ICS/OT
protocols we support include: BACnet EtherNet/IP (CIP, PCCC)PROFINET
(RPC, RTC, RTA, DCP, PTCP)IEC 60870-5-101 and IEC 60870-5-104MMS
(ICCP TASE.2) EtherCAT Foundation Fieldbus HSEHARTMQTTCCLinkKNX/IPDLMS/COSEMSYNCHROPHASOR (IEEE C37.118)We also
support hundreds of proprietary OT/IoT protocols from vendors including
Siemens, Rockwell, ABB, Schneider Electric, Emerson, GE, Honeywell,
Yokogawa, Mitsubishi, and many others. Our protocol library is continuously
updated with monthly releases, and we can develop custom protocol parsers
for proprietary or uncommon protocols within days to weeks depending on
complexity. A complete, regularly updated list of all supported protocols is
available at:
https://docs.forescout.com/bundle/supported_protocols/page/supported_protoc
ols_and_queries_current.html
1.9 Can your solution parse and decode encrypted traffic? If so, how (SSL
inspection, key management, certificate requirements)?
No. Our solutions do not provide a facility to decrypt IT, IoT, IoMT, or OT device
communications. Encrypted traffic will be identified, but not decrypted and
would require the network infrastructure to provide a feed of decrypted traffic to
our platform where needed. However, we do support encryption for our own
communications and integrations. We leverage encryption wherever possible,
including: Native PKI capabilities allowing for SSL to be leveraged where 1.2
or higher for data in transit HTTPS-only for all cloud-based solutions
Configurable communications settings allowing organizations to select the
appropriate level of security Support for both API OAuth and TLS connectivityfor secure integrations We protect private keys via encryption and use industrystandard encryption protocols throughout our infrastructure.
1.10 What is the expected data volume per monitored device or network segment?
How much storage is required for baseline and ongoing monitoring?
Our storage requirements vary based on deployment configuration and
monitoring needs: Virtual Appliance Storage: Minimum hard drive storage: 300
GB (version 9.1.2) Recommended storage: 400 GB The difference between
minimum and recommended storage is specifically to allow extra space for
logging. Traffic Monitoring Bandwidth Capacity: Our appliances support various
traffic monitoring levels depending on configuration:• Up to 100 Mb/s (25
KPPS) for extra-small configurations• Up to 1 Gb/s (250 KPPS) for small
configurations• Up to 3 Gb/s (750 KPPS) for medium and large configurations•
Up to 9 Gb/s (2250 KPPS) with VMware PCI Passthrough Command Center
Memory Requirements: Memory requirements are based on the number of
monitoring sensors and network events per second:• Up to 10 Monitoring
Sensors: 64 GB (1200 network events/sec)• Up to 20 Monitoring Sensors: 128
GB (2400 network events/sec)• Up to 200 Monitoring Sensors: 256 GB (4800
network events/sec)Network events include authentication/encryption events,
file operations, name resolutions, potentially dangerous operations, and traffic
flow information.
Baseline Establishment
1.11 How do I establish a baseline of normal network behavior? Describe the stepby-step process.
We establish a baseline of normal network behavior through a structured,
automated process that combines passive observation with intelligent rule
creation: Learning Mode - Passive Observation: We passively observe network
flows via NetFlow/IPFIX or SPAN and compare them against existing
communication rules. During this learning period, the system monitors all
network traffic to understand typical communication patterns for specific
endpoints and assets. Automatic Rule Creation: When a flow does not match
any existing rule, the system automatically creates a new rule based on
observed attributes including source/destination IP, port, protocol, and
application. The "Merge-by" flag in each rule acts as a wildcard for fields that
may vary (such as dynamic ports or ephemeral IPs), ensuring only the most
relevant rule is updated. Rule Prioritization: When multiple rules match, the onewith the most specific criteria takes precedence, guaranteeing accurate
profiling even in complex environments. Baseline Completion: Once the
learning period is completed and a stable baseline is built, the system
transitions to detecting mode. Detecting Mode - Enforcement: The system
ignores the "Merge-by" wildcards and strictly enforces the defined
communication patterns. Any flow that falls outside these baseline rules
triggers an alert, indicating anomalous or potentially malicious traffic. Ongoing
Refinement: The baseline can evolve over time, and users can fully edit it to
blacklist or whitelist specific communications as needed. This approach
provides both detailed asset inventory and continuous assurance that devices
communicate only in expected ways, significantly enhancing the ability to
detect and respond to emerging threats or policy violations.
1.12 How long does the baseline learning period take? Can I shorten or extend this
period?
1.13 What happens during planned maintenance windows or configuration
changes? Do I need to re-baseline?
During planned maintenance windows, we follow a controlled approach
designed to minimize disruption to your operations. Updates and maintenance
packages are automatically notified to you but are not automatically deployed,
allowing you to schedule maintenance according to your own maintenance
windows. Regarding re-baselining: Once the initial learning period is
completed, our platform monitors for anomalies in traffic communications and
can generate alerts to be investigated, allowing the baseline to evolve over
time. You can fully edit the baseline, such as blacklisting or whitelisting specific
communications. The system continuously monitors for deviations from
baseline behavior and maintains an inspectable changelog for each network
device to support change management processes.
1.14 Can I manually define baseline behaviors or acceptable communications, or is
it purely automatic?
Yes. Forescout supports both automatic baselining and manual definition of
baseline behaviors and acceptable communications. The system is configured
to learn what normal or typical traffic is for specific endpoints and assets. Once
the learning period is completed, Forescout monitors for anomalies in traffic
communications and generates alerts for investigation, allowing the baseline to
evolve over time. Users can fully edit the baseline, including the ability to
blacklist or whitelist specific communications manually.
1.15 How does the baseline adapt over time to legitimate network changes? Is this
automatic or do I need to manually approve changes?The baseline adapts automatically over time to legitimate network changes.
Once the learning period is completed, we monitor for anomalies in traffic
communications and the baseline evolves automatically as new legitimate
patterns are observed. During the learning mode, our system passively
observes network flows and automatically creates new rules based on
observed attributes when traffic doesn't match existing rules. The "Merge-by"
flag in each rule acts as a wildcard for fields that may vary, such as dynamic
ports or ephemeral IPs, ensuring that only the most relevant rule is updated.
While the baseline evolution is automatic, you also have full control to manually
edit the baseline. Additionally, our OT product offers an inspectable changelog
for each network device to support change management processes, allowing
you to review and track how the baseline has evolved over time.
1.16 Can I import or export baselines between similar sites or systems?
Yes. Baselines must first be configured in BigFix before they can be imported to
the BigFix plugin for eyeExtend. To import a BigFix Baseline to the Forescout
Platform, navigate to Tools > Options in the Console, select HCL BigFix, then
select the Baselines tab and click the Add button. You can configure the
Forescout Baseline Name, Site (the specific site associated with the BigFix
server that contains the Baseline), and Name (the name of the baseline as it
appears in the BigFix server). Once configured, click OK and Apply to complete
the import.
Initial Configuration
1.17 What initial configuration is required before the solution can start monitoring?
(Network maps, asset lists, user accounts, policies, etc.)
Before the solution can start monitoring, the following initial configuration is
required: NTP server address used by your organization Internal mail relay IP
address to allow delivery of email alerts if SMTP traffic is not allowed from the
Appliance Forescout administrator's email address Monitor and response
interfaces assignments defined in the Data Center. The monitor interface tracks
traffic going through your network, and the response interface is used to protect
against malicious activity, carrying out Virtual Firewall blocking and HTTP
redirection During the Initial Setup Wizard, you will also configure: Time
settings Mail configuration User Directory integration (optional)Domain
Credentials (optional)Authentication Servers (optional)Internal Network
definition Enforcement Mode Channels Switch integration (optional)Policies -
including options to enable Primary Classification and Corporate/Guest control
policies Asset Inventory settings - selecting which network activities to include
in the Asset Inventory (such as operating systems running, processes running,
logged-in users, applications installed, etc.)The solution does not require preconfigured network maps or asset lists before monitoring begins. Forescout
automatically discovers, assesses, and continuously tracks all networkconnected assets upon deployment using both active and passive discovery
techniques.
1.18 How long does initial setup and configuration typically take? What skill level is
required?
Initial setup and configuration typically takes up to 60 minutes, depending on
the network. The deployment process includes multiple appliance reboots and
involves steps such as configuring network interfaces, setting up static IP
addresses, associating with appropriate switches, and installing licenses. The
context does not provide specific information about the skill level required for
setup and configuration.
1.19 Do you provide configuration templates or wizards for common OT/ICS
environments?
Yes. We provide an Initial Setup Wizard to help configure Forescout for OT/ICS
environments. The wizard is available in our Administration Guide and works
with our Operational Technology Module to streamline the configuration
process for operational technology deployments.
1.20 What integration is required with existing infrastructure (Active Directory, SIEM,
firewalls, switches)?
We provide comprehensive integration capabilities with existing infrastructure
components: Active Directory: We natively integrate with Active Directory and
LDAP for user authentication, device identification, SSO to the platform,
understanding logged-in user profiles, and operational workflows. We support
secure protocols including LDAPS and SAML 2.0 for single sign-on. Integration
with Active Directory enables enriched device profiles and policy checks
against domain attributes. SIEM: We integrate with major SIEM platforms
including Splunk, IBM QRadar, ArcSight, and Microsoft Sentinel. Our CEF
Plugin sends policy compliance and host information to SIEM systems using
the CEF messaging format. SIEM servers can trigger remediation actions by
sending alert messages to our platform, enabling bi-directional information
flows that share posture and device context and consume alerts to drive
enforcement. Firewalls: We integrate with leading firewall vendors including
Check Point, Cisco, Fortinet (FortiGate), Palo Alto Networks, and Juniper for
visibility, threat-aware policy enforcement, and adaptive segmentation. Our
eyeExtend NGFW module provides integration directly to FortiGate firewalls
either directly or via FortiManager to automatically tag devices dynamically to
configurable firewall access policies. We also integrate with Palo Alto
Panorama to retrieve and manage device inventories. Switches: We integrate
with 40+ network device manufacturers including Cisco Catalyst, Nexus, HP,Nortel, Juniper, Dell NOS, Aruba, Brocade, Huawei, Fortinet, and H3C
switches. Integration methods include SNMP and CLI access to poll switches
for connected device lists, receiving SNMP traps, monitoring 802.1x requests,
and NetFlow data. We support port-level control, VLAN assignments, and ACL
enforcement for network access control actions. For any integration that does
not exist today, our platform provides the capability to create custom built
integrations leveraging internal and external API data streams through our
REST API, Admin API, Web API, Data Exchange (DEX) Services, and Connect
Apps framework.
Section 2: Product Use and Operations
Air-Gapped and Isolated Environments
2.1 How do I update your solution in an air-gapped environment? Describe the
update process step-by-step.
In an air-gapped environment, our solution can be deployed and updated
without requiring internet connectivity. The update process involves the
following steps: Obtain the update file: Download or obtain the upgrade file
(FSP format) and save it to a location accessible to your air-gapped
environment. This file must be transferred into the air-gapped network through
your organization's approved secure file transfer process. Copy the file to the
appliance: Transfer the extracted upgrade file to the following location on the
appliance machine: /usr/src/fssetup.zipVerify file permissions: Ensure the file is
executable by running the appropriate command to set permissions. Prepare
for upgrade: Before performing the upgrade, review the Release Notes for
important information and back up High Availability device pairs if applicable.
The Enterprise Manager must be upgraded before upgrading appliances.
Execute the upgrade: From the Console, you can perform the upgrade using
one of three flexible deployment options: Upload Only – Upload the upgrade
file to devices without beginning the upgrade, allowing for preparation within
defined maintenance windows. Upload and Upgrade – Upload the file and
immediately begin the upgrade process. Upgrade – Upgrade from a previously
uploaded file. Monitor the upgrade: The upgrade process includes digital
signature verification of upgrade files and real-time status monitoring through
the Upgrade Status column. The copied file will populate the Upgrade Status
field after up to an hour from the time of copy. Complete the process: For High
Availability deployments, upgrades are performed on both nodes in the pair
with configurable options to continue upgrades even if one node cannot be
properly upgraded. Our platform is designed to be fully operational in airgapped environments, providing complete asset discovery, threat protection,
and traffic analysis without requiring internet connectivity.2.2 What files or packages need to be transferred for updates? What is the typical
size and frequency?
Updates are delivered for Base Modules, Content Modules, and eyeExtend
modules (Extended Modules), as well as security hotfixes and plugins. The
installation package for modules is in the form of a Forescout Platform plugin
(.fpi file). The Forescout platform automatically checks for available updates
once an hour by default. We follow a predictable quarterly release cycle for
major platform updates, with additional security hotfixes deployed as needed
throughout the year. Critical patches and security fixes are released based on
identified vulnerabilities and reported issues. IOC feeds, CVE updates, Device
Visibility extensions, and Threat Detection add-ons can be loaded at runtime
without interruption. Installation of the Forescout Infrastructure Update Pack
typically takes about 20 minutes but can last up to 120 minutes, depending on
your network environment, latency, and the size of your global deployment.
2.3 Can threat intelligence, signatures, or detection rules be updated independently
from the core software?
Yes. Forescout provides monthly updates to threat intelligence, signatures, and
detection rules that are delivered independently from the core software
platform. The Industrial Threat Library (ITL) is updated monthly and available to
all customers at no additional license cost. These update packages include the
latest signatures, indicators of compromise (IOCs), and device vulnerability
definitions. The threat detection engine leverages over 70 global threat
intelligence sources that are continuously updated and automatically integrated
into the detection process. New detection rules and models are seamlessly
delivered every few weeks without requiring operational support or causing
disruption to the platform. Additionally, we support custom content imports,
allowing you to supplement our intelligence with your own threat feeds and
detection rules. This includes support for YARA rules, custom threat intelligence
sources, blacklisted domains, IP addresses, file hashes, and custom detection
profiles using the SD Scripting engine with Lua scripting language.
2.4 If your solution uses cloud-based threat intelligence or machine learning
models, how does it function when completely isolated from the internet?
Our eyeInspect platform is specifically designed to function effectively in airgapped and offline environments. Each Sensor operates as an independent
processing unit that performs all data capture, deep packet inspection, device
discovery, and threat analysis locally within its assigned network segment—
without requiring internet connectivity. When completely isolated from the
internet, the Sensor continues to conduct full packet analysis locally to identify
devices, vulnerabilities, behavioral anomalies, and threats in real time.
Securely store results and events locally, including asset details, trafficobservations, vulnerability matches, and alerts for up to 30 days. Maintain
uninterrupted security and operational monitoring at the edge. This architecture
ensures that threat detection and visibility remain fully operational regardless of
internet connectivity, making it particularly well-suited for critical OT/ICS
environments that require air-gapped deployment. For our cloud-based
solutions that do leverage AI and machine learning (such as Forescout Cloud),
these features are optional and disabled by default, allowing organizations to
operate the core platform functionality without cloud-based AI capabilities when
needed.
2.5 Can your solution operate in a fully on-premises mode with no internet
connectivity required? What functionality is lost?
Yes. The Forescout Platform can be deployed in a fully on-premises mode
without internet connectivity and still provide full IoT/OT threat protection, asset
discovery, and traffic analysis. The solution can be deployed in an air-gapped
offline environment for complete OT/IoT asset monitoring and operational and
security risk management. When deployed on-premises without internet
connectivity, the primary functionality that is affected relates to license
validation. At least one Forescout device requires internet connection (or proxy
access) to authenticate licenses against the Forescout License server daily via
HTTPS port 443. Licenses that cannot be authenticated for one month are
revoked. However, this can be managed through proxy server configurations if
direct internet access is not available. Additionally, optional features that
require internet connectivity include participation in the Forescout Research
Program for sharing endpoint and system information and receiving product
updates. These are not required for core functionality. All core security, visibility,
monitoring, policy enforcement, and threat protection capabilities remain fully
operational in an air-gapped deployment with all databases maintained locally
on the platform.
Threat Detection Capabilities
2.6 Can your solution detect threats in on-premises-only mode without cloud
connectivity? What threats can and cannot be detected?
There is not enough information to answer the question.
2.7 How does your solution detect zero-day threats or unknown attacks in an
isolated environment?
We detect zero-day threats and unknown attacks through a multi-layered
approach that combines several advanced detection techniques: Behavioral
Analytics (UEBA): We use behavior-based analytics to detect significant
changes in behavior or anomalous activity. Standard profiles and behaviors are
built for users and hosts over time, and any activity that deviates from thesebaselines is flagged as suspicious. Anomaly Detection: Our detection engine
uses statistical methods including clustering, grouping, stack counting, baseline
and variation analysis, outlier detection, and logistic regression to identify
anomalous activity that may indicate unknown threats.AI and Machine
Learning: We employ context-aware AI and ML techniques such as
supervised/unsupervised learning and deep learning to detect malicious or
anomalous activity and predict attacks, including identifying process paths and
domain generation algorithms (DGAs).Threat Intelligence: We leverage threat
intelligence from Forescout Vedere Labs and over 70 sources of cyber
intelligence to identify emerging threats. Our mid-year threat reviews have
identified surging zero-day exploit activity, including a 46% increase targeting
edge and OT/IoT devices.ICS-Specific Detection: For industrial environments,
our advanced detection engine uses ICS-specific threat intelligence and MITRE
ATT&CK for ICS mappings to identify known and unknown threats, insecure
configurations, and anomalous behavior at scale. Our two-stage threat
detection engine applies these five detection techniques to automatically
generate high-fidelity, high-confidence alerts while filtering out false positives.
Once threats are detected, we can automatically quarantine or isolate affected
assets at the network level to contain potential spread.
2.8 What is the detection latency from when an anomaly occurs to when an alert is
generated?
When the Forescout eyeInspect platform detects a potential threat or abnormal
activity, it immediately generates an alert in near real time. These alerts are
made available directly within the Forescout Command Center console,
allowing operators to quickly review, investigate, and respond to emerging
issues. For integration with external systems such as SIEM platforms, alerts
are forwarded using the Common Event Format (CEF) over syslog. Query
intervals can be configured (for example, set to 5 minutes to query data
received in the last 5 minutes), with alerts generated when specified conditions
are met.
2.9 How do you handle false positives? What tools exist for tuning detection
sensitivity?
We handle false positives through Risk Exception Rules, which allow you to
accurately classify false positives or indicate when risks are mitigated by
existing compensating controls. This feature helps optimize risk scores to
reflect the actual state of your environment. For tuning detection sensitivity, we
provide configurable sensitivity levels: Basic: Relaxed level of sensitivity that
disables detection options most likely to cause false positives. Normal: Default
sensitivity that enables all detection options with a reasonable level of
sensitivity. Additionally, detection confidence levels and detection intervals can
be modified using fstool commands through the CLI, allowing you to fine-tunedetection parameters at the appliance level or across all devices in your
deployment.
2.10 Can your solution detect insider threats or authorized users performing
unauthorized actions?
Yes. We utilize controls to monitor the activity of authorized users and detect
unauthorized access or use of, or tampering with, information by such users.
We can detect both known and unknown attack patterns through behaviorbased analytics that identify significant changes to behavior or anomalous
activity. Standard profiles and behaviors are built for users and hosts across
time, and any activity that is anomalous to these standard baselines is
triggered as suspicious. Our platform continuously monitors for unauthorized
access and suspicious activity in real time, tracking configuration and behavior
changes to detect anomalies that may indicate risk of compromise. We provide
continuous monitoring and proactive investigation support for high-risk activities
and indicators of compromise (IOCs). Our advanced detection capabilities
identify vulnerabilities, insecure configurations, and anomalous behavior at
scale. When unauthorized actions are detected, we can automatically block or
mitigate threats through governance and enforcement actions that can be
initiated either manually or automatically. For example, if we detect an indicator
of compromise on an endpoint, the system can automatically isolate the
endpoint from the general network.
2.11 What specific attack techniques can your solution detect? (Lateral movement,
privilege escalation, data exfiltration, malware, ransomware, etc.)
We can detect a comprehensive range of attack techniques, including: Malware
and ransomware: Our platform includes over 1,500 built-in correlation rules to
detect abnormal application behavior and malicious threats. We use patented
Active Response technology that accurately pinpoints and halts threats at the
earliest stages of the infection process, effectively mitigating human attackers,
worms, and other self-propagating malware. We maintain anti-virus and
malware controls with signatures being updated as available. Zero-day
exploits: We provide threat detection capabilities for zero-day attacks using
combined elements of Threat Detection Response, REM, and on-premises
awareness. Once detected, affected assets can be controlled at network level
to reduce the potential spread of infection. Data exfiltration: We have a formal
Data Loss Prevention (DLP) program in place for preventing and detecting
unauthorized data exfiltration, with continuous monitoring and threat detection
across our network. Network-based attacks: We continuously track and control
four common categories of threats including malicious hosts (harmful network
activity such as worm infections or malware propagation attempts), ARP
spoofing, impersonation attempts, and dual-homed connections. We implement
defense-in-depth techniques including deep packet analysis for detection andresponse to network-based attacks associated with anomalous ingress or
egress traffic patterns. Behavioral anomalies and insider threats: We use
behavior-based analytics (UEBA) to detect significant changes to behavior or
anomalous activity. Standard profiles and behaviors are built for users and
hosts across time, and any activity that is anomalous to these baselines is
triggered as suspicious. This includes detecting compromised devices and
insider threats. Our detection capabilities leverage signature-based, behavioralbased, and anomaly-based techniques across over 1,500 different threat types,
using statistical analysis, machine learning algorithms, and threat intelligence
from more than 70 sources of cyber intelligence.
Day-to-Day Operations
2.12 What does daily operation look like? How much time does an engineer need to
spend monitoring and responding to alerts?
Daily operations with Forescout are designed to minimize the time engineers
spend on monitoring and responding to alerts. We provide 24/7 continuous
monitoring of your environment, with our analysts actively monitoring
detections around the clock and triaging suspicious entities. Our security
operations center (SOC) teams have "eyes on your glass" 24/7, significantly
reducing the alert burden on your internal teams. We’ve engineered our
platform to dramatically reduce alert noise. While a typical SOC receives an
estimated 11,000 alerts per day (or 450 alerts per hour)—most of them low
fidelity false positives—our XDR approach reduces this to approximately one
SOC-actionable detection per hour that warrants human investigation. This
means your engineers can focus on genuine threats rather than processing
signal noise. For day-to-day platform management, we typically recommend
one full-time engineer per 500,000 endpoints under management. For most
deployments, this translates to approximately 50% contention against full-time
employment for a resident engineer to handle typical incident response and
identify potential issues across your environment. Our policy-based process
flows enable automated incident prioritization, directing different priority issues
to the most appropriate queue or workflow. Low priority issues may only require
an email or syslog message, medium priority issues trigger automated incident
ticketing, and high priority issues initiate workflows and endpoint isolation—
reducing manual intervention requirements.
2.13 How are alerts presented to operators? (Dashboard, email, SYSLOG, SNMP
traps, API integration)
Alerts are presented to operators through multiple channels including
dashboards, email, SYSLOG, SNMP traps, and API integration. The platform
provides configurable alert channels such as ITSM integration, email
notifications, dashboards, reports, and API access. SNMP traps can be sent forhigh-level platform alerts and selected events. Additionally, syslog-level
information can be forwarded to the collector of your choice for integration with
external systems and SIEMs.
2.14 What is the typical alert volume in a steady-state OT environment? How many
alerts per day should I expect?
In a steady-state OT environment, alert volume is typically low. Even in a
100,000-endpoint environment, you can expect no more than 200 detections
per 24 hours under normal conditions. Large deviations from this baseline are
likely indicators of a misconfiguration or an attack, such as a DDoS attack. Our
platform uses behavioral analysis to establish baseline network activity for OT
environments, learning what normal traffic patterns are for specific endpoints
and assets. Once the learning period is completed, the system monitors for
anomalies in traffic communications and generates alerts for investigation,
allowing the baseline to evolve over time.
2.15 How do I investigate an alert? Walk through the workflow from alert notification
to resolution.
When Forescout eyeInspect detects a potential threat or abnormal activity, it
immediately generates an alert in near real time. Here's the workflow from alert
notification to resolution: Alert Notification: Alerts are made available directly
within the Forescout Command Center console. They can also be forwarded to
external systems such as SIEM platforms using Common Event Format (CEF)
over syslog for broader incident response workflows. Alert Classification and
Prioritization: Each alert contains key information including a unique identifier,
alert category, severity level, timestamp, sensor origin, monitored network
segment, and event type IDs. Alerts are grouped into five primary categories
(Security, Operational, Anomalies, Networking, and Others) and assigned
severity levels ranging from Info to Critical to help operators prioritize
responses. Security Monitoring and Triage: Our analysts actively monitor all
detections around the clock and triage suspicious entities following our SOC
incident handling workflow. During triage, analysts work to confirm whether
alerts are benign true positives or false positives. If an alert cannot be
confirmed as either during triage, a security incident case is created to continue
the threat investigation process. Threat Investigation: We investigate security
incident cases to validate whether a suspicious entity is a confirmed threat and
identify its impact according to Severity 1 to 5 definitions. During investigation,
we document observations including attacker attributes, root cause, attack
vector, attack campaign, infected entities, malware capabilities and behavior,
and indicators of compromise (IOCs) as analysis in the security incident case.
When a security incident is not fully discovered or has insufficient information,
we recommend further investigation steps and change the case status to
"Waiting on Customer”. Alert Case Management: Operators can create AlertCases to group related alerts together, which helps focus on new threats while
keeping track of problems already being analyzed. The system can
automatically assign new occurrences of similar alerts to existing cases.
Resolution: Once a security incident is confirmed, we assign an impact level
and escalate it according to the service level agreement, notifying you via your
preferred escalation procedure. Based on the nature of the security incident,
we provide containment and remediation guidance to stop and/or recover from
an attack.
2.16 Can multiple operators work on the same investigation? Is there collaboration
or case management functionality?
Yes. Multiple operators can work on the same investigation through our Case
Management functionality, which provides workflow capabilities, seamless
communication and collaboration during detection handling and incident
management. Our Workbench feature enables security teams to track and
manage risk-related cases with integrated collaboration tools. The Case
Logbook allows team members to add comments and recommendations,
review activity logs, and maintain smooth transitions between shifts. All case
activities, actions, and updates are preserved in a comprehensive case history
for accountability and learning. The Case Management system supports clear
investigation and resolution workflows with dedicated sections for root cause
analysis, investigation status, and recommendations. Teams can attach critical
files such as logs and malware samples as evidence, ensuring everyone has
the necessary context to resolve incidents efficiently. Case assignment and
progress tracking enhance team accountability and overall performance. We
also integrate with third-party case management systems including
ServiceNow, Jira, RSA Archer, TheHive, and Palo Alto XSOAR, enabling
bidirectional synchronization of case statuses and comments to streamline
workflows across platforms.
Maintenance and Updates
2.17 How often do I need to update the software? What is the release cadence for
patches, features, and signatures?
We follow a predictable quarterly release cycle for major platform updates, with
additional security hotfixes deployed as needed throughout the year. Critical
patches and security fixes are released based on identified vulnerabilities and
reported issues, ensuring timely protection. In addition to platform releases,
IOC feeds, CVE updates, Device Visibility extensions, and Threat Detection
add-ons can be loaded at runtime without interruption. The platform
automatically checks for available updates once an hour by default, and we
notify you through newsletters when upgrades or patches become available.
We also release multiple Forescout Infrastructure Update Packs (FIUP) eachyear to address security patches and upgrading of security-related libraries and
utilities, including Linux package updates. Cloud updates and enhancements
are delivered as needed, transparently, and without downtime, ensuring you
always benefit from the latest security capabilities and protections.
2.18 What is the update process? Can updates be scheduled during maintenance
windows? How long does an update take?
We provide flexible update deployment options that allow you to schedule
updates during your maintenance windows. Updates are not automatically
deployed—the platform automatically checks for available updates and notifies
you when they are ready, but deployment requires deliberate action, allowing
you to patch according to your own maintenance schedule. The update
process offers three deployment options: Upload Only – Upload the upgrade
file to devices without beginning the upgrade, allowing for preparation within
defined maintenance windows Upload and Upgrade – Upload the file and
immediately begin the upgrade process Upgrade – Upgrade from a previously
uploaded file. Update duration depends on the type of update: Runtime
updates: IOC feeds, CVE updates, Device Visibility extensions, and Threat
Detection add-ons can be loaded at runtime without interruption. Module and
plugin upgrades: Support online maintenance with minimal or no downtime.
Infrastructure Update Packs: Result in a single service restart. A typical
installation takes about 20 minutes but can last up to 120 minutes depending
on your network environment, latency, and the size of your global deployment.
Core OS and version upgrades: May result in a brief period of downtime, which
can be minimized through thorough planning. Updates are engineered to be
applied with minimal or no downtime, and we work closely with you to plan
upgrades thoroughly and minimize any service interruption.
2.19 Have updates ever caused monitoring gaps or outages? What risks exist
during the update process?
Updates are engineered to be applied with minimal or no downtime. IOC feeds,
CVE updates, Device Visibility extensions, and Threat Detection add-ons can
be loaded at runtime without interruption, allowing you to maintain protection
and detection capabilities without impacting production. Cloud updates and
enhancements are delivered transparently and without downtime. Our platform
includes built-in resilience features to minimize risks during updates. Each
remote appliance can operate autonomously if the manager appliance is
temporarily unavailable during an update—the appliances retain policy and
configuration information locally. When connectivity is restored, data
synchronizes automatically without administrative intervention. For High
Availability deployments, upgrades are performed on both nodes in the pair
with configurable options to continue upgrades even if one node cannot be
properly upgraded. We also support staging and validation of updates in preproduction environments prior to deployment, allowing you to test updates
before production rollout to further reduce risk.
2.20 How do I back up the configuration and monitoring data? What is the recovery
process if the system fails?
We support comprehensive backup and recovery capabilities for configuration
and monitoring data through our backup and restore procedures. Backup
Process: Configuration and monitoring data can be backed up through
scheduled automatic backups or manual one-time backups. We support
transferring backup files to a remote server via FTP, SFTP, or SCP protocols.
System backups save all device and console settings, including configuration,
license information, operating system configuration, plugins/modules, IP
addresses, email settings, internal network parameters, NAC policy definitions,
and report schedules. All backup files are encrypted using AES-256 to protect
sensitive data. Once configured, you can schedule automatic backups by
enabling system backup and defining the backup schedule, frequency, and
retention limits. Recovery Process: If the system fails due to hard drive failure
or data loss, you can restore the backed-up settings to the device. The restore
process requires the encryption password that was configured during backup
setup. You must restore the same version that was backed up—version
compatibility is required for successful restoration. For Enterprise Manager
failures resulting from major incidents (such as natural disasters), a remote
recovery feature is available that provides comprehensive remote recovery
capabilities. Backup files are saved in encrypted format (.fsb) and can be
retrieved from the configured backup server for restoration.
2.21 What ongoing maintenance is required? (Database cleanup, storage
management, health checks, etc.)
Our platform requires several types of ongoing maintenance to ensure optimal
performance and security: Database Maintenance: We recommend checking
database sizes using source log/eval_stats and performing database cleanup
as needed. For large database files, truncation procedures are available
through our knowledge base article "How to Truncate a large Database File."
Our platform maintains a real-time policy-driven database with a default
retention of approximately 3 days before records are purged to maintain a
current view, though this can be modified based on available resources.
Storage Management: Regular disk space monitoring and cleanup is essential.
Common sources of disk usage include module rollback files, logs, and
database storage. We provide knowledge base articles with cleanup guidance,
including "How to determine files that can be removed from appliance to free
up disk space" and "Upgrade cannot be completed due to full disk.” Health
Checks and Monitoring: We provide continuous monitoring capabilities through
our eyeManager appliances, which automatically monitor and baselineperformance and service status of each appliance. For High Availability
deployments, we recommend checking HA integrity and failing HA pairs back
and forth to confirm both nodes come online and communicate properly.
Additional health checks include verifying NTP time sources and time zones,
checking appliance uptime (reboots needed if uptime exceeds 180 days), and
monitoring service health for telemetry ingestion. Updates and Patches: We
follow a predictable quarterly release cycle for major platform updates, with
additional security hotfixes deployed as needed. The platform automatically
checks for available updates once an hour by default. Updates are not
automatically deployed, allowing you to schedule maintenance according to
your own maintenance windows to minimize disruption. IOC feeds, CVE
updates, Device Visibility extensions, and Threat Detection add-ons can be
loaded at runtime without interruption.
Tuning and Optimization
2.22 How often does your solution require tuning to maintain effective detection?
What triggers the need for tuning?
Our solution does not require regular tuning to maintain effective detection. We
currently do not offer a solution that requires training, tuning, or calibration for
core detection functionality. For our OT anomaly detection capabilities, once
the initial learning period is completed, the system monitors for anomalies in
traffic communications and can generate alerts to be investigated, allowing the
baseline to evolve over time. Users can fully edit the baseline, such as
blacklisting or whitelisting specific communications, but this is optional rather
than required for maintaining detection effectiveness. For advanced use cases,
tuning options are available for Remote Inspection processes to optimize
Appliance resource usage. This customization would be triggered if Appliance
performance is impacted, in which case these values can be reduced.
However, automatic tuning is available by default, where the maximum number
of concurrent processes is determined dynamically as memory usage changes.
2.23 What is involved in the tuning process? Can non-expert operators perform
tuning or does it require vendor support?
The Forescout platform offers both automatic and manual tuning options for
Remote Inspection processes, and non-expert operators can perform tuning
using the automatic option. Automatic Tuning: Operators can enable automatic
tuning by selecting "Automatic Tuning for HPS Inspection Engine Processes."
When enabled, the maximum number of concurrent Remote Inspection and
SecureConnector processes is determined dynamically as memory usage
changes on each Appliance. This option does not require advanced expertise.
Manual Tuning: For advanced use only, operators can customize tuning by
clearing the automatic tuning checkbox and manually setting the maximumnumber of concurrent Remote Inspection processes. This approach requires
careful configuration, as setting higher values allows more concurrent endpoint
connections but consumes more Appliance resources. If Appliance
performance is impacted, these values should be reduced. The platform is
designed to allow non-expert operators to use automatic tuning, while manual
tuning is reserved for advanced users who understand the performance
implications.
2.24 How do I whitelist legitimate communications that are flagged as anomalous?
You can whitelist legitimate communications flagged as anomalous by defining
Legitimate Traffic rules. Once these rules are defined, endpoints that perform
Legitimate Traffic are ignored and are not counted in the probe count when
attempting to probe defined services or hosts. Several options are available for
setting Legitimate Traffic rules: Define legitimate known scanning applications
(e.g., Exchange IM or Lotus) Define servers that have been removed but are
still probed by network users. Define specific services and endpoints at which
scanning is allowed. Define email servers and sources that should be allowed
to send email traffic. Use the Legitimate Scan Tuning wizard to automatically
locate and allow legitimate scanning activity generated by known scanning
applications or directed at unused servers. Create rules for detected endpoints.
Import or export Legitimate Traffic rules. Additionally, you can manually ignore a
source for a specified time period. When a source is ignored, all
communication from it is allowed at any port. However, the manual ignore
feature is limited to a certain time period, while Legitimate Traffic rules remain
enabled until you disable them. Legitimate Traffic rules can be centrally
managed via the Enterprise Manager for all connected Appliances, ensuring
consistency across your enterprise.
2.25 Can tuning be exported from one system and applied to similar systems to
reduce effort?
Section 3: Compliance and Reporting
3.1 What reports does your solution generate for CIP-015 compliance? Can you
provide examples?
We provide compliance-oriented reports and dashboards out-of-the-box that
map asset and security data to key frameworks and regulations, including
NERC CIP for power utilities. Our solution can show which assets fall under
specific regulations like CIP-015 and their security control status. Our Reports
Plugin generates reports with real-time and trend information about policies,
host compliance status, vulnerabilities, device details, and assets. Specificreport types that support compliance include: Compliance Status Report:
Displays the overall distribution of compliant and non-compliant endpoints
through pie charts and bar charts, with detailed tables listing host information
such as MAC and IP addresses, Domain and NetBIOS names, and connected
switch information. Policy Compliance Details Report: Provides detailed
compliance information for endpoints inspected by compliance policies. Policy
Details Report: Shows the number of non-compliant endpoints for each
compliance policy, helping you quickly pinpoint compliance issues. Reports can
be exported in multiple formats including PDF, CSV, and DOCX for compliance
audits or offline analysis. You can generate and view reports immediately, save
them for future use, or schedule automatic report generation to ensure
consistent compliance reporting.
3.2 How do I document the risk-based rationale for selecting which network
segments to monitor (R1.1 requirement)?
3.3 How do I prove data retention for anomalous events (R2 requirement)? What
reports or logs demonstrate this?
To prove data retention for anomalous events, you can reference our audit
logging capabilities and retention policies, which are attested to in our SOC 2
Type II report available at trust.forescout.com. Available Reports and Logs:
Audit Logs: Administrators can track and filter user actions performed within the
Console through our audit logging and activity trails. For on-premise
deployments, audit logs are retained for greater than 3 months and stored on
each appliance. For our SaaS platform (TDR), audit logs are retained for 1 year
and safely stored in Azure Cloud Provider Services. Anomaly Detection Logs:
Once the learning period is completed, we monitor for anomalies in traffic
communications and generate alerts to be investigated. Our platform maintains
an inspectable changelog for each network device to support change
management processes. Malicious Activity Records: Administrators can
optionally enable a FIFO buffer of intercepted malicious messages for threat
tracking and review, allowing you to retain data related to malicious activity. For
extended log retention beyond the standard periods, we recommend
integrating with your SIEM solution. Data retention periods can be configured
through endpoint lifecycle timeout settings in the Console.
3.4 How do I prove data protection from unauthorized modification or deletion (R3
requirement)?
3.5 Does your solution maintain audit logs of who accessed monitoring data, when,
and what they did?Yes. We maintain comprehensive audit logs of who accessed monitoring data,
when, and what they did. Our audit logging captures: User identification: The
username of the person who performed the operation Timestamp: The date
and time when the operation was made. Access details: The IP address of the
machine from which the operation was carried out. Actions performed:
Operations such as add, delete, and edit activities related to Console
configurations, policies, user passwords, plugins and modules. Session
tracking: A unique session ID that identifies the user session associated with
each reported event. Operation status: Whether the operation succeeded or
failed. Every user action within the console—such as logins, configuration
changes, policy modifications, or manual enforcement actions—is logged with
timestamp, username, and details of the activity. These audit trail reports can
be viewed for specified time periods and exported to external files in TXT or
XLS format for audit purposes.
3.6 Can I generate reports showing the baseline establishment process and how it
evolved?
Yes. We provide comprehensive reporting capabilities that support tracking
baseline establishment and evolution. Our platform is configured to learn what
normal or typical traffic is for specific endpoints and assets, establishing
baseline network activity through behavioral analysis. The Reports Portal
enables you to generate real-time and trend information about policies,
vulnerabilities, and network inventory, which can be used to understand longterm network compliance progress and trends. You can create reports and view
them immediately, save reports, or generate schedules to ensure that network
activity and detections are automatically and consistently reported. Reports can
be viewed and printed as either PDF or CSV files. Additionally, device
configuration rules track every variation to a device's configuration over a 90-
day timeline to identify anomalies of configuration drift, allowing you to monitor
how baselines evolve over time.
3.7 What evidence does your solution provide for NERC audits? Can reports be
exported in PDF or other auditor-friendly formats?
Yes. We provide compliance-oriented reports and dashboards out-of-the-box
that map asset and security data to key frameworks and regulations, including
NERC CIP for power utilities. These reports can show which assets fall under
specific regulations and their security control status. Reports can be exported
in multiple auditor-friendly formats, including: PDF (viewable in Adobe Acrobat)
CSV (viewable in spreadsheet applications such as Microsoft Excel) DOCX for
compliance or offline analysis. Our solution provides comprehensive auditing
capabilities for NERC compliance, including: Policy Log: Review each
endpoint's evaluation history against defined compliance policies, with details
on when and why devices passed or failed specific checks. These logs can beexported for offline analysis or reporting. Compliance Tracking: Real-time lists
of compliant and non-compliant devices can be filtered by various attributes
and exported directly to CSV for investigation or archiving. Multi-Site Visibility:
Our central SaaS console (eyeScope) provides unified, multi-site views of
asset compliance status, allowing you to filter assets by compliance status and
export filtered lists for centralized reporting or remediation tracking. All
compliance and audit information can also be sent to SIEM systems for
indefinite storage and additional analysis.
Section 4: Expanded Scope - EACMS, PACS, SCI
Note: CIP-015-2 will extend monitoring requirements beyond the ESP to include
EACMS, PACS, and SCI. Expected compliance around 2029-2030.
4.1 Can your solution monitor authentication servers (Active Directory, RADIUS,
TACACS+) that sit outside the ESP?
Yes. We support integration with Active Directory, RADIUS, and TACACS+
authentication servers. These servers can be configured as User Directory
servers within our platform, allowing us to query them to validate authentication
and obtain user details at detected endpoints. We support multiple
authentication server types simultaneously—for example, using Microsoft
Active Directory for retrieving user details while using a RADIUS server for
verifying authentication. Authentication servers can be defined by entering the
remote address (IP address, FQDN, or IPv6 address), port, and configuring
TLS encryption for secure communication.
4.2 Can your solution monitor VPN gateways and remote access infrastructure?
What visibility do you have into VPN sessions?
Yes. We monitor VPN gateways and remote access infrastructure through
native integration with major VPN concentrators including Cisco
ASA/AnyConnect, Palo Alto GlobalProtect, and Fortinet. VPN Session Visibility:
Real-Time Session Detection: We receive VPN authentication events via
Syslog, RADIUS, or vendor APIs the moment a user establishes a tunnel. This
includes user identity, endpoint IP/MAC address (when available), and tunnel
endpoint information. Continuous Monitoring: VPN-connected devices undergo
the same continuous policy checks as on-premises devices, including agent
verification (AV, EDR, MDM status), patch validation, operating system
versions, and custom compliance rules such as disk encryption status. Session
Tracking: We track VPN users and can disconnect them from the VPN and
prevent reconnection by communicating with VPN devices and authentication
servers. Unified Visibility: We provide a single pane of glass to monitor all
connected devices—wired, wireless, and VPN—ensuring consistentclassification and posture checks across the enterprise. Enforcement
Capabilities: When a VPN endpoint fails to meet security requirements, we can
automatically terminate the VPN session through direct integration with the
VPN concentrator, quarantine the device via firewall or security-group
adjustment, or apply other containment actions. When the endpoint becomes
compliant, we restore full network privileges and log the transition for audit
purposes.
4.3 Can your solution monitor jump hosts or bastion hosts? Can you track who
connects and what they access?
Yes. We continuously monitor network devices and assess their security
posture in real time. Our solution provides comprehensive visibility into all
devices connected to a network and can identify any new devices joining the
network. We track changes to network endpoints and monitor for new devices,
retrieving host properties and detailed information about each host and their
communication patterns. Our monitoring capabilities include tracking open
ports, services running, processes running, logged-in users, and applications
installed on devices. We can detect and monitor external devices connected to
the network and provide visibility into who is accessing systems through our
continuous monitoring and policy enforcement capabilities.
4.4 Can your solution monitor physical access control systems (badge readers,
door controllers)? What integration methods are supported?
We can discover, classify, and continuously monitor network-connected
physical access control systems such as badge readers and door controllers.
However, we do not natively understand access to buildings, rooms, areas, or
other physical access events. If the required data is retrievable from a networkconnected endpoint, it may be possible to leverage that data for policy-based
processing. Integration Methods: While we do not have native integrations with
physical security systems, our platform is extremely extensible and can issue
commands and scripts for endpoints over common protocols. Integration with
physical access control systems is possible through custom integrations and
scripting capabilities. Our platform integrates directly with 30+ networking
vendors using multiple protocols including SNMP, SSH, Telnet, API, and Flow
(Netflow, JFlow, and IPFix). These same integration capabilities can be
leveraged to connect with physical access control systems that expose
network-accessible interfaces.
4.5 Can you correlate cyber events with physical access events? For example, can
you alert if someone swipes in and immediately establishes a suspicious
network connection?4.6 Can your solution monitor virtualized infrastructure (hypervisors, virtual
switches, VM-to-VM traffic)?
Yes. We can monitor virtualized infrastructure through multiple capabilities:
Hypervisor Integration: We have built-in modules for VMware vSphere and
VMware NSX, with connect modules for other Type 1 and Type 2 hypervisors
such as Nutanix and Proxmox. These integrations allow us to discover VMs
and retrieve properties including hostname, port groups, NSX/NSX-T tags, OS,
memory, IP address, MAC address, interfaces, CPU, and VMware Tools status.
Virtual Switch Monitoring: We support monitoring traffic through virtual
switches. Our platform can be configured with monitor interfaces that track
network traffic, including traffic mirrored from virtual switches using SPAN ports
or port groups handling mirrored traffic.VM-to-VM Traffic: We extend discovery
beyond SPAN/TAP through API integrations with firewalls, cloud controllers,
and SD-WAN solutions, enabling visibility into east-west traffic flows. This
allows monitoring of VM-to-VM, container, and cloud-native workloads.
Additionally, to monitor internal traffic between guest virtual machines, the
mirroring mode can be set to Source on each guest virtual machine. Policy
Enforcement: Policy enforcement via SmartConnect is fully supported with
control actions such as changing port groups, shutting down guests, and
NSX/NSX-T policy and group tagging as triggered policy control actions.
4.7 On shared networks with both CIP and non-CIP assets, can you filter
monitoring to only CIP-relevant communications?
Yes. Forescout provides flexible filtering capabilities that allow you to monitor
only CIP-relevant communications on shared networks. The platform enables
you to create policies that stipulate rules by which communication occurs,
specifying which devices can talk to which devices and over which port/protocol
combination. You can leverage the Asset Inventory to filter monitoring based on
multiple criteria, including: Classification and device attributes. Device role and
operational function. Assigned criticality level. Purdue Model placement (Levels
0–5) Protocols in use. Open ports and network communication patterns. This
allows you to create customized lists and filters that focus monitoring on CIP
assets specifically, while excluding non-CIP communications from your view.
The platform automatically and dynamically populates a network
communication map across IT, IoT, and OT environments, and you can apply
filters to display only the communications relevant to your CIP assets.
4.8 How do you identify which EACMS/PACS communications are in-scope vs. outof-scope? What configuration or tagging is required?4.9 If I deploy your solution for the expanded scope, what additional hardware,
storage, or licensing is required?
For expanded scope deployments, licensing requirements scale based on the
number of additional devices (endpoints) you need to monitor. Our licensing is
sold in increments of 1,000 endpoints and can be adjusted to accommodate
your expanded deployment. When expanding your deployment, you will need
to update your license file to increase endpoint capacity. This can be done by
updating the existing license file through the Forescout Customer Portal to add
additional capacity for the increased number of devices. The license capacity
must cover at least the total number of devices detected across your
deployment, and you can request additional capacity to support future growth.
No additional hardware is required for licensing expansion—the solution
operates on your existing Forescout Platform infrastructure. Storage
requirements scale with the number of monitored endpoints, but specific
storage specifications would depend on your deployment architecture and the
number of devices being added. For eyeExtend modules (integrations with
third-party systems), each module requires its own license with an associated
endpoint capacity. If your expanded scope includes additional integrations, you
would need to obtain licenses for those specific eyeExtend modules. The
capacity of each eyeExtend license varies by module but does not exceed the
capacity of your Forescout eyeSight license.
Section 5: Support and Training
5.1 What training do you provide? How long is the training and what format (onsite, virtual, self-paced)?
We provide comprehensive training in multiple formats to meet different
learning needs and preferences. Our training options include: Instructor-led
training: Available both virtually and on-site, delivered by our accredited
professional trainers. Self-paced learning: Available through the Forescout
Academy, offering courses from beginner to advanced/expert levels with
recognized accreditation through a rigorous examination process. Our
certification path includes three levels: Forescout Certified Associate (FSCA):
3-day instructor-led course (in-person, virtual, or on-site) followed by a 120-
minute online written exam. Forescout Certified Professional (FSCP): 4-day
instructor-led course (in-person, virtual, or on-site) followed by a 120-minute
online written exam. Forescout Certified Expert (FSCE): FSCA e-learningprerequisite plus a 5-day boot camp (25% lectures, 75% labs) followed by an 8-
hour proctored hands-on exam. We also offer specialized courses for OT/ICS
deployments and other solution modules. For group training, the optimal
number of participants is 12. Additional informal training resources include
regular webinars, events, and content available through our YouTube channel.
5.2 What level of expertise is needed to operate your solution effectively? (Network
security basics, ICS/OT knowledge, vendor-specific training?)
We offer comprehensive training programs designed for various skill levels and
roles. Our formal training includes: Forescout Certified Associate: OT/ICS – A
foundational course covering the practical skills of configuring and maintaining
the platform for OT/ICS deployments. Forescout Certified Expert: OT/ICS – An
expert-level course covering the necessary skills to architect, install, and
configure the Command Center and associated sensors for OT/ICS
deployments. These courses are offered as multi-day instructor-led sessions,
available both remotely/virtually and on-site, delivered by accredited
professional trainers. We also provide self-paced learning through the
Forescout Academy Portal, accessible to customers with a valid support
contract. Our onboarding process includes support from a Customer Success
Manager, Solutions Architect, and Professional Service Engineer who provide
deployment and configuration services specific to OT environments. We tune
alert rules, create custom rules, and work directly with SOC/NOC and
operational staff through working sessions (onsite or remote) to ensure optimal
detection coverage based on our experience supporting global operational
customers. While network security basics and general IT knowledge are
helpful, our training is specifically designed to build the OT/ICS expertise
needed to operate the solution effectively in industrial environments. The
training covers both foundational and advanced topics, with recognized
accreditation available through a rigorous examination process.
5.3 What ongoing support is included? (24/7 hotline, email support, on-site visits,
remote assistance?)
We include comprehensive ongoing support with our Premium Support
Services, which is available 24/7, 365 days a year. This includes:24/7 Technical
Support: Technical support assistance available around the clock through our
global support hubs in Cork (Ireland), Pune (India), and Plano (United
States)Remote Assistance: Support provided through multiple remote
communication channels, including our Customer Support Portal at
https://support.forescout.com/ and phone support at 1-866-377-8773 (U.S.) or
+1-708-237-6591 (International)Email Support: Available through our Customer
Support Portal, Software Upgrades, Fixes and Workarounds, Annual Health
Check, Upgrade Planning and Assistance, Reactive Configuration and Policy
Tuning Assistance: Up to 48 hours annually, Proactive Support: Includingreview of your current architecture, enablement of device visibility and control
policies, or implementation planning (up to 24 hours annually)Hardware
Replacements: For defective products, delivered to site within 48 hours of fault
diagnosis. We also offer Enhanced Support Services that include a dedicated
Customer Success Manager for critical incident management, advisory
support, and technical account management to support monitoring, tuning, and
administration of our products. Gold and Diamond Support Services are
available as optional add-ons to Premium Support Services.
5.4 What is your typical response time for support tickets? Do you offer premium
support options?
Our typical response times for support tickets vary by severity level: Severity 1
(Critical): Less than 1 hour, Severity 2 (High): Less than 3 hours, Severity 3
(Medium): Less than 8 hours, Severity 4 (Low): Next Business Day. Yes, we
offer premium support options. Our Premium Support Services is available
24/7, 365 days a year. Gold and Diamond Support Services are available as
add-ons to Premium Support Services. Support cases can be opened via our
Customer Support Portal at https://support.forescout.com/ or by phone at 1-
866-377-8773 (U.S.) or +1-708-237-6591 (International).
5.5 Do you provide professional services for initial deployment, configuration, and
tuning? What does that cost?
Yes. We provide comprehensive professional services for initial deployment,
configuration, and tuning through our Professional Services team, which
includes System Architects, Professional Service Engineers, and Project
Managers. Our deployment services include: Onboarding: A comprehensive
package that jumpstarts implementation, expedites endpoint discovery across
the network, maximizes time to value, and validates outcomes via reports and
dashboards. Configuration and Tuning: We tune alert rules for you, constantly
add new ones, and help create custom rules on your behalf to ensure the best
possible detection coverage based on our experience supporting global
operational customers. Architecture and Design Support: Our experts help you
make informed decisions about your architecture and design, implement
baseline policies and out-of-the-box dashboards, and plan for future goals and
use cases. Hypercare Support: Following deployment, our Professional
Services team provides enhanced support during the hypercare period to
eliminate any concerns regarding loss of service. We also offer Adoption
services for ongoing optimization, which help maximize use case adoption and
maturity through continuous engagement, and provide advice and hands-on
technical support. Regarding costs, we would need to work with a partner to
provide specific pricing estimates for these professional services.
5.6 Is there a user community, knowledge base, or documentation portal available?Yes. We provide comprehensive resources including a user community,
knowledge base, and documentation portal. The Forescout Documentation
Portal (https://docs.forescout.com/) is an intelligent content delivery platform
that provides technical content in one centralized location. The portal includes
full product manuals, deployment and upgrade guides, API references,
compliance mappings, and integration guides. Content is indexed and
keyword-searchable, making it easy to quickly locate detailed instructions or
troubleshooting steps. Users can create and share personalized collections of
content, personalize search results, and watch topics to get notified when
something changes. The Forescout Customer Portal is accessible to all
customers with a valid ActiveCare support contract and encompasses several
areas including a Resources section with all technical documentation,
Customer purchased licensing, Software Downloads, Knowledge Base,
Community Forum, and Support Case logging and management. All
documentation can be viewed online in the web portal or downloaded for offline
reference. The Customer Support Hub (https://www.forescout.com/supporthub/customer-support/) provides access to a library of how-to videos,
knowledge base articles, and other support materials.
Section 6: Costs and Licensing
6.1 What is the licensing model? (Per device, per sensor, per monitored asset, per
network segment, flat fee?)
Our licensing model is based on per monitored device/endpoint. Licenses are
sold in increments of 1,000 endpoints and can scale based on the number of
devices discovered and connected to the network. An endpoint is counted
against the license capacity when it is identified by the Forescout Platform via
MAC address, IP address, or other unique identifier, whether on-site, off-site, or
detected through third-party integrations. Licensing is structured as either a
term-based software license (1 to 3 years) or a cloud subscription. The solution
supports flexible license allocation across multiple deployments, allowing
licenses to be transferred between different environments (such as lab/dev
environments or separately administered network segments) as long as the
total device count across all deployments remains under the total licensed
number of devices for the enterprise contract. Licenses are independent of
hardware appliances. There is no additional charge for virtual sensors, and the
solution does not limit the number of administrative users.
6.2 What are the upfront capital costs for hardware and software?
We offer flexible deployment options with different cost structures depending on
your chosen architecture: Software Licensing: Our licensing is subscriptionbased on a per-device model, priced at $28,500 per 1,000 devices (or partthereof) for a minimum 12-month term. This includes license entitlement and
premium support (24x7x365). The licensing covers all connected devices
visible to the platform and includes costs for integrations and support.
Hardware Options: If you choose physical appliances, hardware costs range
from $500 to $29,995 depending on the appliance size. We offer three chassis
sizes: 5120 (1,000 devices), 5140 (5,000 devices), and 5160 (20,000 devices).
Physical appliances incur an annual support and maintenance costs. Virtual
and Cloud Deployments: Virtual sensors have no additional charge beyond the
software licensing. For deployments on VM or cloud infrastructure (VMware,
Hyper-V, KVM, AWS, or Azure), a Flexible Deployment SKU is included in our
solution bundles, which covers the Technology Access Fee and extended
support services for non-hardware deployments. The only ongoing fees are for
software, services, and hardware support (if physical appliances are used).
6.3 What are the annual recurring costs? (Maintenance, support, subscription,
threat intelligence feeds?)
Annual recurring costs for Forescout are structured as follows: Subscription
Licensing: Forescout licensing is subscription-based with a minimum 12-month
term, priced at $28,500 per 1,000 devices (or part thereof). This subscription
includes license entitlement and premium support (24x7x365). Hardware
Support: For physical appliances, hardware support services are available as
an annual subscription. For example, support for a Forescout 4130 hardware
unit is priced at $1,200 annually. Forescout Command (Optional): Monthly
access is calculated based on average monthly events per second (EPS)
ingested into the platform, with tiered pricing that decreases with volume.
Additional charges apply for 24/7 monitoring services based on the number of
users and servers being monitored. Threat Intelligence: Forescout's primary
threat intelligence feed is provided by our Research department and is
available to customers. Additional client threat intelligence feeds can be
incorporated at no extra cost, supporting formats including CSV, STIX/TAXII.
Integrations and Support: Costs for integrations and support are incorporated
into Forescout's licensed bundle offering at no additional charge. We maintain
a vast ecosystem of pre-built integrations with over 70 technology vendors.
6.4 Are there additional costs for professional services, training, or deployment
assistance?
Yes. We offer professional services for deployment assistance, training, and
ongoing support. These services include implementation support, architecture
design, configuration assistance, use-case development, and expert-led
training delivered by our Professional Services team, which consists of System
Architects, Professional Service Engineers, and Project Managers. Our
professional services offerings include: Onboarding: Comprehensive
deployment support including architecture design, implementation, endpointdiscovery, and development of a success plan. Adoption: Advanced use-case
implementation, optimization services, and ongoing engineering support with
Customer Success Manager resources. Quick Start: Expedited implementation
to maximize time to value. Enhanced Support: For complex environments,
including health checks, best practices implementation, and maturity
assessments. Training is available through multiple channels including
remote/virtual and on-site sessions delivered by accredited professional
trainers, as well as self-paced learning through the Forescout Academy with
courses ranging from beginner to advanced levels. Additional training and
travel costs are purchased separately. The costs for integrations and support
are incorporated into our licensed bundle offering. Professional services,
training, and any additional support requirements would be subject to separate
costs and may be covered under a Professional Services Agreement.
6.5 What happens if I need to expand monitoring to additional sites or assets? How
does pricing scale?
We offer flexible licensing that scales incrementally based on the number of
devices monitored. Licenses are sold in bundles of 1,000 endpoints and can be
expanded as your monitoring needs grow across additional sites or assets.
When you need to expand monitoring to new sites, you can add capacity by
deploying additional appliances or sensors—whether physical, virtual, or cloudbased—to provide coverage for the growing environment. Our licensing model
supports incremental increases in coverage, ensuring cost-effective
implementation where you only pay for actual usage. From a deployment
perspective, licenses can be flexibly allocated across multiple sites or
environments. For example, you can divide your total license pool between
different locations, operating companies, or network segments (such as IT, OT,
data centers, or air-gapped networks) while managing them separately or
together depending on your requirements. As long as the total device count
across all deployments remains under your total licensed number of devices,
you can transfer licenses between different environments as needed. The
platform scales to support over one million endpoints in a single instance, with
the ability to add appliances and sensors to continuously expand coverage.
Bandwidth consumption can be baselined according to the number of devices
and networking equipment at each site, and our licensing and sizing guides
provide specific recommendations for appliance placement based on site
sizing.
6.6 Are there any hidden costs? (Storage expansion, additional modules,
integration costs, etc.)
No. Costs for integrations and support are incorporated into our licensed
bundle offering. There are no additional costs associated with data extraction.
The platform includes a comprehensive REST API and ready-to-useintegrations at no extra charge, with over 70 pre-built technology vendor
integrations available through our marketplace. For storage, monthly cloud
storage costs in Forescout Command are calculated based on average
monthly events per second (EPS) ingested. We use intelligent management
techniques to reduce EPS and ensure only the most relevant logs are stored,
which helps minimize this cost. Unit pricing decreases with volume and is
divided into tiers. Professional Services engagement would only incur costs if
assistance is needed for specific data-driven projects or custom development
work. However, the platform is delivered as a configurable solution with the
majority of required integrations already available, ensuring rapid deployment
without additional customization costs when proper bundle licensing is in place.
Section 7: Architecture and Integration
7.1 Can your solution integrate with our existing SIEM? What integration methods
are available (syslog, API, agent)?
Yes. We fully support integration with SIEM systems through multiple methods
including syslog, API, and CEF (Common Event Format). Our platform provides
native support for industry-leading SIEM platforms through certified integrations
with Microsoft Sentinel, Splunk, IBM QRadar, and ArcSight. We also offer
partner-developed integrations for LogRhythm and Stellar Cyber. For Splunk
specifically, we provide a native Splunk Extended Module that enables fully bidirectional communications to send host property information, policy
information, and event information. Beyond these native integrations, we
support custom log integrations using industry-standard syslog or CEF,
enabling integration with virtually any SIEM or log management platform. These
integrations leverage secure communication protocols like HTTPS and syslog
over TLS. We push logs to your SIEM using standard syslog and CEF formats.
Events commonly exported include device connection and classification, policy
compliance and violations, authentication outcomes, and administrative actions
and alerts. This flexibility ensures seamless integration into your existing or
future SIEM infrastructure, enabling centralized monitoring, incident response,
and compliance auditing.
7.2 Can alerts trigger actions in other systems (firewall rules, switch port shutdown,
incident tickets)?
Yes. We can trigger actions in other systems including firewall rules, switch port
shutdown, and incident tickets. We provide comprehensive orchestration and
policy application capabilities through existing infrastructure elements including
firewalls, routers, switches, wireless network controllers, and nativesegmentation resources such as VLANs and ACLs. We utilize network
integrations with switches, wireless controllers, firewalls, VPN concentrators,
and security tools to take desired network access control actions. We offer 70+
different control actions to notify, remediate (start/stop processes, install, run
scripts, etc.), restrict (block, VLAN change, ACL, firewall rule change, etc.), or
coordinate with other tools via APIs. For containment and isolation of
compromised devices, we support automated enforcement actions including
device quarantine, network blocking, VLAN assignment, and segmentation in
real time when non-compliance or high-risk conditions are detected. Control
actions applied to network infrastructure devices provide the ability to restrict
communication between connected devices across many different vendor
infrastructure devices. We have full control capabilities on Cisco Catalyst and
Dell NOS switches, among others. Our solution supports automatic mitigation
and remediation actions based on predefined policies to support incident
response processes. Policies can trigger automated actions such as
quarantine, blocking, access limitation, notifications, and alerts when threats
are detected. Alerts can trigger workflows that integrate with Microsoft Sentinel,
ServiceNow, or several other types of integrations. We can also apply ACLs to
the switchport of the endpoint (or policy to a wireless connected device) to
restrict or redirect communication.
7.3 How does your solution handle distributed deployments across multiple control
centers or substations?
We handle distributed deployments through a flexible, multi-appliance
architecture that can be deployed at any network layer—core, distribution, or
access. Multiple Forescout Appliances can be deployed across your
organization to ensure maximum protection, with each Appliance installed to
monitor vital network traffic at strategic connection points. Our platform is
designed to effectively manage and secure large-scale, distributed network
environments. The distributed architecture enables deployment of multiple
appliances that provide seamless integration with network infrastructure
components such as switches, allowing real-time discovery, monitoring, and
policy enforcement across all managed devices regardless of their physical
location. For scalability and high availability, we utilize failover clustering, where
multiple appliances are grouped together to share the load and provide
redundancy. These failover clusters can be deployed within a single region or
across multiple regions, enabling efficient load distribution and seamless
failover. This architecture ensures continuous service availability, fault
tolerance, and effective handling of authentication, device discovery, and policy
enforcement tasks at scale, even under heavy load or during hardware failures.
Remote management to network devices is primarily handled through SSH andSNMP, and our sensors can be scaled as needed to support your distributed
environment.
7.4 Can monitoring data be centralized for enterprise-wide visibility? What are the
bandwidth requirements between sites and the central system?
Yes. We provide enterprise-wide centralized visibility through Forescout
eyeScope, which delivers a unified view of all devices and assets across
traditional IT, unmanaged endpoints, IoT, OT, shadow IT, and workloads within
data centers. This centralized approach eliminates blind spots and ensures
security operations have an accurate and continuous picture of activity across
the enterprise. For bandwidth requirements between sites and the central
system, our architecture is designed to be bandwidth-efficient. All network
traffic analysis and active queries are performed locally by sensors, with only
lightweight metadata transmitted to the Command Center—not full packet
captures. This minimizes bandwidth consumption even over constrained
network links. We include built-in bandwidth throttling capabilities that allow
administrators to control and limit the throughput of data transmitted between
sensors and the Command Center. Organizations can set throughput caps on
sensor-to-Command Center communications to ensure network stability and
prevent disruption of other critical business services. This throttling can be
tuned according to specific site needs and link capacity, making the solution
suitable for environments with low-bandwidth connectivity ranging from 4kbit/s
to 16mbit/s. Additionally, sensors support traffic aggregation from remote
locations using techniques such as RSPAN/ERSPAN (VLAN mirror or routed
mirror traffic) and local tap/visibility plane deployments, which allows for flexible
deployment of larger sensors more centrally while managing bandwidth
efficiently.
7.5 What are the single points of failure in your architecture? How do you achieve
high availability?
We eliminate single points of failure through multiple resiliency mechanisms
built into our platform architecture: High Availability Pairing: We deploy
appliances in pairs with an Active node and a Standby node that are directly
connected and continuously synchronize data. If the Active node fails due to
hardware failure, network issues, or system outage, the Standby node
automatically takes over operations—typically within 10 minutes. The two
nodes are synchronized by redundant interconnecting cables to ensure data
consistency. Failover Clustering: We support clustering of multiple appliances
that share workloads and provide redundancy. If a single appliance, multiple
appliances, or an entire site fails, the workload is automatically transferred to
other functioning appliances with available capacity. This architecture balances
the load among remaining appliances to avoid overloading any single resource
and can be deployed within a single region or across multiple regions. DisasterRecovery for Enterprise Manager: We implement pairs of Enterprise Managers
where a Recovery Enterprise Manager can be manually triggered to take over
from a failed Enterprise Manager in the event of a disaster. Infrastructure
Resilience: Our disaster recovery plan includes air-gapped offsite backups,
active fail-over server pairing, database journaling, and multi-location failover
capabilities. We also support scheduled automatic backups to remote servers
via SFTP or SCP for additional protection against hard drive failure and data
loss. When properly architected and deployed following standard HA design
best practices, our platform can meet or exceed 99.9% uptime globally.
7.6 Does your solution support disaster recovery or geographic redundancy?
Yes. We support both disaster recovery and geographic redundancy through
multiple capabilities: Disaster Recovery: We utilize Microsoft Azure for critical
infrastructure, which provides proper redundancy, recoverability, and scalability.
Our disaster recovery approach includes air-gapped offsite backups, high
availability infrastructure, active fail-over server pairing, database journaling,
third-party SaaS backups, and multi-location failover capabilities. Geographic
Redundancy: Our platform supports failover clustering with clusters of
appliances that can automatically take over discovery, assessment, and control
in case of single or multiple appliance failures. This can be further architected
to provide cluster-to-cluster failover in the event an entire cluster becomes
unavailable, enabling geographic distribution of resources. We also offer
Disaster Recovery for Enterprise Manager, implemented in pairs where a
Recovery Enterprise Manager can be manually triggered to take over from a
failed Enterprise Manager. Additionally, we support hardware redundancy
through High Availability Pairing capabilities, where appliances can be
deployed in pairs of active and standby nodes that automatically assume all
functions in the event of hardware failure.
7.7 What APIs or integration points are available for custom workflows or
automation?
We provide multiple API and integration points for custom workflows and
automation: REST-based APIs: Our comprehensive REST API allows you to
retrieve information stored in the system, including host details, host change
logs, host communications, vulnerabilities, risk scores, and alerts. We support
both outbound API integrations through pre-built connectors and custom APIs,
enabling seamless data exchange for compliance reporting, workflow
automation, and incident response. Admin API: For administrative functions
including segmentation, switch, and policy management. Web API: For
connecting between third-party systems with a RESTful interface. Data
Exchange (DEX) Services: For additional web, SQL, and other integration
options. Connect Apps: Allowing Python-based apps to be created, modified,
and imported to the platform. Code examples are available on GitHub athttps://github.com/Forescout/eyeExtend-Connect.Open Integration Module: To
build custom integrations tailored to specific requirements. These options can
be leveraged for customization, integration, and automation for nearly any use
case. Integration methods also include syslog, SNMP, SSH, webhooks, and
direct vendor connectors. You can programmatically query asset data, push
updates, or export information easily and securely. For a complete list of
available integrations, visit https://marketplace.forescout.com/enUS/listing?page=1&locale=en-US.
Additional Notes, Concerns, or Limitations