# SAII - Coverage of the notes by the Understanding exams (Set 2, Set 3, Set 4)

Question numbers are the same in every set: Ch1 = Q1-Q4, Ch2 = Q5-Q8, Ch3 = Q9-Q12, Ch4 = Q13-Q16,
Ch5 = Q17-Q20, Ch6 = Q21-Q24, Ch7 = Q25-Q28, Ch8 = Q29-Q32, Ch9 = Q33-Q36.
Set 2 mapping derived from the reference PDF. "-" means not asked in that set.
Every topic below is covered by at least one of the three sets.

## Chapter 1 - DHCP

| Topic | Set 2 | Set 3 | Set 4 |
|---|---|---|---|
| Definition (RFC 2131), delivery protocol + allocation mechanism, three benefits | - | Q1 | - |
| Problems of manual configuration, four items a host needs | - | Q1 | - |
| Bootstrap problem, broadcast idea | Q1 | - | - |
| Client-server model, BOOTP origin, items delivered (addresses, name servers, other) | - | Q1 | - |
| Discover (0.0.0.0, 255.255.255.255, UDP 67, routers do not forward) | Q1 | - | - |
| Offer (port 68, content, reserved address) | - | Q2 | - |
| Request is a broadcast (other servers release) | Q1 | - | - |
| Ack / Nak | Q3 | Q2 | - |
| Use: ARP check, Decline | Q3 | - | - |
| Release, Inform | - | Q2 | - |
| Client with valid lease skips Discover/Offer | Q3 | - | - |
| Server address management, lease concept, short vs long lease trade-off | Q2 | - | Q1 |
| Fixed address by MAC | Q2 | Q3 | Q1 |
| Client renewal (50 %, unicast, 87.5 %, rebinding, expiry) | Q3 (partial) | - | Q1 |
| Client stores lease in persistent memory (reboot) | Q3 | - | Q1 |
| Implementations: ISC DHCP, ISC Kea, Windows Server, clients | - | - | Q4 |
| ISC programs (dhcpd, dhclient, dhcrelay) and files (dhcpd.conf, sample, leases) | - | Q3 | - |
| Client configuration ifcfg-eth0 (DEVICE, BOOTPROTO, ONBOOT), Windows | - | - | Q4 |
| dhcpd.conf structure: parameters, options, declarations | - | Q3 | - |
| Declarations group, host, subnet, range | Q2 (range, host) | Q3 | - |
| Parameters always-reply-rfc1048, default/max-lease-time, fixed-address, hardware | Q2 (default-lease-time, fixed-address) | Q3 | - |
| Options (broadcast-address, domain-name, domain-name-servers, host-name, routers, subnet-mask), IANA registry | Q2 (global options) | Q3 | Q4 |
| Example: global options, accounting subnet 10.10.0.0/24 (range, 24 h/25 h, contab1) | Q2 | Q3 | - |
| Example: classroom subnet 10.20.0.0/24 (deny unknown-clients, 8 h/10 h, no range) | Q2 | - | Q4 |
| ISC Kea vs ISC DHCP (HA, cloud, JSON, databases, Stork) | - | - | Q4 |
| DHCP and dynamic DNS (RFC 2136, A and PTR, host names, active hosts, secure link) | - | - | Q2 (with Ch2 Q5) |
| Relay agents (giaddr, subnet selection, reply path, dhcrelay, in routers) | Q1 (routers) | Q2 | - |
| Rogue servers, DHCP snooping, malicious gateway/DNS, home router | Q4 | - | Q3 |
| Rogue clients, ping check not security | Q4 | - | Q3 |
| Address planning (fixed addresses, lease times, duration, public/private) | - | - | Q3 |
| IPv6: manual, SLAAC, CGA, DHCPv6, RA flags | - | Q4 | - |
| DHCPv6 ports 546/547, prefix delegation (Solicit, Reply, Renew, Release) | - | Q4 | - |

## Chapter 2 - DNS

