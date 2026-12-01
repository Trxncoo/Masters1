# Coverage map - MNIT exams (Sets 1-3)

Each row is a distinct topic of the notes (`Latex/Sections/*.tex`). Columns give the question numbers (Q1-Q36) in each set that cover it; a second angle means two or more sets. Chapter k has questions 4k-3 to 4k in every set. Model answers repeat the facts of the notes (numbers recomputed and checked). Status: independently re-verified in a second pass (see the last section); every row below is asked in at least one question text and answered in the model answer. Values that go beyond the notes are labelled as derived or assumed inside the model answers.


## Chapter 1 - Wireless communication fundamentals (`01-wireless-communication-fundamentals.tex`, Q1-Q4)

| ID | Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|---|
| 1.1 | Three forms of wireless transmission; advantages (infrastructure, cost, deployment, user/network mobility, all scopes) | Q1 | - | - |
| 1.2 | Disadvantages: BER 1e-3 vs 1e-10, causes, security, licensing; TCP assumes loss = congestion | Q1 | - | - |
| 1.3 | Electromagnetic waves: Maxwell 1865, Hertz 1887, Marconi; wave parameters | - | - | Q1 |
| 1.4 | c = lambda f, 2.4 GHz example; antenna size and obstacles vs wavelength | - | - | Q1 |
| 1.5 | Transmission bands, range/bandwidth trade-off, 1% example, 0.4-6 GHz compromise, mmWave | Q3 | - | Q1 |
| 1.6 | Radio, microwaves (LoS), infrared | - | - | Q1 |
| 1.7 | Regulators: ITU, ETSI, FCC, ANACOM; frequency allocation | Q3 | - | - |
| 1.8 | Reserved, commercial (auction), unlicensed bands, licensed vs unlicensed, power limits, whitespace | Q3 | - | - |
| 1.9 | Free-space path loss: r^-2, Friis, 32.44 formula, 80.04 dB example, 6 dB per doubling, exponent 3-4 | Q2 | - | Q2 |
| 1.10 | Decibels and link budget (sensitivity) | Q2 | Q2 | - |
| 1.11 | Doppler effect: f_d = v f / c, 185 Hz example | - | Q1 | - |
| 1.12 | Multipath: reflection, diffraction, scattering; ISI; fluctuations; benefit | - | Q1 | - |
| 1.13 | ISI example (30 m, 100 ns, symbol rate); remedies CDMA/OFDM/equalisation | - | Q1 | - |
| 1.14 | Fast fading and diversity | - | Q1 | - |
| 1.15 | LoS and first Fresnel zone, 60% rule, laser links | - | - | Q2 |
| 1.16 | Shannon capacity, 30 dB example, bandwidth vs power | - | Q2 | - |
| 1.17 | Nyquist capacity, 12000 bit/s example, min of Nyquist and Shannon | - | Q2, Q3 | - |
| 1.18 | Analog transmission, reason for modulation, AM and FM | - | Q3 | - |
| 1.19 | Digital transmission, advantages, voice coding (16 levels, 4 bits) | - | Q3 | - |
| 1.20 | ASK/FSK/PSK, M-ary (log2 M), QAM constellation, baud vs bit rate, adaptive modulation | - | Q3 | - |
| 1.21 | FDMA (channel pairs, uplink lower frequency, symmetric/asymmetric, guard bands) | - | Q4 | - |
| 1.22 | TDMA (FDD-TDMA, TDD-TDMA, sync, guard time) | - | Q4 | - |
| 1.23 | CDMA (codes, spreading/despreading, near-far, soft capacity) | - | Q4 | - |
| 1.24 | Cellular concept: Bell Labs 1960s, cells, frequency reuse, cluster, hexagons | - | - | Q3, Q4 |
| 1.25 | System architecture: MS, BS, MSC, location DBs; broadcast/paging/random access channels | - | - | Q3 |
| 1.26 | Cell size trade-offs: bigger/smaller, micro/picocells | Q4 | - | Q4 |
| 1.27 | Channel allocation: FCA, BCA, DCA | Q4 | - | - |
| 1.28 | User location: HLR, VLR, LTE HSS (HLR+AuC) | - | - | Q3 |
| 1.29 | Call delivery to a mobile (5 steps) | - | - | Q3 |
| 1.30 | Handoff: trigger, hysteresis, deciders, soft vs hard, high speed, multilayer | - | - | Q4 |

