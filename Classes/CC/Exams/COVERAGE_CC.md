# Coverage map - CC Exams 2B (Understanding)

Each table maps every topic of the study notes (Latex/Sections/*.tex) to the question numbers (Q1-Q40) of Set 1, Set 2 and Set 3. Chapter numbers follow the exam chapter headings (Chapter 9 = PGP and SSH, Chapter 10 = Wireless networks I).


## Chapter 1 - Introduction

| Ref | Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|---|
| 1.1 | Course scope; definition of communication | Q1 | - | Q4 |
| 1.2 | Cybersecurity definitions (NIST, common); limits; vulnerability, threat, risk | Q1 | - | Q4 |
| 1.3 | Assets and the CIA triad | Q1 | - | - |
| 1.4 | Confidentiality (data confidentiality vs privacy; challenges) | Q2 | - | - |
| 1.5 | Integrity (data vs system integrity; challenges) | Q2 | - | Q2 |
| 1.6 | Availability (challenges; data vs system availability) and independence of CIA properties (encryption vs signature) | Q3 | - | Q2 |
| 1.7 | CIA trade-offs (business-critical vs safety-critical; hospital example) | Q3 | - | - |
| 1.8 | AAA: authentication, authorization, accounting/nonrepudiation | - | Q1 | - |
| 1.9 | Access control (centralized, single point of failure) | - | Q1 | - |
| 1.10 | Browser protections (HTTPS, QUIC, X25519MLKEM768, AES_128_GCM, certificate, resources) | Q4 | - | Q3 |
| 1.11 | DNS insecurity and DNSSEC properties (origin authentication, integrity) | Q4 | - | Q3 |
| 1.12 | E-mail security: STARTTLS, S/MIME, PGP, SPF, DKIM, DMARC | - | Q2 | Q3 |
| 1.13 | Attack terminology (attack, attack surface, passive, active, internal, external) | - | Q3 | - |
| 1.14 | Passive attacks: sniffing (named explicitly), Harvest Now Decrypt Later, traffic analysis | - | Q3 | - |
| 1.15 | DoS, DDoS, botnets | - | Q4 | - |
| 1.16 | Data exfiltration, masquerade, replay | - | - | Q1 |
| 1.17 | MitM, injection, ransomware, session hijacking, APTs | - | - | Q1 |
| 1.18 | Cloudflare hyper-volumetric DDoS statistics | - | Q4 | - |

## Chapter 2 - Security in the OSI model and history of encryption

| Ref | Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|---|
| 2.1 | OSI vs TCP/IP layers table (OSI layer functions and TCP/IP protocol lists in Set 1 Q5) | Q5 | - | Q7 |
| 2.2 | Security per layer (HTTPS, TLS/QUIC, IPsec/VPN, 802.1X) and scope of protection | Q5, Q6 | - | Q7 |
| 2.3 | Examples: Instagram (VPN pointless) and organization VPN | Q6 | - | - |
| 2.4 | Cryptology, cryptography, cryptanalysis, Kerckhoffs's principle | Q7 | - | Q8 |
| 2.5 | Notation Gen/E/D, symmetric vs asymmetric cipher, protocol | Q7 | - | Q8 |
| 2.6 | Public key encryption, key count, padlock analogy, hybrid use | - | Q5 | - |
| 2.7 | Digital signatures vs MAC | - | Q5 | - |
| 2.8 | Caesar cipher | Q7 | - | - |
| 2.9 | Shift cipher, key space, 2^70 threshold | - | Q6 | - |
| 2.10 | Mono-alphabetic substitution, 26!, frequency analysis | - | Q6 | - |
| 2.11 | Enigma machine | - | - | Q5 |
| 2.12 | TLS overview: Record protocol and management protocols | Q8 | - | Q8 |
| 2.13 | TLS connections and sessions, resumption | - | Q7 | - |
| 2.14 | TLS session state | - | Q7 | - |
| 2.15 | TLS connection state (per-direction keys, IV, sequence numbers) | - | Q7 | - |
| 2.16 | TLS Record Protocol steps, CRIME, TLS 1.3 AE | - | Q8 | - |
| 2.17 | TLS 1.3 handshake phases/messages, CertificateVerify, Finished, forward secrecy, braces/asterisk and traffic secrets | Q8 | - | - |
| 2.18 | TLS versions | - | - | Q6 |
| 2.19 | openssl s_client example (all server and client message lengths, ChangeCipherSpec, NewSessionTicket, header labels) | - | - | Q6 |

## Chapter 3 - Symmetric cryptography

| Ref | Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|---|
| 3.1 | Symmetric basics: block vs stream, key distribution, n^2 keys | Q9 | - | - |
| 3.2 | Substitution and transposition | Q9 | - | Q11 |
| 3.3 | Mono/polyalphabetic and Vigenere cipher (example, attack) | Q9 | - | Q11 |
| 3.4 | One-time pad (perfect secrecy, reuse, no integrity, practical problems) | Q10 | - | - |
| 3.5 | Rail fence and matrix transposition (Stallings example computed in Set 2 Q9) | - | Q9 | Q11 |
| 3.6 | Stream ciphers (keystream, RC4/WEP, nonce reuse) | - | Q9 | Q10 |
| 3.7 | Block cipher basics, diffusion, confusion, avalanche | - | Q10 | - |
| 3.8 | Feistel structure and design parameters | - | Q10 | - |
| 3.9 | Modes of operation: IV, properties, error recovery/propagation (Set 3 Q12 separates what the notes state from standard analysis) | Q11 | - | Q12 |
| 3.10 | ECB | Q11 | - | - |
| 3.11 | CBC | Q11 | - | Q12 |
| 3.12 | CFB | - | Q11 | - |
| 3.13 | OFB | - | Q11 | Q12 |
| 3.14 | CTR | - | Q11 | Q12 |
| 3.15 | Modes lack integrity; GCM | - | Q11 | - |
| 3.16 | DES | - | Q12 | - |
| 3.17 | 3DES, meet-in-the-middle, birthday limit of 64-bit blocks | - | Q12 | - |
| 3.18 | AES structure (rounds, state, S-box row/column, selection criteria, SubBytes, ShiftRows, MixColumns, AddRoundKey) | Q12 | - | - |
| 3.19 | AES security and cipher suite example (LinkedIn) | Q12 | - | - |
| 3.20 | Other block ciphers (IDEA, TEA, Serpent, Twofish, Camellia, CAST, RC6) | - | - | Q9 |
| 3.21 | Other stream ciphers (Salsa20, ChaCha20, SNOW, Trivium, A5, RC4); Instagram suite | - | - | Q10 |

## Chapter 4 - Hash functions, MACs and authenticated encryption

| Ref | Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|---|
| 4.1 | Hash function definition, one-way, collision-free | Q13 | - | Q13 |
| 4.2 | Uses of hashes (passwords/salt, IDS, key generation) | Q13 | - | Q13 |
| 4.3 | Integrity, Calvin attack, digital signature formulas | Q13 | - | - |
| 4.4 | Security requirements (weak/strong, preimage counting) | Q14 | - | Q14 |
| 4.5 | Attacks: brute force/birthday, cryptanalytic | Q14 | - | Q14 |
| 4.6 | Iterated hashes, Merkle-Damgard, length extension | - | Q13 | Q14 |
| 4.7 | MD5 | - | Q13 | - |
| 4.8 | SHA-1, SHA-2, SHA-3 (sponge) | - | Q13 | Q16 |
| 4.9 | SHA-512 procedure (padding, length, buffer, 80 rounds) | - | Q14 | Q16 |
| 4.10 | Three authenticator functions; MAC definition, requirements, security (min(k,n)), replay | Q15 | Q15 | - |
| 4.11 | HMAC | Q15 | - | - |
| 4.12 | CBC-MAC and CMAC | - | Q15 | - |
| 4.13 | Other hash functions (BLAKE2, BLAKE3, Whirlpool) | - | Q15 | - |
| 4.14 | Authenticated encryption: three orders, encrypt-then-MAC recommended, padding oracle | Q16 | - | Q15 |
| 4.15 | Encrypt-and-MAC, MAC-then-encrypt, encrypt-then-MAC examples (SSH, CCM/BLE, IPsec, GCM) | Q16 | - | Q15 |
| 4.16 | AEAD and associated data formulas | Q16 | - | - |
| 4.17 | AEAD algorithms (GCM, CCM, OCB, SIV, ChaCha20-Poly1305) | - | Q16 | - |
| 4.18 | Considerations: TLS 1.3 all AEAD, attack surface | - | Q16 | Q16 |

## Chapter 5 - Asymmetric cryptography

| Ref | Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|---|
| 5.1 | One-way and trapdoor functions, hard problems, inventors | Q17 | - | - |
| 5.2 | Keys, applications, terminology (certificate, PKI) | Q17 | - | - |
| 5.3 | Symmetric vs asymmetric comparison table | Q17 | - | - |
| 5.4 | Why asymmetric cryptography exists (Diffie-Hellman 1976, key distribution, signatures) | Q17 | - | Q20 |
| 5.5 | Ways to use the keys (secrecy, authentication, both) | Q18 | - | - |
| 5.6 | Six requirements of a public-key cryptosystem | Q18 | - | - |
| 5.7 | Categories of application and algorithm table | Q18 | - | Q18 |
| 5.8 | Mathematical background (primes, mod, gcd, inverse, discrete log) | - | Q17 | - |
| 5.9 | RSA overview (1977, MIT), Euler's totient (phi(1), phi(4), phi(9), phi(15)) | Q19 | Q17 | - |
| 5.10 | RSA key generation | Q19 | - | Q19 |
| 5.11 | RSA encryption/decryption, correctness, e=65537, textbook RSA weaknesses | - | Q18 | Q19 |
| 5.12 | RSA worked example | Q19 | - | Q19 |
| 5.13 | Attacks on RSA | - | Q18 | - |
| 5.14 | ECC overview (three properties) and key sizes | - | Q19 | - |
| 5.15 | Curve equation, group condition and five group properties, point addition | - | Q19 | - |
| 5.16 | ECDLP, kP, RSA/DH vs ECC correspondence | - | Q19 | - |
| 5.17 | Curve families (Z_p, GF(2^m)), standards, Curve25519/448, openssl ecparam | - | Q20 | - |
| 5.18 | Diffie-Hellman algorithm | Q20 | - | Q20 |
| 5.19 | DH examples (q=17 of the notes, others), MitM, forward secrecy | Q20 | - | Q20 |
| 5.20 | ECDH | - | Q20 | Q20 |
| 5.21 | ElGamal | - | - | Q17 |
| 5.22 | DSA and the role of k | - | - | Q17 |
| 5.23 | ECDSA and EdDSA | - | - | Q17 |
| 5.24 | Public-key cryptography in practice (Instagram certificate chain) | - | - | Q18 |

## Chapter 6 - PQC and PKI

| Ref | Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|---|
| 6.1 | Why PQC is necessary, HNDL, crypto agility | Q21 | - | Q23 |
| 6.2 | Shor's and Grover's algorithms | Q21 | - | Q23 |
| 6.3 | Hard problem families (lattice, hash, code, multivariate, isogeny) | Q22 | - | Q24 |
| 6.4 | Security categories (NIST SP 800-57) | Q22 | - | Q23 |
| 6.5 | KEM concept | - | Q21 | - |
| 6.6 | PQC standards and candidates, hybrid mode, X25519MLKEM768, libraries | - | Q21 | Q24 |
| 6.7 | PKI problem: MitM on public keys; out-of-band, web of trust, PKI | Q23 | - | Q24 |
| 6.8 | PKI in practice (universal, enterprise, bank); identifiers | Q23 | - | - |
| 6.9 | PKI components | - | Q22 | - |
| 6.10 | PKI architectures (hierarchical, mesh, bridge), border directory | - | Q22 | - |
| 6.11 | Multilevel certificates, chain verification, Let's Encrypt chain | - | Q23 | - |
| 6.12 | Registration, expiration, CA/RA | - | Q23 | - |
| 6.13 | Revocation methods | - | - | Q21 |
| 6.14 | X.509 fields | Q24 | - | - |
| 6.15 | X.509 extensions (basic constraints, SAN, critical) | Q24 | - | - |
| 6.16 | Certificate examples (Let's Encrypt, Instagram), Certificate Transparency | Q24 | - | - |
| 6.17 | CRL fields | - | - | Q21 |
| 6.18 | OCSP and stapling | - | Q24 | - |
| 6.19 | ACME and challenges | - | Q24 | - |
| 6.20 | Sub-CA restrictions, self-signed certificate | - | - | Q22 |
| 6.21 | Life of a key | - | - | Q22 |

## Chapter 7 - Applications

| Ref | Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|---|
| 7.1 | Role of cryptography; why systems fail | Q25 | - | Q28 |
| 7.2 | Strong authentication, MFA | Q25 | - | Q27 |
| 7.3 | Multi-channel authentication (OTP, SMS) | Q25 | - | - |
| 7.4 | Cryptographically secured authentication, passkeys | Q26 | - | Q27 |
| 7.5 | Tamperproof hardware, OTP tokens, challenge-response tokens | Q26 | - | Q27 |
| 7.6 | Device encryption | - | Q25 | - |
| 7.7 | Digital signatures (properties, generation/verification, legal value, applications, code signing) | - | Q25 | - |
| 7.8 | Content encryption, physical access | - | Q26 | - |
| 7.9 | Identity federations (SAML, OIDC) | - | Q26 | - |
| 7.10 | IPsec (benefits, SA/SAD/SPD/IKE/ESP) | Q27 | - | - |
| 7.11 | IPsec transport and tunnel modes | Q27 | - | - |
| 7.12 | SSL/TLS in applications (phases, uses, pitfalls) | - | Q27 | Q28 |
| 7.13 | Secure Shell (security, authentication, applications) | - | Q27 | - |
| 7.14 | Network link encryption | - | - | Q25 |
| 7.15 | Virtual Private Networks | - | - | Q25 |
| 7.16 | Wireless: WEP/WPA/WPA2/WPA3, personal/enterprise | - | - | Q26 |
| 7.17 | Cellular (GSM) and Bluetooth security | - | - | Q26 |
| 7.18 | DNSSEC (ZSK, KSK, trust chain) | Q28 | - | - |
| 7.19 | Cloud model (NIST characteristics, service/deployment models, actors) | - | Q28 | - |
| 7.20 | Cloud risks, data protection, Security as a Service | - | Q28 | Q28 |
| 7.21 | Conclusion lessons | - | Q28 | Q28 |

## Chapter 8 - Blockchain, DNS and DNSSEC

| Ref | Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|---|
| 8.1 | Ledgers and TTP | Q29 | - | - |
| 8.2 | Blockchain properties, double spending | Q29 | - | - |
| 8.3 | Immutability and trust mechanisms (signatures, hash links, consensus) | Q29 | - | Q31 |
| 8.4 | Block structure, chaining, Merkle tree, magic number | Q30 | - | Q31 |
| 8.5 | Proof of work, forks, 51% attack, proof of stake | Q30 | - | Q31 |
| 8.6 | Blockchain types | - | Q29 | - |
| 8.7 | When to use a blockchain (flowchart) | - | Q29 | - |
| 8.8 | Smart contracts (oracle, example) | - | Q30 | - |
| 8.9 | Summary, limits and business impact of blockchain | - | Q30 | - |
| 8.10 | DNS structure (zones, root, TLD, FQDN, hosts file, MX/A/CNAME use by MTA and browser) | Q31 | - | Q32 |
| 8.11 | Name resolution, root servers, caching | Q31 | - | Q32 |
| 8.12 | DNS protocol, port, resource records, cache poisoning | - | Q31 | Q32 |
| 8.13 | DNSSEC operation, RFCs, RRset, trust anchor | - | Q31 | - |
| 8.14 | DNSSEC records DNSKEY, RRSIG, NSEC, DS, NSEC3 | Q32 | - | Q30 |
| 8.15 | DNSSEC keys (KSK, ZSK, CSK) and signed zone example | Q32 | - | Q32 |
| 8.16 | TSIG | - | Q32 | - |
| 8.17 | DNS over TLS | - | Q32 | - |
| 8.18 | DNS over QUIC | - | - | Q29 |
| 8.19 | DNS over HTTPS | - | - | Q29 |
| 8.20 | DANE and TLSA | - | - | Q30 |

## Chapter 9 - PGP and SSH

| Ref | Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|---|
| 9.1 | PGP hybrid operation | Q33 | Q36 | - |
| 9.2 | PGP history, OpenPGP standards, GnuPG | Q34 | - | Q36 |
| 9.3 | Web of trust | Q33 | - | Q36 |
| 9.4 | PGP vs S/MIME, NIST SP 800-177, no forward secrecy, revocation | Q34 | Q36 | - |
| 9.5 | Obtaining public keys (OPENPGPKEY, key servers) | Q34 | Q36 | - |
| 9.6 | SSH overview (SSH1/SSH2, applications) | Q35 | - | Q33 |
| 9.7 | SSH protocol stack (three protocols, RFCs) | Q35 | - | Q36 |
| 9.8 | SSH transport: host keys, DH, trust on first use, trust models | Q35 | - | Q33 |
| 9.9 | SSH packet format | - | Q33 | Q35 |
| 9.10 | SSH cryptographic algorithms (quantum-safe, ChaCha20-Poly1305) | - | Q33 | Q36 |
| 9.11 | SSH authentication methods | - | Q34 | Q35 |
| 9.12 | SSH Connection Protocol (channels, flow control, messages) | - | Q34 | Q35 |
| 9.13 | Channel types: session, X11 | - | Q35 | - |
| 9.14 | Local port forwarding | Q36 | - | Q34 |
| 9.15 | Remote port forwarding | - | Q35 | Q34 |

## Chapter 10 - Wireless networks I

| Ref | Topic | Set 1 | Set 2 | Set 3 |
|---|---|---|---|---|
| 10.1 | Why wireless is riskier; components | Q37 | - | Q37 |
| 10.2 | Wireless threats | Q37 | - | Q37 |
| 10.3 | Securing wireless transmissions (signal hiding, encryption) | Q38 | - | - |
| 10.4 | Securing access points (802.1X) | Q38 | - | - |
| 10.5 | Wi-Fi Alliance and generations | Q38 | - | Q40 |
| 10.6 | WPA2/WPA3 certifications, SAE | - | Q37 | - |
| 10.7 | 802.11 history (1990 working group) and protocol stack | - | Q38 | - |
| 10.8 | BSS, ESS, distribution and integration services | - | Q38 | Q39 |
| 10.9 | Association-related services and transitions | - | Q38 | Q39 |
| 10.10 | 802.1X entities, ports, EAPOL/RADIUS | Q39 | - | Q39 |
| 10.11 | 802.11i: WEP, WPA, RSN; five phases | - | Q39 | - |
| 10.12 | Key hierarchies (PMK, PTK, GTK) | Q40 | - | Q38 |
| 10.13 | Four-way handshake and group key handshake | Q40 | - | Q38 |
| 10.14 | TKIP vs CCMP | - | Q39 | - |
| 10.15 | WPA3 modes, WIFI URI, privacy extensions | - | Q37 | - |
| 10.16 | EAP | Q39 | - | Q40 |
| 10.17 | EAP methods | - | Q40 | Q40 |
| 10.18 | RADIUS | Q39 | - | Q40 |
| 10.19 | hostapd (Wi-Fi in Linux) | - | Q40 | Q40 |

Total topics: 196 (map above); all covered at least once after the independent verification below.

## Independent verification (second pass)

An independent reader re-read all ten sections and the three exams, built a finer checklist and recomputed every calculation.

Calculations re-checked and correct: Vigenere attack/bad and crypto/badbad, Caesar begin, shift hello k=7, rail fence, AES-CBC 1000 bytes = 63 blocks, 13 round keys for 192-bit, hash preimage counts, SHA-512 padding for 1000/895/896/2^23 bits, Cloudflare totals and percentages, RSA (p=5, q=11; p=7, q=11; n=33 malleability), DH (q=23, q=11, MitM with X_C=9), curve singularity checks, hex message lengths of the Instagram trace, DES birthday data volume, Merkle and confirmation numbers.

Gaps found and fixed (extra sub-questions and model-answer text): data vs system availability (Set 1 Q3); OSI layer functions and TCP/IP protocol lists (Set 1 Q5); handshake_traffic_secret/application_traffic_secret and asterisk (Set 1 Q8); general polyalphabetic block mapping (Set 1 Q9); S-box row/column and AES selection criteria (Set 1 Q12); three authenticator functions (Set 1 Q15); RSA history and phi(1), phi(4) (Set 1 Q19); DNS use by MTA/browser and the hosts file (Set 1 Q31); sniffing named (Set 2 Q3); matrix transposition example (Set 2 Q9); ECC three properties and five group properties (Set 2 Q19); openssl ecparam (Set 2 Q20); blockchain business impact (Set 2 Q30); 802.11 1990 working group (Set 2 Q38); client-side TLS trace messages (Set 3 Q6); the notes' DH example q=17 (Set 3 Q20).

Hedged: Set 3 Q12 (CBC ciphertext-error behaviour) now states which parts are in the notes and marks the per-mode decryption analysis as standard textbook material beyond the notes.

Note on the notes: the matrix transposition ciphertext in 03-symmetric-cryptography.tex ends ...COIXKLNYPETZ, but reading column 6 of the notes' own matrix gives KNLY (...COIXKNLYPETZ). Set 2 A9 uses the correct value and flags the difference; the notes were not modified.

Deliberately left out: purely stylistic or illustrative remarks (analogies such as the passport, vending machine or paint are only used where relevant), and the per-vendor lists of products in sections 7 (e.g. all PDF viewers), which are covered only by category.