| Topic | Set 2 | Set 3 | Set 4 |
|---|---|---|---|
| HOSTS.TXT history, central idea, design challenges | - | Q5 | - |
| Domain vs zone | - | Q5 | - |
| Namespace tree, labels, FQDN and final dot, three delegations of a path | - | Q5, Q7 | - |
| Delegation with NS, referral, glue record | - | Q5 | - |
| TLD types (generic, sponsored, ccTLD, arpa), IDN/Punycode | - | Q5 | - |
| Reverse mapping in-addr.arpa (octet reversal, uses) | - | Q5 | - |
| Stub resolver, three server situations (known, recursive, iterative) and how they combine | - | Q6 | - |
| Resolution walk-through www.dei.uc.pt | - | Q6 | - |
| Caching, TTL trade-off, lowering TTL before a change | Ch5 Q19 (TTL in DR switch) | Q6 | - |
| Negative caching (SOA minimum) | Q5 | Q7 | - |
| Authoritative vs non-authoritative servers | - | Q6 | - |
| Root servers (13, anycast, 512 bytes) | - | Q6 | - |
| Master, slave (zone transfer, two servers), caching, forwarding servers; NS does not distinguish master/slave | Q6 | Q6 | - |
| RR: SOA fields and example values | Q5, Q6 | Q7 | - |
| RR: NS, A, PTR, MX, CNAME, TXT, HINFO; line format (name, class, type, data), RRset | - | Q5-Q7 | - |
| AAAA, ip6.arpa | - | Q7 | - |
| Other types (SRV, CAA, SSHFP/TLSA, TXT policies, OPT, TSIG, DNSSEC types) | - | Q7, Q8 | Q6, Q8 |
| DNS message format (UDP/TCP 53, header, flags, sections) | Q6 (port) | Q8 | - |
| Client files host.conf, hosts, resolv.conf (search, nameserver) | - | Q8 | - |
| BIND files (named.conf, /var/named/*, named.ca, localhost.zone, named.local), named.conf statements | - | Q8 | - |
| Zone entries master / slave / hint, caching-only example (allow-query, loopback zones) | - | Q8 | - |
| Zone files: $TTL, $ORIGIN, @, time units, named.local PTR line, aulas.dei.uc.pt zone and reverse zone | - | Q7, Q8 | - |
| Tools nslookup, dig (NS, MX, A, +trace, +dnssec) | Q6 (AXFR) | Q8 | - |
| Design questions: create subdomains, reverse zone not mandatory, RFC 2317 | - | Q5 | - |
| Design questions: several masters, BIND master with Windows slave | - | - | Q6 |
| Design questions: NAT and split DNS, DoT/DoH | Q7 | - | Q8 (complement) |
| Dynamic DNS: UPDATE message, prerequisites, serial, journal, freeze, nsupdate | - | - | Q5 |
| DDNS and DHCP arrangements, DHCID | - | - | Q5 (and Ch1 Q2) |
| TSIG (HMAC, 5-minute window, allow-update/update-policy, GSS-TSIG, SIG(0)) | Q6 (TSIG) | - | Q6 |
| DDNS services for home users | - | - | Q6 |
| DrDoS (reflection, amplification, defenses) | - | - | Q7 |
| Why spoofed answers work (identifier, off/on-path) | - | - | Q7 |
| Cache poisoning, bailiwick, HTTPS warnings ignored, Kaminsky, random source port | Q5 (Kaminsky) | - | Q7 |
| Master-slave poisoning | Q6 | - | - |
| DNSSEC aims, DNSKEY/RRSIG/DS | - | - | Q8 |
| Chain of trust, trust anchor, KSK/ZSK, rollover | - | - | Q8 |
| NSEC / NSEC3, zone walking | Q8 | - | Q8 |
| Validation walk-through, AD flag, SERVFAIL | Q8 (SERVFAIL) | - | Q8 |
| Unsigned zone is insecure not bogus | Q8 | - | - |
| Limitations (registrar takeover, key theft, last mile, availability, operations) | Q8 | - | Q8 |

## Chapter 3 - Server virtualization

| Topic | Set 2 | Set 3 | Set 4 |
|---|---|---|---|
| Indirection, two definitions, examples | - | Q9 | - |
| Process VM vs system VM, VM properties, VM as software computer | Q10 | Q9 | - |
| Type 1 / Type 2 hypervisor, KVM | Q9 | - | Q11 (tools) |
| ISA, ABI, API | Q10 | - | - |
| Four-group classification of VMs | Q10 (partial) | Q9 | - |
| IBM VM/370 goals, handshake, virtual-equals-real, co-design | Q12 (partial) | Q10 | - |
| Trap and emulate | Q12 | Q10 | - |
| Why virtualization returned, new uses | - | Q10 | - |
| x86 rings, difficulties of ring 1 | - | Q11 | - |
| Sensitive but not privileged instructions | Q12 | Q11 | - |
| Paravirtualization (hypercall, Xen) | - | Q11 | - |
| Binary translation (VMware) | - | Q11 | - |
| Hardware-assisted (root mode, VCPU state, VT/AMD-V) | Q12 | - | Q11 |
| Nested paging | Q12 | - | Q11 |
| Hybrid approach (paravirtualized drivers) | Q11 | Q11 | Q11 |
| Memory (ballooning, page sharing), device types, virtual switch/MAC | Q11 | - | - |
| Virtual infrastructure | - | Q12 | - |
| Virtual appliances (LAMP, marketplace, TurnKey) | - | Q12 | - |
| Server consolidation (5-25 %, 1:10), CAPEX/space/UPS/cooling | - | - | Q9 |
| VM density, overprovisioning | - | - | Q9 |
| Enhanced availability: save, restore, proactive, snapshots, COW | - | - | Q10 |
| Live migration (pre-copy, 7 steps, storage, network, post-copy, uses) | - | - | Q10 |
| Legacy support, isolation, testing, standardization | - | - | Q12 |
| Tools (Xen, KVM/QEMU, ESXi, Hyper-V, VirtualBox, Workstation, XenServer) | Q9 (KVM) | - | Q11 |
| Links to containers, storage, SIAD | - | - | Q12 |

## Chapter 4 - Containers ecosystem

| Topic | Set 2 | Set 3 | Set 4 |
|---|---|---|---|
| VM tax (license, overhead, maintenance, CapEx/OpEx) | Q13 | - | - |
| Process vs VM vs container isolation | - | Q13 | - |
| Properties kept from VMs | - | Q13 | - |
| Container vs VM comparison (size, overhead, isolation, OS, legacy), containers in VMs | - | Q13 | - |
| Microservices (stateless, ephemeral, few processes, scaling), monolith redesign, advantages | Q13 (microservices) | Q14 | - |
| Namespaces, cgroups | Q14 | - | - |
| LXC, Docker, Docker features, registries (Hub, ECR, GCR) | Q15 (registry risk) | Q14, Q15 | - |
| Dockerfile | Q15 | Q14 | - |
| Image vs container | Q15 | Q15 | - |
| Layers (hash, sharing, read-only), new version download | Q15 | - | Q16 |
| Writable layer, copy on write (modifying a lower-layer file), volumes, default networking | - | - | Q16 |
| Manual management, orchestrator, declarative model, control loops, etcd | - | Q15 | - |
| Kubernetes architecture (master, nodes, overlay), YAML flow | - | Q15 | Q14 |
| 3-tier e-commerce example (six goals) | - | - | Q15 |
| Load balancing strategies (round-robin, leastconn, source, URI, Hdr, first) | Q16 (leastconn) | - | Q13 |
| L4 vs L7, proxy failure | Q16 (L7) | - | Q13 |
| Other K8s functions (autoscaling, scheduling, rollouts, batch, RBAC, stateful, operators) | - | Q16 | - |
| Blue/green | - | Q16 | - |
| Canary, rolling update | Q16 (rolling) | Q16 | Q15 |
| Hardware abstraction (storage, machine, network) | - | Q16 | - |
| Components (pod, kubelet, kube-proxy, API server, scheduler, controller manager, cloud controller) | Q16 (pod) | Q15 | Q14 |
| Service (stable IP, labels), Ingress | Q16 | - | Q14 |
| Deployment controller, scheduler | Q16 | - | Q14 |
| Other container managers | - | - | Q14 |

## Chapter 5 - High availability

| Topic | Set 2 | Set 3 | Set 4 |
|---|---|---|---|
| Why HA, SPOF | - | Q18 | - |
| HA vs backup, planned downtime | - | - | Q20 |
| Availability, nines, downtime formula, table | - | Q17 | Q17 |
| Cost of each extra nine (two curves, optimum) | - | - | Q17 |
| Series calculation | Q17 | Q17 | Q17 |
| Parallel calculation, mixed example | Q17 | Q17 | Q17, Q19 |
| Independence assumption, failover time | - | Q17 | - |
| RPO, RTO | Q19 | Q18 | - |
| MTBF, MDT formula | Q18 | Q18 | - |
| Synchronous vs asynchronous replication | Q19 | Q18 | - |
| SLA, OLA | - | Q18 | - |
| Failures at many layers | Q17 (weak point) | Q18 | Q20 |
| Load balancing (mechanism) | - | Q19 | - |
| Failover | - | Q19 | - |
| Disaster recovery (WAN, replication, Data Guard, DNS switch, TTL) | Q19 | Q19 | - |
| Planning of HA services | - | - | Q20 |
| Heartbeat, split brain, quorum | - | Q20 | - |
| Fencing (STONITH) | Q20 | Q20 | - |
| HA cluster vs performance cluster, specialization | - | Q20 | Q20 |
| Building blocks of an HA cluster | - | Q20 | - |
| Pacemaker (resources, agents, rules, Corosync, OpenAIS/AIS) | Q20 | Q20 | - |
| Active/passive (MySQL, DRBD, floating IP) | Q20 | - | Q18 |
| N+1 | Q20 | - | Q18 |
| N-to-N (OCFS2), split site | - | Q20 | - |
| Storage for HA (shared vs replicated, Galera, DRBD, GlusterFS, OCFS2) | - | - | Q18 |
| HAProxy, DNS round robin, IPVS/keepalived | - | - | Q19 |
| Failure of the proxy (floating IP, VRRP, gratuitous ARP) | - | - | Q19 |

## Chapter 6 - Data center storage

| Topic | Set 2 | Set 3 | Set 4 |
|---|---|---|---|
| Why RAID; striping, mirroring, parity | Q22 (parity) | Q21 | - |
| RAID 0 | - | Q21 | - |
| RAID 1 | - | Q21 | - |
| RAID 10 (striped mirror, OLTP use) | Q21 | Q21 | Q24 |
| Parity XOR, rebuild | Q22 | - | - |
| RAID 3, RAID 4 | - | Q21 | - |
| RAID 5 (distributed parity, typical applications, write penalty, degraded, rebuild risk) | - | Q21, Q22 | - |
| RAID 6 | Q21 | Q22 | Q24 |
| RAID is not a backup | - | Q22 | Q24 |
| Usable capacity table, overheads | Q21 | Q22 | - |
| Hot spare (options, size, number, activation) | - | Q22 | Q24 |
| Intelligent storage: four elements, data flow | Q23 | Q23 | - |
| Front end (ports, controllers, command queuing) | Q23 | Q23 | - |
| Cache (access time, read-ahead, write-back/through) | Q23 | Q23 | - |
| Cache failure on read/write, cache mirroring (coherency) and vaulting | Q23 | Q23 | - |
| Back end, physical disk interfaces | Q23 | Q23 | - |
| LUN, masking, zoning, thin provisioning, snapshots, replication | - | Q23 | Q24 |
| DAS (internal/external, connectivity, benefits, limits) | Q24 | Q24 | - |
| SCSI family, SAM, SCSI-3 layers | - | Q24 | - |
| Initiator, target, CDB, SCSI addressing | Q23 | Q24 | - |
| Block vs file storage | - | - | Q22 |
| SAN (why, pooling), Fibre Channel (lossless, speeds) | Q24 | - | Q21 |
| SAN key components (node ports, cabling, management software), interconnects (direct, FC-AL 127, FC-SW 2^24, directors), arrays | - | - | Q21 |
| NAS (NFS, CIFS/SMB, AAA, locking, overhead) | Q24 | - | Q22 |
| IP SAN, iSCSI | Q24 | - | Q23 |
| FCoE, FCIP | - | - | Q23 |
| Protocol stacks (FCP, iSCSI, FCIP/iFCP, FCoE, SRP) | - | - | Q23 |

## Chapter 7 - VoIP

| Topic | Set 2 | Set 3 | Set 4 |
|---|---|---|---|
| Sampling, quantization, Nyquist, bit rates (64 kbps, CD, MP3, 5.3 kbps) | Q25 | Q25 | - |
| Codec compression costs | Q25 | - | - |
| Three multimedia application types | - | Q25 | - |
| VoIP requirements (delay 150/400 ms, setup, services, emergency) | - | Q25 | - |
| Traffic of a speaker, chunk, overhead trade-off | Q26 | Q25 | - |
| Network loss vs delay loss, tolerance | - | Q25 | - |
| Delay jitter, fixed playout | - | Q26 | - |
| Adaptive playout (EWMA, formulas) | - | Q26 | - |
| First packet of a talk spurt | - | Q26 | - |
| Why not retransmission; simple FEC | - | Q27 | - |
| Piggyback, interleaving | - | Q27 | - |
| TCP/UDP motivation, protocol families, stack | - | Q27 | - |
| RTP overview, goals, functions, fields, use in practice, RTCP role | Q28 (partial) | Q28 | - |
| RTP timestamp rule, payload type, marker, CSRC, RTCP rate calculation | Q28 | - | - |
| SIP vision, services, signaling vs media | - | - | Q25 |
| Call to known IP (INVITE, 200 OK, ACK, port 5060, payload 0/3) | - | - | Q25 |
| Codec negotiation (606), rejection | - | - | Q25 |
| SIP message format (Via, From, To, Call-ID, Content-Type/Length, SDP) | Q27 (Via) | - | Q25 |
| Name translation and user location | - | - | Q26 |
| Registrar, REGISTER, Expires; registration with authentication | - | - | Q26 |
| Proxy; stateless vs stateful; Via; DNS SRV | Q27 | - | Q26 |
| Redirect server example | Q27 | - | - |
| SIP methods and response classes | - | - | Q27 |
| Transaction, dialogue, call; dialogue example | - | - | Q27 |
| Invitation through a proxy | - | - | Q26 |
| Practical issues (NAT/STUN/TURN/ICE, PSTN gateway, TLS/SRTP, QoS) | - | - | Q28 |
| H.323 vs SIP | - | - | Q28 |

## Chapter 8 - Video

| Topic | Set 2 | Set 3 | Set 4 |
|---|---|---|---|
| Spatial and temporal coding, I/P/B, motion compensation, lossy | Q29 (GOP) | Q29 | - |
| GOP, error propagation, start-up, seeking | Q29 | - | - |
| Uncompressed bit rate, compression factor | - | Q29 | - |
| CBR vs VBR, standards, size of one hour | Q29 | Q29 | - |
| Streaming stored video (three curves, challenges, no conversation) | - | Q30 | - |
| Client buffer model x(t), r, Q(t), B, freeze calculation | Q30 | Q30 | - |
| Streaming over UDP | Q31 | - | Q31 |
| Streaming over HTTP | Q31 | - | Q31 |
| RTP and QoS, overhead | Q26 (overhead) | Q31 | - |
| RTP header fields and sizes | Q28 | Q31 | - |
| Timestamps and sequence numbers for video, encapsulation example | Q28 | Q31 | - |
| RTCP packet types, stream synchronization | - | - | Q32 |
| RTCP bandwidth scaling, multiple multicast senders | Q28 | - | Q32 |
| DASH goals and operation, example 1/3/5 Mbit/s | Q30 (adaptation) | Q32 | Q30 |
| DASH client flow, I-frame segments, bitrate ladder, HLS | - | Q32 (HLS) | Q30 |
| Live: Low Latency DASH, LL-HLS | - | - | Q30 |
| Mega-server, enter deep, bring home | Q32 | - | Q29 |
| netcinema/KingCDN scenario, cluster selection strategies | Q32 | - | - |
| Netflix case study (original architecture, steps, Open Connect) | Q32 (client decides) | - | Q29 |

## Chapter 9 - Content delivery networks

| Topic | Set 2 | Set 3 | Set 4 |
|---|---|---|---|
| Three scaling problems and three techniques, server farms | - | Q33 | - |
| Caching: hit ratio, three classes, request flow | - | Q33 | Q35 (classes) |
| Browser caching: max-age, conditional GET, 304 vs 200, ETag | Q33 | - | - |
| Web cache as proxy (server and client), benefits | Q33 (personal page) | Q33 | - |
| Caching example (97 %, faster link, cache hit ratio) | Q34 | Q34 | - |
| Privacy and HTTPS, server-side caching | - | Q33 | Q33 |
| CDN architecture (backend, surrogate, redirector, clients; DNS vs HTTP redirect) | - | Q35 | - |
| Pull vs push, tiers, purge/versioning | - | - | Q35 |
| Why a CDN: enter deep/bring home, peaks, DDoS, HTTPS at edge | - | Q35 | - |
| Inside a CDN (clusters, offline servers) | - | Q35 | - |
| URL rewriting | Q35 | - | - |
| DNS redirection (server approach with short TTL, CNAME, dig example, resolver far from user, EDNS, limits) | Q35 | Q36 | - |
| Anycast (BGP, 120.10.0.0/16 example, failure, stateful sessions) | Q35 | Q36 | - |
| Three performance factors | Q36 | - | Q34 |
| Zipf popularity | Q36 | - | Q36 |
| Network performance challenges, geographic mapping | Q36 | - | Q34 |
| Active vs passive measurement, 2.8 GB calculation | Q36 | - | Q34 (3.84 GB) |
| Large CDN today, Netflix Open Connect, OTT | - | - | Q33 |

## Items that go beyond the notes (labelled as such in the exams)

- Set 3 Q24: the address c0t1d2 (extension of the c0t0d0 notation; the notes give only c0t0d0 to c0t0d2).
- Set 3 Q32: choice at 0.8 Mbit/s (no version is sustainable; the lowest is taken). Hedged in the answer.
- Set 4 Q10: pre-copy round durations (8000 MB, 100 MB/s, 10 MB/s). The notes describe the rounds only qualitatively; the question states the simplified model.
- Set 4 Q30: download times of 4 s segments at 4.4 Mbit/s. The notes give only the rate-choice example (4 Mbit/s gives 3 Mbit/s).
- Set 4 Q36: Zipf rank estimates read as N_r = N_1/r; the notes give only N_r ~ r^-1 and the slope 1.
- Set 4 Q35 (pull for rarely requested videos): application of the notes' pull/push description, not a statement of the notes.

## Review log (independent verification)

All numerical answers of Set 3 and Set 4 were recomputed (availability, downtime, MTBF/MDT, RAID capacities, parity, SIP/RTP/RTCP, DASH, caching, Zipf, migration rounds, 2^24, active measurement) and are correct.
Questions that overlapped Set 2 too closely were reworked: Set 3 Q36 (was a copy of Set 2 Q35: advantages and limits dropped), Set 4 Q16(d) (Dockerfile already in Set 3 Q14 and Set 2 Q15), Set 4 Q31(a) (UDP properties already in Set 2 Q31).
Gaps found and closed: iterative mode and NS/master-slave (Ch2), RRset and record format, BIND file locations, named.local PTR, RAID 5/10 applications, hot spare size/number/activation, cache read/write failure and mirroring coherency, SAN key components, HTTPS warnings ignored.

## Topics that could not be fitted

None: no topic of the notes is left uncovered. A few topics are touched only in passing
(for example the RTP 64 kbps encapsulation example of Ch7 is covered through Ch7 Q25/Q28 and Ch8 Q31,
and the hardware list of Ch3 tools is only one sub-question).