## Chapter 2 - WLAN (`02-wlan.tex`, Q5-Q8)

| ID | Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|---|
| 2.1 | WLAN definition, goals, Wi-Fi name | Q5 | - | - |
| 2.2 | 2.4 GHz band: 2.4-2.4835 GHz, ISM, 100 mW, coverage | Q5 | - | - |
| 2.3 | 5 GHz band: 5.18-5.7 GHz (EU), 1000 mW with power control | Q5 | - | - |
| 2.4 | Beamforming and MIMO | Q5 | Q8 | - |
| 2.5 | ISM interference sources (802.15.4, ovens, Bluetooth, ...) | - | - | Q7 |
| 2.6 | Dual band | Q5 | - | Q7 |
| 2.7 | 802.11 design goals, Ethernet compatibility, LLC/MAC/LSAP, OSI layers | - | - | Q7 |
| 2.8 | Service sets: BSS, ESS, DS, IBSS, MBSS, QBSS; SSID and beacons | Q6 | - | - |
| 2.9 | ESS roaming (strongest AP not always best, overlap, channels, hard handoff, fast roaming) | Q6 | - | Q8 |
| 2.10 | DCF: CSMA/CA, binary exponential backoff, DIFS/SIFS/ACK, why not CD | Q7 | - | Q8 |
| 2.11 | Hidden terminal problem | Q7 | - | - |
| 2.12 | Exposed terminal problem | Q7 | - | Q8 |
| 2.13 | RTS/CTS procedure (6 steps), optional use | - | Q5 | - |
| 2.14 | NAV (virtual carrier sense, Duration field) | - | Q5 | - |
| 2.15 | PCF properties; SIFS < PIFS < DIFS priorities | - | Q6 | Q8 |
| 2.16 | PCF superframe (CFP, poll, null, End, CP); 802.11e | - | Q6 | - |
| 2.17 | Fragmentation and BER calculation (70%/22% example) | Q8 | Q7 | - |
| 2.18 | Frame fields and sizes (Frame control, Duration, addresses, Sequence, Data 2312, FCS) | Q8 | Q7 | - |
| 2.19 | Frame-control flags and frame types (management, control, data) | Q8 | - | - |
| 2.20 | Address fields table (To DS / From DS) | - | Q7 | - |
| 2.21 | First PHYs (FHSS, DSSS, IR) and 802.11b/a/g | - | - | Q5 |
| 2.22 | OFDM and guard interval | - | - | Q5 |
| 2.23 | Throughput levers (wider channels, QAM, MIMO, GI, aggregation, MU-MIMO) | - | Q8 | - |
| 2.24 | Standards n, ac, ax (OFDMA), ad/ay, ah | - | Q8 | - |
| 2.25 | 2.4 GHz channels (14, 11 US/13 EU, ch1 = 2412, 5 MHz, 20/22 MHz, 1/6/11) | - | - | Q6 |
| 2.26 | 2.4 GHz spatial distribution of APs | - | - | Q6 |
| 2.27 | 5 GHz channels: groups, DFS, widths 20-160, 80+80 | - | - | Q6 |
| 2.28 | Channel width trade-off (one AP vs many APs) | - | - | Q6 |
| 2.29 | Tethering | - | - | Q7 |

## Chapter 3 - PAN (`03-pan.tex`, Q9-Q12)

