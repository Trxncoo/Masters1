# Coverage map - SI Exam 2B (Understanding), Sets 1-3

Question numbering is the same in every set: chapter c has questions 6(c-1)+1 to 6c
(Ch1 = Q1-6, Ch2 = Q7-12, Ch3 = Q13-18, Ch4 = Q19-24, Ch5 = Q25-30, Ch6 = Q31-36).
Cells show the question number(s) in that set; "-" = not covered in that set.
Every topic is covered in at least one set; many are seen from a second angle.

## Chapter 1 - APT on ICS (notes: 01-apt-on-ics.tex)

| Topic in the notes | Set 1 | Set 2 | Set 3 |
|---|---|---|---|
| ICS vs ICT impact (physical consequences, bank database) | 1 | - | - |
| Isolated ICS: airgap, obscurity, proprietary protocols, hidden failures, design assumption | 1 | - | - |
| SCADA definition (Kurtz), what SCADA collects | - | 1 | - |
| Tank example, feedback loop, three attacks (false data/commands/display) | 2 | 6 | 6 |
| Nuclear plant HMI | 2 | - | - |
| Manufacturers, 20-30 year product life | 3 | - | - |
| Traditional three-layer network (information/control/device, gateway) | 3 | - | - |
| Modern flat SCADA network, control room evolution | 3 | - | - |
| ICS and ICT convergence (3 bullets), vulnerabilities without defenses | - | 1 | - |
| Shodan exposure (Modbus 502, BMX P34 2020, M340, BACnet, recon) | 4 | 2 | - |
| Insecure protocols: cleartext/polling, serial origin, function codes, default credentials | - | 2 | - |
| MTU, RTU, FEP, IED; two attack scenarios | - | 3 | - |
| Estonia 2007, multi-city blackout 2007, South Florida 2008, Napolitano 2013 (smart meters) | - | - | 1 |
| NERC 2019 firewall, nation-state 2021, Volt Typhoon 2024 (pre-positioning) | - | - | 2 |
| Stuxnet 2010 as incident | - | 5 | 5, 6 |
| Ukraine blackout 2015 (6 steps) | 5 | 4 (mapped to kill chain) | - |
| Crash Override / Industroyer 2016 | 5 | - | - |
| Vulnerabilities as cyberweapons, supply chain / soft target | - | 5 | 5 |
| APT definition (advanced, persistent, threat), Duqu/Careto, vs commodity | - | - | 3 |
| SecureWorks 12 steps, 4 phases, outbound connection | 6 | - | 6 |
| Lockheed Martin Cyber Kill Chain (7 steps), defender view | - | 4 | 6 |
| Defensive measures (distrust, AAA, data protection, infrastructure, honeypots, detection) | - | - | 3 |
| Cyberwarfare, C5I, attribution, copyable weapon | - | - | 4 |
| Critical infrastructure protection (USA 2008/NIST 2014, EPCIP 2006, CIWIN) | - | - | 4 |
| Stuxnet: worm vs trojan, Step7/S7, one-fifth of centrifuges, targets (5 organizations), dates, spread | - | 5 | - |
| Stuxnet: how it worked (7 elements), stolen certificates, targeting (Set 3 Q6 kill chain mapping is flagged as an interpretation; the notes name no C2 step) | - | 6 | 6 |
| Stuxnet lessons | - | 6 | - |
| Stuxnet study questions (Purdue, generic issues, guidelines, soft targets) | - | - | 5 |

## Chapter 2 - ICS security (02-ics-security.tex)

| Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|
| ICT measures adapted to ICS add risk (office vs plant) | 7 | - | - |
| C-I-A vs A-I-C table and reason | 7 | - | - |
| A-I-C: low entropy, six 9's (calculation), availability measures | 7 | - | - |
| Cascade effect, dependencies, circles, Portugal 2013 | 8 | - | - |
| Different time scales (water vs electrical protection) | 8 | - | - |
| Purdue model: zones, levels, IDMZ, contents | 9 | 10 | 9 |
| ISA-99 level 3.5, collapse of the model | 9 | - | - |
| DoS and DDoS | - | 7 | - |
| Fragile ICS devices (ping sweep, NMAP, IED services) | - | 7 | - |
| Unpatched systems, 4 steps, exposure window | 10 | - | - |
| Limited AV, application whitelisting | 10 | - | - |
| Poor authentication and authorization | - | 8 | - |
| Poor audit and logging (NERC, CIP) | - | 8 | - |
| Unmanned field sites | - | 8 | - |
| Legacy equipment (BITW, data diodes) | - | 8 | - |
| Unauthorized applications, inappropriate desktop use | - | - | 7 |
| Little or no monitoring | - | - | 7 |
| Third-party access | - | - | 7 |
| Human factors | - | - | 7 |
| Profiling ICS attacks (ICS-CERT FY2015), weakness classes | - | - | 8 |
| Adversaries | - | 9 | - |
| Defense in depth (castle, perimeter, interior, IEEE P1711, IEC 62351, NAC) | - | 9 | - |
| How an attack proceeds (7 steps) | 11 | - | - |
| Defending the ICS (goals) | 11 | - | - |
| Logical overlay and logical architecture, DMZ rationale | - | 10 | - |
| How not to connect control and enterprise (5 designs, CPNI) | - | 10 | - |
| DMZ logical view and design principles | - | 11 | - |
| DMZ implementation (physical LAN, VLAN, 802.1q, VLAN hopping, L3, AV proxy, host IPS) and emergency disconnect | - | 11 | - |
| Remote access (VPN types, AAA, tokens, remote desktop) | - | - | 9 |
| Control zone design principles, independence | - | - | 9 |
| CockpitCI project, parts of an infrastructure | 12 | - | - |
| Cyber analysis/detection layer, generic probing architecture (3 zones, NIDS, HIDS, honeypots, shadow RTU) | 12 | - | - |
| Analysis architecture (agents, correlators, OCSVM, HB, ESB), data flows | - | 12 | - |
| Security management platform (SMM, baseline) | - | 12 | - |
| Real-time strategies (ML + rules), soft real-time | - | - | 10 |
| Signature vs anomaly detection | - | - | 10 |
| SVM and OCSVM | - | - | 10 |
| Topology and system-specific information | - | - | 10 |
| Event correlation (5 steps), two-level correlation, SEC and Esper | - | - | 11 |
| Generic detection workflow (front-end probe, back-end, adaptor) and detection-analysis-refinement loop (RAT, CSIRT) | - | - | 11 |
| Detection agents table (8 agents, scope IT/OP/field) | - | - | 12 |
| SCADA honeypot (SBC prototype, OOB, event pipeline) | 12 (shadow RTU only) | - | 12, 14 (ATENA reuse as vHoneypot) |
| P-IDS architecture, ESB, event brokers, IDMEF/Honeyd adaptor | - | 12 (ESB) | 12 |

## Chapter 3 - Next-gen ICS security and IEC 62443 (03-next-gen-ics-security-and-iec-62443.tex)

| Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|
| Open architectures, two open questions | 13 | - | 18 |
| ICS meets IoT, smart meter flaws, IACS term | 13 | - | - |
| Five IACS issues (scale, capillarity, dynamics, virtualization, new protocols) | 13 | - | - |
| Virtualization in IACS (servers, networks, devices; opportunity/risk) | 14 | - | - |
| Virtual PLC, digital twin | 14 | - | - |
| ATENA improvements over CockpitCI | - | 13 | - |
| ATENA tools, online/offline loops, three human roles | - | 13 | - |
| IADS subsystem architecture | - | 14 | - |
| Big data / Kafka | - | 14 | - |
| SDN support for IADS (5 benefits, 3 layers, multi-tenancy) | - | - | 13 |
| SDN/NFV for probe deployment, controller node, data diode, vNIDS, vHoneypot | - | - | 13 |
| Security probes (vulnerability and threat probes) | - | - | 14 |
| Shadow Security Unit | - | - | 14 |
| ATENA conclusions | - | - | 14 |
| IEC 62443 role split, threat landscape, local regulations (Russia, France, China) | - | 15 | - |
| Structure of the series (4 groups, ISA99 numbering), 4 key documents | - | 15 | 17 |
| Zones and conduits | 15 | - | 17 (RDF) |
| Seven foundational requirements | 16 | - | 17 |
| Security levels SL 1-4 | 16 | - | - |
| Target / capability / achieved SL | 16 | - | - |
| Component requirements growth (IAC example) | - | 16 | - |
| Secure Development Lifecycle (8 phases) | - | 16 | 17 (4-1) |
| Certification, ISCI, SDLA/EDSA/SSA | - | - | 15, 17 |
| Real vs perceived threats, German steel plant, likely threats | 17 | - | - |
| Business rationale, business risks | - | 17 | - |
| CSMS blocks, 8 risk analysis actions, network diagram | - | 17 | - |
| Risk equation, categories A/B/C, risk areas | 18 | - | 18 |
| HAZOP | - | 18 | - |
| Risk response options, residual risk | 18 | - | 18 |
| Why a complete program, CSMS vs project, team, pitfalls | - | - | 16 |

## Chapter 4 - SDN (04-sdn-and-sdn-enabled-security.tex)

| Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|
| History (2004, 2008, 2011, 2013) | 19 | - | 19 |
| Why SDN (3 problems) | 19 | - | - |
| Complexity, datacenters, multi-tenancy (1000 customers) | 19 | - | - |
| Analogy with programming | - | 19 | - |
| Data plane / control plane, road analogy | 20 | - | - |
| Control plane problem table, 3 tasks, data plane layers | 20 | - | 19 |
| Classic network devices | 20 | - | - |
| Three abstractions: distributed state (NOS, Dijkstra, Config = f(view)) | 21 | - | - |
| Specification abstraction, virtualization, scale-out router, multi-tenant | 21 | - | 20 |
| Forwarding abstraction (CPU/ASIC, Open vSwitch) | - | 20 | - |
| Separation of concerns | - | 20 | - |
| OpenFlow basics (TLS/TCP, rules, reactive) | - | 20 | - |
| Match/action, flow table entry, counters | 22 | - | 21 (counters) |
| OpenFlow unifies boxes | 22 | - | - |
| Programming the controller, example applications | - | 21 | - |
| Comparison with computer industry | - | 19 | - |
| SDN architecture (north/south) | - | 19 | 20 |
| SDN firewalls, hybrid model | 23 | - | 21 |
| DDoS detection/diversion, Radware | - | 22 | - |
| Scan detection (3 modules) | 23 | - | 22 |
| Reflector net, enhanced honeypot | - | 23 | 22 |
| Tar pit | - | 23 | - |
| Dynamic quarantine | - | 22 | - |
| Vulnerable port protector | - | 24 | 22 |
| Virtual data diode, EAL7 | - | 24 | 24 |
| Controller as single point of failure | 24 | - | - |
| Control channel | 24 | - | 23 |
| Saturation attacks | 24 | - | 24 |
| Malicious or buggy applications | - | 24 | 23 |
| Poisoning of the network view | - | 24 | 23 |
| Balance (benefits vs risks, link to ICS) | - | - | 24 |

## Chapter 5 - DNS security (05-dns-security.tex)

| Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|
| Role and design (zone, recursive, stub, RR, cache, UDP) | 25 | - | 29 (cache/TTL) |
| Resolution example, what ties a reply to a query | 25 | - | - |
| Three goals of attacks | 25 | - | - |
| DNS-based DrDoS (reflection, amplification 70:1, calculations) | 26 | - | 27 |
| Cache poisoning, bailiwick | 27 | - | 28 |
| Kaminsky attack, port randomization | 27 | - | 28 |
| Master-slave poisoning | - | 25 | 28 |
| Client-side poisoning | - | 25 | - |
| Exfiltration and tunneling | - | 26 | 28 |
| Hijacking (registrar) | - | 27 | 28 |
| NXDOMAIN DoS, phantom domains | - | 27 | - |
| Random botnet DoS | - | 27 | - |
| Home routers | - | 26 | - |
| Basic measures | - | 25 | - |
| DNSSEC motivation, TSIG | 28 | - | - |
| What DNSSEC provides / does not provide, DrDoS worse | 28 | 29 | 27, 30 |
| Key components (private/DNSKEY/RRSIG, ZSK/KSK); flag 256 hedged as outside the notes | 29 | - | - |
| RR and RR set | 29 | - | 29 |
| DNSKEY and RRSIG record fields | 29 | - | 29 |
| Chain of trust, trust anchor | - | 28 | 29 |
| DS record | - | 28 | 29 |
| NSEC / NSEC3, zone walking | - | 29 | - |
| DoT / DoH | 30 | - | 30 |
| DrDoS as a service (booters) | - | - | 25 |
| Comparison with Stuxnet | - | - | 25 |
| Other reflection services (NTP monlist, Memcached, SSDP, CLDAP, SNMP, chargen) | - | 30 | - |
| Three common properties of reflectors | 26 | 30 | 27 |
| Mitigation strategies (BCP 38, small business, large services) | - | - | 26 |

## Chapter 6 - Cloud security (06-cloud-security.tex)

| Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|
| Cloud background, NIST characteristics, security side, NIST SP 800-145 | 31 | - | - |
| Concentration of risk, controller vs processor | 31 | 33 | - |
| Who should use the cloud, Cloudflare | 31 | - | 32, 36 |
| Cloud models (delivery, deployment, management) | 32 | - | 31 |
| Governance / control per layer table | 32 | - | 31 |
| Shared responsibility, misconfiguration breaches | 33 | - | 32 |
| Why companies hesitate | - | 31 | - |
| Causes (loss of control, lack of trust, multi-tenancy), Clipper | 34 | - | 36 |
| Taxonomy of fear (8 fears) | - | 31 | 34 |
| Threat model, insiders, outsiders, attacker challenges | - | 32 | 33 |
| Data security (transit, rest, processing, key holder) | 36 | - | 35 |
| Data lineage, provenance, remanence | 36 | - | - |
| Privacy | - | 33 | 34 (partial) |
| Remedies mapping, third-party computing | 34 | 34 | 36 |
| New vulnerabilities: co-residence, side channel, 4 questions | 35 | - | 33 |
| Policy language, certification | - | 34 | 36 |
| Monitoring, RAdAC, remote attestation | - | 35 | 35 |
| Use different clouds | - | 35 | 35 |
| Access control, federated identity, least privilege, MFA | - | 36 | - |
| Minimize multi-tenancy | - | 36 | 36 |
| Conclusion | - | 36 | 36 |

## Topics deliberately left out

- Reading lists and pointers of the case studies (the report "To kill a centrifuge", the Aiko Pras presentation, the Ars Technica article, the list of famous DDoS attacks): bibliographic, not examinable concepts. The notes' own content of both case studies (Stuxnet, DrDoS) is covered.
- The 'Case Studies' PDFs were not used; only the notes' own case-study sections are covered.

Final state: every other topic of sections 01-06 is covered in at least one set (verified independently against the notes).