| ID | Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|---|
| 3.1 | PAN vs WLAN priorities; Bluetooth basic idea (use, IrDA, cost, ISM, performance, traffic) | Q9 | - | - |
| 3.2 | Bluetooth history: Ericsson, SIG 1998, name | Q9 | - | - |
| 3.3 | Main characteristics: 79 x 1 MHz, GFSK, 1-100 mW, FHSS 1600 hops/s, TDD, SCO/ACL | Q9 | - | Q11 |
| 3.4 | Why frequency hopping (625 us slot) | Q9 | - | - |
| 3.5 | Piconet: master/slaves, 7 active (3 bits), parked (>200, 8 bits), standby | Q10 | - | Q11 |
| 3.6 | Forming a piconet: address (48 bit), clock, inquiry, page | Q10 | - | Q11 |
| 3.7 | Scatternet | Q10 | - | Q11 |
| 3.8 | Layers: radio (10 m), baseband (625 us TDMA), L2CAP | Q10 | - | - |
| 3.9 | Medium access: polling, even/odd slots, 1/3/5-slot packets, f_k / f_k+3 | - | Q9 | - |
| 3.10 | Packet structure: access code, header (3x repetition, ARQN/SEQN), payload | - | Q9 | - |
| 3.11 | Link types: SCO (HV1-3, 64 kbit/s), ACL (DM/DH, 720 kbit/s), SCO every 6 slots | - | Q10 | - |
| 3.12 | Robustness: hopping, retransmission (ACK/NAK), FEC | - | Q10 | - |
| 3.13 | Versions: 1.1/1.2 (AFH, eSCO), 2.0+EDR, 2.1, 3.0+HS, 4.0, 5+ | - | Q11 | - |
| 3.14 | Energy of classic Bluetooth (connection oriented, sniff 100 ms, 25 mA) | - | Q11 | Q12 |
| 3.15 | BLE concept and goals (<20 mA peak, uA average), energy = power x time | Q11 | - | Q12 |
| 3.16 | BLE basic concepts (3 discovery channels, ~1 Mbit/s, AES, star, AFH, CRC-24) | Q11 | - | Q12 |
| 3.17 | Exposing state | - | - | Q9 |
| 3.18 | BLE architecture: controller/host/HCI, ATT/GATT/GAP/SM, server/service/characteristic, dual/single mode | - | - | Q9 |
| 3.19 | BLE physical layer: 40 channels, 3 advertising, 37 data, GFSK | Q11 | - | - |
| 3.20 | Link-layer states | - | Q12 | - |
| 3.21 | Advertising: reasons, 4 types, scan request/response (150 us), interval trade-off | - | Q12 | - |
| 3.22 | Data transfer: connection request, connection events, slave latency | - | Q12 | - |
| 3.23 | Energy per transaction (45 uJ, 21 million transactions) | - | Q12 | Q12 |
| 3.24 | Use cases and proximity | - | - | Q10 |
| 3.25 | GAP roles (broadcaster, observer, peripheral, central) | Q12 | - | - |
| 3.26 | Discoverable modes | Q12 | - | - |
| 3.27 | Pairing, STK, bonding, LTK | Q12 | - | Q10 |
| 3.28 | Passkey entry vs Just Works (MITM) | Q12 | - | Q10 |
| 3.29 | BLE beacons | Q12 | - | Q10 |

## Chapter 4 - IEEE 802.15.4 and ZigBee (`04-ieee-802-15-4-and-zigbee.tex`, Q13-Q16)

| ID | Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|---|
| 4.1 | Classes of WPAN (802.15.3, 802.15.1, LR-WPAN); BLE vs ZigBee | Q13 | - | - |
| 4.2 | WSN: network-layer differences (end-to-end, one task, cooperation, self-configuration, multihop) | Q13 | - | Q16 |
| 4.3 | Periodic vs triggered applications; power management, radio dominates | Q13 | - | Q16 |
| 4.4 | Duty cycle (1% example) | Q14 | - | - |
| 4.5 | Four sources of waste: idle listening, collisions, overhearing, overhead | Q14 | - | - |
| 4.6 | Synchronized vs unsynchronized MAC (beacon, preamble rule) | Q14 | - | Q16 |
| 4.7 | ZigBee goals, origin, Alliance | Q16 | - | - |
| 4.8 | ZigBee stack (PHY, MAC, NWK, AL with AF/ZDO/APS, application) | Q16 | Q16 | - |
| 4.9 | Core market | Q16 | Q16 | - |
| 4.10 | Device types: FFD, RFD, PAN coordinator | Q16 | - | Q14 |
| 4.11 | FHSS vs DSSS | - | Q15 | - |
| 4.12 | Comparison Bluetooth / BLE / ZigBee | - | Q15 | Q16 |
| 4.13 | 802.15.4 low-power/low-cost approaches | Q15 | - | - |
| 4.14 | PHY: 868/915/2.4 GHz, 1/10/16 channels, DSSS, O-QPSK 250 kbit/s, BPSK 20-40 kbit/s, 127 bytes | Q15 | - | Q14 |
| 4.15 | Topologies: star, mesh/P2P, cluster-tree | Q15 | - | Q14 |
| 4.16 | Cluster-tree formation (CLH, CID 0) | Q15 | - | - |
| 4.17 | MAC without superframe (unslotted CSMA-CA, polling) | - | - | Q13 |
| 4.18 | MAC with superframe (16 slots, CAP, CFP, GTS up to 7, inactive; communication patterns) | - | Q13 | Q13 |
| 4.19 | SO/BO formulas, 15 ms 2^SO, BO=SO=15 | - | Q13 | - |
| 4.20 | CSMA-CA slotted/unslotted/GTS; channel scan, association | - | - | Q13 |
| 4.21 | NWK functions and tree routing | - | Q14 | - |
| 4.22 | Mesh routing and AODV (RREQ, forward cost, RDT, RREP) | - | Q14 | Q15 |
| 4.23 | Application layer: APO (240), ZDO, APS, profiles | - | Q16 | - |

## Chapter 5 - LoRa and Sigfox (`05-lora-and-sigfox.tex`, Q17-Q20)

| ID | Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|---|
| 5.1 | Context: gap left by local-area and cellular; LPWAN priorities; three families | Q17 | - | - |
| 5.2 | LoRa vs LoRaWAN, LoRa Alliance, range, ISM, low cost | Q17 | - | - |
| 5.3 | Why long range: sensitivity, Shannon, link budget, sub-GHz | Q17 | - | Q18 |
| 5.4 | Chirp spread spectrum (up/down chirp, cyclic shift, processing gain) | Q18 | - | Q20 |
| 5.5 | Spreading factor 7-12 (symbol time, 2.5 dB, rate, orthogonality, airtime) | Q18 | - | Q20 |
| 5.6 | Bands (868/915/433), duty cycle (1% = 36 s/h), data-rate index, channel plan | - | Q17 | - |
| 5.7 | Comparison with Cat-1, LTE-M, NB-IoT (modulation, rate, 150 vs 130 dB, battery, interference) | - | Q18 | Q18 |
| 5.8 | ADR and network elements | - | Q17 | Q20 |
| 5.9 | ALOHA rationale and price (18%/37%, downlink latency) | - | Q19 | - |
| 5.10 | Device classes A, B, C | Q19 | - | Q19 |
| 5.11 | Topology, star, no fixed gateway, network server, business models | - | Q19 | - |
| 5.12 | Battery lifetime and capacity | - | Q19 | - |
| 5.13 | LoRaWAN security (network and application, AES, EUI-64) | - | Q20 | - |
| 5.14 | LoRaWAN limitations | - | Q20 | - |
| 5.15 | Sigfox limits (140 msg/day, 12/8 bytes, 100/600 bit/s), UNB, business model | Q20 | - | Q17 |
| 5.16 | Sigfox topology and bidirectional communication | Q20 | - | Q19 |
| 5.17 | Sigfox error control (fire and forget, 3 copies) | Q20 | - | Q17 |
| 5.18 | Sigfox security (ID, signature, no encryption) | Q20 | - | - |
| 5.19 | Discussion: NB-IoT, LTE-M, 5G mMTC | - | Q18 | - |

## Chapter 6 - Evolution of wireless networks, part 1 (`06a-evolution-of-wireless-networks-1.tex`, Q21-Q24)

| ID | Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|---|
| 6.1 | Wireless communication: mobility and cost savings | - | - | Q21 |
| 6.2 | MTS (1946) and IMTS (1960s), weakness | Q21 | - | - |
| 6.3 | 1G: timeline, cellular concept, 395/3 example | Q21 | - | - |
| 6.4 | 1G problems (encryption, cloning, quality, spectrum, incompatibility) | - | Q21 | - |
| 6.5 | AMPS characteristics | Q22 | Q21 | - |
| 6.6 | European 1G systems, early terminals | Q22 | Q21 | - |
| 6.7 | 2G general characteristics, advantages, TDMA/CDMA | Q22 | - | Q21 |
| 6.8 | 2G systems (GSM, D-AMPS, IS-95/95b, HSCSD, GPRS); single European standard | Q22 | - | Q21 |
| 6.9 | GSM objectives, variants (900/1800/1900), services | - | Q22 | - |
| 6.10 | GSM architecture: MS (TE/IMEI, SIM/IMSI), BSS (BTS, BSC), NSS (MSC, GMSC, HLR, VLR, EIR, AuC), Um/A, SS7 | Q23 | - | Q22 |
| 6.11 | GSM procedures: authentication, location update, call to mobile, handover | Q23 | - | Q22, Q24 |
| 6.12 | GSM transmission: 200 kHz carriers (~124), 270.8 kbit/s, 8 slots | Q24 | - | - |
| 6.13 | Frame/burst structure (4.615 ms, 0.577 ms, 156.25 bits, fields, bit duration) | Q24 | - | - |
| 6.14 | Guard time, timing advance (4.6 km vs 35 km), rates 33.9/13/9.6 kbit/s | - | Q23 | - |
| 6.15 | 26-frame multiframe (control, idle) | - | Q23 | Q24 |
| 6.16 | Control channels (51-frame multiframe: FCCH, SCH, BCCH, PCH, RACH, AGCH) | - | - | Q24 |
| 6.17 | SMS support (SMSC) | - | Q22 | - |
| 6.18 | HSCSD (4 x 9.6 = 38.4 kbit/s) | - | Q24 | Q23 |
| 6.19 | GPRS advantages | - | Q24 | Q23 |
| 6.20 | Multislot operation, multislot class, coding (~20 kbit/s per slot, 160 kbit/s), EDGE x3 | - | Q24 | Q23 |
| 6.21 | GPRS elements: PCU, SGSN, GGSN, Gb, Gn, tunnel, two core domains | - | Q24 | Q23 |

## Chapter 7 - Evolution of wireless networks, part 2 (`06b-evolution-of-wireless-networks-2.tex`, Q25-Q28)

| ID | Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|---|
| 7.1 | Ten-year cycle; drivers of 3G | Q25 | - | Q25, Q28 |
| 7.2 | Key characteristics of 3G (circuit+packet, symmetric/asymmetric, services, roaming, VHE, backward compatibility, convergence) | Q25 | - | Q25 |
| 7.3 | IMT-2000 spectrum (~2 GHz), challenges, paired/unpaired, FDD/TDD | Q26 | - | Q25 |
| 7.4 | 3G families (EDGE, cdma2000 1.25 MHz, WCDMA/UMTS 5 MHz, HSDPA), 3GPP/3GPP2, multimode handsets | Q26 | - | - |
| 7.5 | ITU standardisation (1992, meanings of 2000), SDOs, OHG | - | Q25 | - |
| 7.6 | IMT-2000 architecture (RAN, CN, NNI) | - | Q25 | - |
| 7.7 | 3G radio access standards (EDGE/UWC-136, CDMA options, TD-SCDMA) and migration paths | - | Q25 | - |
| 7.8 | CDMA in 3G: reuse 1, soft capacity, cell breathing | Q27 | - | Q26 |
| 7.9 | Power control and near-far | Q27 | - | Q26 |
| 7.10 | RAKE receiver | Q27 | - | Q26 |
| 7.11 | Soft handover | Q27 | - | Q26 |
| 7.12 | Carrier widths 5 MHz vs 1.25 MHz vs 200 kHz (4x, 25x) | Q27 | - | Q28 |
| 7.13 | EDGE (3 bits/symbol, link adaptation, 2.75G) | - | Q26 | - |
| 7.14 | cdma2000 | - | Q26 | - |
| 7.15 | WCDMA | - | Q26 | - |
| 7.16 | UMTS architecture: Node-B, RNC, UTRAN, Uu/Iub/Iur/Iu | Q28 | - | Q27 |
| 7.17 | Release 99 (2000): CS and PS domains, Iu-cs/Iu-ps | Q28 | - | - |
| 7.18 | Release 4 (2001): MSC server + MGW | Q28 | - | Q27 |
| 7.19 | Release 5 (2002): IMS, CSCF, SIP, HSS | - | Q27 | - |
| 7.20 | HSDPA: adaptive modulation/coding, fast scheduling, hybrid ARQ, shared channel | - | Q27 | - |
| 7.21 | Release 6: HSUPA, HSPA, MBMS | - | Q27 | - |
| 7.22 | Release 7: HSPA+ (MIMO, ~42 Mbit/s) | - | Q27 | - |
| 7.23 | UMTS evolution path; why CDMA -> OFDMA | - | - | Q27 |
| 7.24 | GSM to UMTS migration: common core vs independent | - | Q28 | - |
| 7.25 | Discussion: pattern of generations, design factors, drivers to 4G/5G | - | Q28 | Q28 |

## Chapter 8 - LTE and LTE-Advanced (`07-lte-and-lte-advanced.tex`, Q29-Q32)

| ID | Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|---|
| 8.1 | Evolution, 3GPP, LTE vs WiMAX, 3.95G, Releases 8/10/11/12 | Q29 | - | - |
| 8.2 | IMT-Advanced requirements (six) | Q29 | - | - |
| 8.3 | From 3G to 4G (OFDMA/MIMO, 1.4-20 MHz, IP, flat, VoLTE) | Q29 | - | - |
| 8.4 | Performance requirements (100/50 Mbit/s, 1 Gbit/s, 5/30 bit/s/Hz, delays, mobility); three ways to raise capacity | Q29 | - | Q29 |
| 8.5 | eNodeB, removal of RNC, flat architecture, no soft handover | Q30 | - | Q32 |
| 8.6 | EPS: RAN/CN, E-UTRAN/EPC, design principles, functions | Q30 | - | Q32 |
| 8.7 | EPC entities: MME, SGW, PGW, HSS | Q30 | - | Q32 |
| 8.8 | S1-MME, S1-U, X2; control/user separation; many-to-many | Q30 | - | Q32 |
| 8.9 | Bearers: EPS bearer, QCI, SDF, three segments | Q31 | - | Q31 |
| 8.10 | GBR vs non-GBR, default bearer, admission | Q31 | - | Q31 |
| 8.11 | Bearer management: QCI treatment, ARP, GBR/MBR | Q31 | - | Q31 |
| 8.12 | Mobility: X2 and S1 handover | Q31 | - | Q32 |
| 8.13 | Inter-cell interference coordination (ICIC) | Q31 | - | - |
| 8.14 | Protocol layers: RRC (idle/connected), PDCP, RLC, MAC, PHY | - | Q29 | - |
| 8.15 | H-ARQ vs ARQ (two-level retransmission) | - | Q29 | - |
| 8.16 | User-plane stack: GTP-U, interfaces, tunnels | - | Q30 | - |
| 8.17 | Control-plane stack: NAS, S1-AP, SCTP; AS/NAS | - | Q30 | - |
| 8.18 | OFDMA: 15 kHz, 66.7 us, cyclic prefix | Q32 | - | - |
| 8.19 | SC-FDMA (PAPR) | Q32 | - | - |
| 8.20 | FDD frame: slot 0.5 ms, subframe/TTI 1 ms, frame 10 ms; normal/extended CP (7/6, 14%) | Q32 | - | - |
| 8.21 | TDD frame and special subframe, guard period | - | Q31 | - |
| 8.22 | Resource blocks: 12 x 15 kHz = 180 kHz, 84/72 REs, 100 RBs in 20 MHz | Q32 | Q31 | - |
| 8.23 | Channel-dependent scheduling, multiuser diversity, fairness | - | Q31 | - |
| 8.24 | MIMO (multiplexing, diversity, beamforming; 4x4 / 8x8) | - | Q31 | - |
| 8.25 | PDCCH, QPSK/16QAM/64QAM, CQI, 10% BLER | - | Q31 | - |
| 8.26 | Power-on procedure (7 steps), idle state | - | Q32 | - |
| 8.27 | Carrier aggregation (5 x 20 MHz, 3 ways) | - | - | Q29 |
| 8.28 | Enhanced MIMO (8x8, MU-MIMO up to 4) | - | - | Q29 |
| 8.29 | Relay nodes | - | - | Q30 |
| 8.30 | Heterogeneous networks, small cells, femtocell, macro | - | - | Q30 |
| 8.31 | CoMP (3 modes), eICIC | - | - | Q30 |
| 8.32 | Other LTE-A enhancements | - | - | Q30 |
| 8.33 | VoLTE, CSFB, IMS, GSMA, RCS | - | - | Q31 |

## Chapter 9 - 5G (`08-5g.tex`, Q33-Q36)

| ID | Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|---|
| 9.1 | Introduction (two new questions, beyond 5G) | Q33 | - | - |
| 9.2 | 5G drivers: more data, more devices, instant response | Q33 | - | - |
| 9.3 | Business pressures (energy, cost, new revenue); what 5G must deliver | Q33 | - | Q36 |
| 9.4 | IMT-Advanced vs IMT-2020: eight indicators and targets | Q34 | - | Q33 |
| 9.5 | eMBB, mMTC, URLLC | Q34 | - | Q33 |
| 9.6 | Conflicts between scenarios (triangle), slicing need | Q34 | - | Q33 |
| 9.7 | RAT goals; NR numerology, mini-slots, no always-on signals | - | Q33 | - |
| 9.8 | HetNets: multi-tier vs multi-RAT | - | Q33 | - |
| 9.9 | Hyperdense small cells; capacity formula n W log2(1+S/N) | Q35 | Q33 | Q36 |
| 9.10 | Millimetre-wave radio (24 GHz+, properties) | Q35 | - | Q36 |
| 9.11 | Beamforming; mix of bands | Q35 | - | Q36 |
| 9.12 | Massive MIMO | Q35 | - | - |
| 9.13 | Health and environment | - | Q33 | - |
| 9.14 | Standards organisations (3GPP, ITU, ETSI, IEEE, BBF), WRC, 5G-PPP | - | Q34 | - |
| 9.15 | 3GPP releases 15/16/17+ (NSA, SA) | - | Q34 | - |
| 9.16 | 3GPP main topics (PHY, RAN, core) | - | Q34 | - |
| 9.17 | NG-RAN / C-RAN: DU/CU, fronthaul, CPRI, split points | - | Q35 | - |
| 9.18 | RAN/core combinations: options 1, 2, 3, 4, 7; NSA/SA | - | Q35 | - |
| 9.19 | EPC vs 5GC; CUPS (Rel-14); PCRF | Q36 | - | Q35 |
| 9.20 | SBA functions (AMF, SMF, UPF, AUSF/UDM, PCF, NSSF, NEF, NRF, AF, SMSF) | Q36 | - | Q35 |
| 9.21 | SBA properties | Q36 | - | Q35 |
| 9.22 | Network slicing | - | Q36 | - |
| 9.23 | Slicing and verticals (MVNO, eHealth, automotive, media; 3-slice example) | - | Q36 | - |
| 9.24 | Private 5G: dedicated/secure/optimized, vs Wi-Fi | - | - | Q34 |
| 9.25 | Private 5G: integrated vs independent; four deployment options | - | - | Q34 |


## Independent verification (second pass)

Method: all nine note files were read in full and an item-level checklist (concepts, standards, parameters, formulas, tables, worked examples) was compared with the question texts and the model answers of all three sets. The 234 topics above are all asked. The topics that were once called "folded into compound questions" are asked explicitly: first Fresnel zone (Set 3 Q2), tethering (Set 3 Q7), ISM interference list (Set 3 Q7), MBSS and QBSS names (Set 1 Q6, "name the other two service sets").

Gaps found and closed by extending existing questions and answers (numbering and 4 questions per chapter unchanged):

| Topic | Where added |
|---|---|
| 1.3 four wave parameters, generation by moving charges, vacuum; 1.5 named radio bands, satellites and fixed links in higher microwave bands | Set 3 Q1 |
| 1.7 allocation chart and why a phone lacks bands abroad | Set 1 Q3 |
| 1.9/1.10 sphere dilution (no absorption in free space), dB of ratios 2, 10, 1000 | Set 1 Q2 |
| 1.11 Doppler problem for narrow channels | Set 2 Q1 |
| 1.16/1.17 30 dB and 3000 Hz examples, Shannon as ceiling | Set 2 Q2 |
| 1.20 bit stream 10 01 11 00 with M = 4 | Set 2 Q3 |
| 1.24/1.28 why hexagons, why not page every cell | Set 3 Q3 |
| 2.1 WLAN and Wi-Fi definition, places of use | Set 1 Q5 |
| 2.5 meaning of ISM | Set 3 Q7 |
| 2.19 flags Type/Subtype, More data, Order | Set 1 Q8 |
| 3.16 Smart Bluetooth name and BR/EDR | Set 1 Q11 |
| 3.21 advertising channels 37, 38, 39 in turn | Set 2 Q12 |
| 3.27/3.28 I/O capabilities that decide the pairing method | Set 3 Q10 |
| 4.3 node cycle (acquisition, processing, communication) | Set 1 Q13 |
| 4.14 PHY packet fields | Set 3 Q14 |
| 4.18 coordinator to coordinator with a superframe | Set 2 Q13 |
| 5.4 origin of CSS (military and space) | Set 1 Q18 |
| 6.11 location-area size compromise | Set 1 Q23 |
| 7.3 satellite bands next to the 3G spectrum | Set 3 Q25 |
| 9.1 "beyond 5G" | Set 1 Q33 |

Errors fixed:

- Set 2 Q18: "20 dB is a factor of 10 in power" was wrong (factor 100 in power; the range factor 10 comes from the r^-2 law). Corrected.
- Set 3 Q15: the RREQ copies reaching D were incomplete (a cost-4 copy exists if C forwards the cost-3 copy first). Completed.
- Set 1 Q8: 300-byte fragment error probability is 21.3%; the notes round to 22%. Both are now stated.

Values beyond the notes, now labelled as derived or assumed in the model answers: AMPS 833 channels (25 MHz / 30 kHz, upper bound; notes use 395 voice channels) in Set 1 Q22; GSM 124 carriers (125 minus guard) in Set 1 Q24; 20 Gbit/s 5G peak from an assumed 1 Gbit/s 4G peak in Set 1 Q34; 26-frame multiframe of about 120 ms in Set 2 Q23; 66.7 us round trip at 10 km in Set 2 Q31; free-space range factor 10 for 20 dB in Set 2 Q18 and Set 3 Q18; 10 bit/s/Hz average of LTE-A (notes: 30 peak) in Set 3 Q29; 100 times more antenna elements at 24 GHz in Set 3 Q36; LoRa airtime inputs (1.5 s, 50 ms) in Set 2 Q17 and airtime scaling with symbol time in Set 3 Q20; illustrative backoff counts, link costs and loss probabilities in Set 3 Q8, Q15, Q17.

Recomputed and confirmed: FSPL (900 MHz, 2 km: 97.5 dB; 5 GHz, 100 m: 86.4 dB; 28 GHz vs 2.4 GHz: +21.3 dB; 868 MHz vs 2.4 GHz: 8.8 dB), Doppler (200 Hz), delays and ISI ratios, Shannon and Nyquist values, CDMA despreading (+4 and -4), fragmentation probabilities, 802.15.4 times (4.06 ms, 25.4 ms, 50.8 ms), SO/BO (30 ms, 240 ms, 12.5%, 3.1%, 245.76 s), BLE energy (45 uJ, 60 uJ, 21 and 16.2 million transactions, 41 and 31 years), Sigfox (10.3 min, 1680 bytes, 420 tx, 0.001), LoRa SF steps (x32, x8, 2.5 dB each), duty cycle (36 s/h, 24 and 720 messages), GSM burst (156.25 bits, 3.69 us, 30 us, 4.6 km, 33.9 kbit/s), HSCSD 38.4 kbit/s, LTE RBs (84/72 REs, 180 kHz, 100 RBs, 90%, 504 bits), 5G capacity (2.66, 5.33, 3.06, 11.07 Gbit/s).
