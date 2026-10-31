# 🏛️ FlagFall: Roots-CTF — Architecture, Data Flow & Challenge Audit Guide

This master technical specification document is designed for all engineering and operations staff working on the **FlagFall / Civilization CTF Platform**. It details the codebase layout, system runtime mechanics, request-response lifecycles, and a rigorous forensic breakdown of all **24 challenges across 8 categories**, including intended solutions, potential competition failures, and unintended bypass/cheating vectors.

---

## 📑 Table of Contents
1. [Platform Overview & Historical Narrative](#1-platform-overview--historical-narrative)
2. [Codebase Architecture & File Catalog](#2-codebase-architecture--file-catalog)
3. [System Runtime & Code Execution Flow](#3-system-runtime--code-execution-flow)
   - [Local Development vs. OCI Production Deployment](#local-vs-production-architecture)
   - [Challenge Synchronization Pipeline (`setup_ctfd.py`)](#challenge-synchronization-pipeline)
4. [Comprehensive Challenge Catalog & Security Audit](#4-comprehensive-challenge-catalog--security-audit)
   - [Track 1: Cryptography (8 Challenges)](#track-1-cryptography)
   - [Track 2: Steganography (4 Challenges)](#track-2-steganography)
   - [Track 3: Forensics (2 Challenges)](#track-3-forensics)
   - [Track 4: Web — Directory Brute-Forcing (4 Challenges)](#track-4-web--directory-brute-forcing)
   - [Track 5: Web — SQL Injection (1 Challenge)](#track-5-web--sql-injection)
   - [Track 6: Web — Insecure Direct Object References (3 Challenges)](#track-6-web--insecure-direct-object-references-idor)
   - [Track 7: Web — Privilege Escalation (2 Challenges)](#track-7-web--privilege-escalation)
   - [Track 8: OSINT — Open Source Intelligence (3 Challenges)](#track-8-osint--open-source-intelligence)
5. [Operational Failure Modes & Cheating Mitigation](#5-operational-failure-modes--cheating-mitigation)

---

## 1. Platform Overview & Historical Narrative

The **FlagFall: Civilization CTF** is a narrative-driven cybersecurity competition platform. The challenges mirror the evolutionary arc of human record-keeping, trust, and technological expansion across 5 distinct historical eras:

1. **Roots**: The dawn of writing, tally sticks, early arithmetic, and physical cipher transmissions.
2. **Settlement**: Property distribution, grain storage ledgers, and early authentication seals.
3. **Empire**: Scaling governance, postal courier routes, and early algorithmic ciphers.
4. **Industry & Information**: Telecommunications, telegraph wires, packet-switched routing, and mathematical cryptography.
5. **Convergence**: Distributed networks, web authentication nodes, token-based identity, and API microservices.

### Platform Topology Summary
- **Scoring Engine**: Customized [CTFd](https://ctfd.io/) instance running on port `8000` (reverse-proxied via Nginx on ports `80` & `443` in production).
- **Interactive Web Challenges**: Distributed cluster of standalone Python/Flask and Node.js/Express microservices occupying ports `5003` through `5014`.
- **Static Downloadable Challenges**: Standalone cryptographic, steganographic, and forensic artifacts distributed via CTFd challenge attachments.

---

## 2. Codebase Architecture & File Catalog

Below is the directory structure detailing every major directory and file across the repository.

```
Roots-CTF/
├── CTFd/                             # Core CTFd platform engine & customization
│   ├── CTFd/                         # CTFd Flask application source (routes, models, forms)
│   ├── conf/                         # Nginx and server configuration templates
│   ├── migrations/                   # Alembic database schema migrations
│   ├── apply_theme.py                # Script to enforce custom Civilization UI theme
│   ├── docker-compose.yml            # Docker deployment configuration for CTFd + Redis + MariaDB
│   ├── Dockerfile                    # Containerization manifest for CTFd server
│   ├── import.py / export.py         # CTFd state serialization utilities
│   ├── live_scoreboard.html          # Customized live scoreboard view
│   ├── requirements.txt / uv.lock    # Python dependencies for the platform
│   └── serve.py                      # CTFd WSGI entrypoint (binds to port 8000)
│
├── Cryptography/                     # 8 Mathematical & Classical Cipher Challenges
│   ├── challenges/                   # Challenge definitions (01 to 08)
│   │   ├── 01-broken-beacon/         # Alternating positional shift cipher
│   │   ├── 02-rendezvous-paris/      # Autokey cipher with known primer
│   │   ├── 03-intercepted-droid/     # Prime modulo affine cipher (GF(37))
│   │   ├── 04-xord-of-damocles/      # Linear Congruential Generator (LCG) PRNG stream cipher
│   │   ├── 05-double-agent-otp/      # Two-Time Pad key reuse (Crib dragging)
│   │   ├── 06-protocol-dh9000/       # Small-prime Diffie-Hellman Discrete Logarithm
│   │   ├── 07-mastermind-vault/      # RSA prime sum leak quadratic factorization
│   │   └── 08-baby-one-round/        # 1-Round SPN block cipher with nibble swapping
│   ├── ctfd_challenges.csv           # Tabular metadata export of crypto challenges
│   ├── setup_ctfd.py                 # REST API automated deployment script for CTFd
│   └── README.md                     # Mathematical notes and challenge summaries
│
├── Steganography/                    # 4 Image-Based Steganography Challenges
│   ├── challenges/
│   │   ├── 01-ancient-archive/       # JPEG End-of-File (0xFF 0xD9) appended payload
│   │   ├── 02-hidden-door/           # Steghide encrypted payload with password riddle
│   │   ├── 03-emperors-permissions/  # BMP administrative permission visual/metadata analysis
│   │   └── 04-pharaohs-code/         # JPEG EXIF metadata hexadecimal encoding
│   ├── setup_ctfd.py                 # CTFd API deployment script
│   └── README.md                     # Steganography challenge notes
│
├── Forensics/                        # 2 Network & System Log Challenges
│   ├── challenges/
│   │   ├── 01-hidden-in-the-access-logs/ # Apache HTTP access log hex fragment parsing
│   │   └── 02-zip-over-the-wire/         # PCAP network capture with noisy HTTP archive stream
│   ├── setup_ctfd.py                 # CTFd API deployment script
│   └── README.md                     # Analysis steps for forensics challenges
│
├── BruteForcing/                     # 4 Web Directory & Extension Fuzzing Challenges
│   ├── landing/app.py                # Portal hub & wordlist download server (Port 5003)
│   ├── challenge1/app.py             # Predictable endpoint discovery (/admin, Port 5004)
│   ├── challenge2/app.py             # Custom wordlist directory discovery (/granary, Port 5005)
│   ├── challenge3/app.py             # Backup archive discovery (/backup/records.zip, Port 5006)
│   ├── challenge4/app.py             # Extension fuzzing challenge (/ledger.old, Port 5007)
│   ├── wordlist.txt / common.txt     # Custom dictionaries provided to contestants
│   ├── extensions.txt                # Extension fuzzing dictionary
│   ├── start_service.sh / run_all.sh # Startup process scripts
│   ├── stop_all.sh                   # Process teardown script
│   └── setup_ctfd.py                 # CTFd API deployment script
│
├── sqSQLInjection/                   # Realistic CyberVault SQL Injection Web App
│   ├── app/
│   │   ├── __init__.py               # Flask application factory
│   │   ├── config.py                 # App environment configurations
│   │   ├── db.py                     # SQLite WAL-mode connection manager & schema seed
│   │   ├── routes/                   # Application endpoints
│   │   │   ├── main.py               # Landing page routes
│   │   │   ├── auth.py               # Vulnerable authentication & reset handlers
│   │   │   ├── archive.py            # Vault records & investigation log views
│   │   │   ├── repair.py             # Educational code remediation interface
│   │   │   └── api.py                # Public and private API endpoints
│   │   ├── static/                   # CSS styling and retro CRT terminal emulator JS
│   │   └── templates/                # Jinja2 views (index, login, vault, repair, etc.)
│   ├── data/cybervault.db            # SQLite database instance
│   ├── server.py / wsgi.py           # Server runner (Port 5008)
│   ├── tests/                        # Comprehensive Pytest challenge verification suite
│   ├── locustfile.py                 # Locust load-testing script for concurrent stress testing
│   ├── start_service.sh              # Bash execution wrapper
│   └── setup_ctfd.py                 # CTFd challenge sync script
│
├── IDOR/                             # 3 Insecure Direct Object Reference Node.js Services
│   ├── challenge1/server.js          # Mass Assignment via Object.assign() (Port 5009)
│   ├── challenge2/servertwo.js        # Predictable UUID leak in frontend script (Port 5010)
│   ├── challenge3/serverthree.js      # Parameter tampering & Rickroll decoy modal (Port 5011)
│   ├── start_service.sh              # Launcher for ports 5009, 5010, 5011
│   └── setup_ctfd.py                 # CTFd sync script
│
├── Privilege_escalation/             # 2 Token & Session Tampering Node.js Services
│   ├── challenge1/privesc_one.js     # Base64 serialized cookie role manipulation (Port 5012)
│   ├── challenge2/privesc_stateless_json.js # JWT alg: 'none' signature bypass (Port 5013)
│   ├── start_service.sh              # Launcher for ports 5012, 5013
│   └── setup_ctfd.py                 # CTFd sync script
│
├── OSINT/                            # 3 Open Source Intelligence Challenges
│   ├── challenges/
│   │   ├── 01-the-nexus-breakout/    # Startup digital footprint recovery (Port 5014)
│   │   ├── 02-the-royal-hearth/      # Restaurant geolocation challenge (evidence.png)
│   │   └── 03-the-phantom-commit/    # GitHub historical commit log trace
│   ├── start_service.sh              # Service runner for port 5014
│   ├── solve.py                      # Automated solver for the web portal
│   └── setup_ctfd.py                 # CTFd sync script
│
├── DOCS/                             # Engineering & onboarding documentation
│   ├── DATA_FLOW_AND_CHALLENGES.md   # This comprehensive architectural & challenge audit
│   └── LOCAL_SETUP.md                # Local workstation environment setup instructions
│
├── CIVILIZATION_Storyline_and_Logo_Concepts.md # Narrative lore, briefing scripts, era taglines
├── setup_duckdns_oci.sh              # Automated production VM installer (OCI + Let's Encrypt)
├── start.sh / start.bat              # 1-Click CTFd launcher scripts for Unix and Windows
└── README.md                         # Repository index and quick-start reference
```

---

## 3. System Runtime & Code Execution Flow

### Local vs. Production Architecture

```mermaid
flowchart TD
    subgraph Client ["Participant Web Browser / CLI Tools"]
        Browser["User Browser"]
        AttackerTools["Security Tools (curl, ffuf, burp, python)"]
    end

    subgraph Production ["Production OCI Ubuntu VM (130.210.16.115)"]
        Nginx["Nginx Reverse Proxy (:80, :443 SSL)\nflagfallctf.duckdns.org"]
        CTFd["CTFd Core Scoring Engine (:8000)\n(Gunicorn / WSGI)"]
        
        subgraph Services ["Challenge Cluster (Managed by Systemd)"]
            BF_Portal["Brute-Force Portal (:5003)"]
            BF_Challs["Brute-Force Challs (:5004 - :5007)"]
            SQLi_Chall["CyberVault SQLi (:5008)"]
            IDOR_Challs["IDOR Nodes (:5009 - :5011)"]
            PrivEsc_Challs["PrivEsc Nodes (:5012 - :5013)"]
            OSINT_Portal["NexusVibe OSINT (:5014)"]
        end
    end

    Browser -->|HTTPS :443| Nginx
    Nginx -->|Proxy Pass :8000| CTFd
    
    AttackerTools -->|Direct HTTP :5003-:5007| BF_Portal & BF_Challs
    AttackerTools -->|Direct HTTP :5008| SQLi_Chall
    AttackerTools -->|Direct HTTP :5009-:5011| IDOR_Challs
    AttackerTools -->|Direct HTTP :5012-:5013| PrivEsc_Challs
    AttackerTools -->|Direct HTTP :5014| OSINT_Portal
```

1. **Scoring Ingress**:
   - In production, incoming contestant traffic hits **Nginx** over port `443` (secured via Certbot Let's Encrypt certificates).
   - Nginx forwards requests to CTFd running at `http://127.0.0.1:8000`.
   - CTFd manages session cookies, team rankings, flag submissions, hint unlocks, and dynamic scoring curves.

2. **Target Service Ingress**:
   - The live target services run outside the Nginx proxy and listen directly on public TCP ports `5003` through `5014`.
   - In Oracle Cloud Infrastructure (OCI), Security List Ingress Rules and iptables/UFW allow inbound TCP packets on ports `80`, `443`, and `5003:5014`.
   - Each web target runs as an isolated daemon process or systemd unit.

3. **Concurrency & Threading**:
   - **Flask services** (`sqSQLInjection`, `BruteForcing`): Run with multi-threading enabled (`app.run(threaded=True)` or Gunicorn workers). The SQLi service configures SQLite with `PRAGMA journal_mode = WAL;` and a 5000ms busy timeout to prevent write locks during high concurrency.
   - **Node.js services** (`IDOR`, `Privilege_escalation`): Utilize the Node event loop for asynchronous, non-blocking I/O.

### Challenge Synchronization Pipeline

Each category folder contains a `setup_ctfd.py` script. These scripts interface with the CTFd REST API to automate tournament setup:

```mermaid
sequenceDiagram
    autonumber
    actor Admin as CTF Organizer
    participant Script as Category setup_ctfd.py
    participant API as CTFd REST API (/api/v1)
    participant DB as CTFd Database

    Admin->>Script: Run python setup_ctfd.py --url <URL> --token <API_TOKEN>
    Script->>API: GET /api/v1/challenges (List existing)
    API-->>Script: Return registered challenges
    loop For each challenge definition
        alt Challenge exists
            Script->>API: PATCH /api/v1/challenges/<id> (Update metadata, description, value)
        else Challenge does not exist
            Script->>API: POST /api/v1/challenges (Create challenge)
        end
        Script->>API: POST /api/v1/flags (Register standard flag + compatibility aliases)
        Script->>API: POST /api/v1/hints (Register progressive hints with costs)
        opt If challenge has attachments
            Script->>API: POST /api/v1/files (Upload cipher.txt, image.jpeg, pcap, etc.)
        end
    end
    API->>DB: Persist updates
    Script-->>Admin: Provisioning Complete
```

---

## 4. Comprehensive Challenge Catalog & Security Audit

Below is a detailed analysis of all 24 challenges across all 8 competition categories.

---

### Track 1: Cryptography

#### Challenge 01: The Firekeeper's Bone (`01-broken-beacon`)
- **Points**: 50 | **Category**: Cryptography | **Type**: File Download (`cipher.txt`)
- **Flag**: `flagfall{c43s4r_w0uld_b3_c0nfus3d}`
- **Vulnerability / Problem**:
  Ancient tally cipher over a 37-character alphabet: `abcdefghijklmnopqrstuvwxyz0123456789_`. Characters at index $i$ are shifted forward by $(i + 7) \pmod{37}$ if $i$ is even, and backward by $(i \times 3 + 5) \pmod{37}$ if $i$ is odd.
- **Intended Solution**:
  Reverse the arithmetic sequentially:
  - If $i \pmod 2 == 0$: $\text{plain} = (\text{cipher} - (i + 7)) \pmod{37}$
  - If $i \pmod 2 \ne 0$: $\text{plain} = (\text{cipher} + (i \times 3 + 5)) \pmod{37}$
  Braces `{` and `}` are preserved unchanged.
- **Unintended Solution / Cheating Vectors**:
  - The prefix `flagfall{` has a known plaintext length of 9 characters. A participant could easily verify their math or solve using a 10-line script.
  - If `solve.py` is accidentally left inside the challenge zip or distributed directory, the flag is directly accessible in plaintext.
- **Competition Failure Modes**:
  - Participants using standard 26-letter Caesar decoders will fail and open support tickets. The challenge description explicitly warns of the 37-character alphabet.

#### Challenge 02: The Diplomat's Oath (`02-rendezvous-paris`)
- **Points**: 100 | **Category**: Cryptography | **Type**: File Download (`cipher.txt`)
- **Flag**: `flagfall{autokey_defeats_ai_prompting}`
- **Vulnerability / Problem**:
  Classical Autokey Cipher. The initial keystream begins with primer `PARIS`. Once the 5 characters of the primer are exhausted, the plaintext characters themselves extend the keystream: $K_{i} = P_{i-5}$.
- **Intended Solution**:
  Sequential decryption: decrypt the first 5 characters using `PARIS`. As each character $P_i$ is decrypted, append it to the keystream queue to decrypt $C_{i+5}$.
- **Unintended Solution / Cheating Vectors**:
  - The first 8 decrypted characters will be `flagfall`. Using standard known-plaintext attack against autokey ciphers, the primer `PARIS` can be recovered automatically even if omitted:
    $K_0 = C_0 - P_0 \pmod{26} = 'u' - 'f' = 20 - 5 = 15 ('p')$.
- **Competition Failure Modes**:
  - Case sensitivity: the decryption script must handle uppercase/lowercase letters while preserving braces `{}` and underscores `_`.

#### Challenge 03: The Granary Ledger (`03-intercepted-droid`)
- **Points**: 100 | **Category**: Cryptography | **Type**: File Download (`cipher.txt`, `affine.py`)
- **Flag**: `flagfall{m0dul4r_4r1thm3t1c_1s_sup3r10r}`
- **Vulnerability / Problem**:
  Affine cipher evaluated over prime modulus $M = 37$ with alphabet `abcdefghijklmnopqrstuvwxyz0123456789_`.
  $$E(x) = (a \cdot x + b) \pmod{37}$$
- **Intended Solution**:
  Since $M = 37$ is prime, every $a \in [1, 36]$ has a modular multiplicative inverse $a^{-1} \pmod{37}$. Total key space is tiny: $36 \times 37 = 1,332$ combinations. Brute-force iterating all $(a, b)$ pairs takes $< 0.05$ seconds in Python:
  $$D(y) = a^{-1} \cdot (y - b) \pmod{37}$$
- **Unintended Solution / Cheating Vectors**:
  - Solving via linear equations with known plaintext: We know $P[0] = 'f'$ ($x=5$) maps to $C[0] = 'e'$ ($y=4$), and $P[1] = 'l'$ ($x=11$) maps to $C[1] = '7'$ ($y=33$). Solving the system:
    $$5a + b \equiv 4 \pmod{37}$$
    $$11a + b \equiv 33 \pmod{37}$$
    Subtracting yields $6a \equiv 29 \equiv 66 \implies a \equiv 11 \pmod{37}$. Keys are cracked with zero programming.
- **Competition Failure Modes**:
  - Ensure participants do not attempt modulo 26, which would produce garbled output for digits and underscores.

#### Challenge 04: The Sentry's Clockwork (`04-xord-of-damocles`)
- **Points**: 150 | **Category**: Cryptography | **Type**: File Download (`cipher.txt`, `xor.py`)
- **Flag**: `flagfall{prng_lcg_k3ystr34m_cr4ck3d_2026}`
- **Vulnerability / Problem**:
  Stream cipher where the keystream is generated by an 8-bit Linear Congruential Generator (LCG):
  $$S_{n+1} = (137 \cdot S_n + 73) \pmod{256}$$
  Each byte of plaintext is XORed with the corresponding 8-bit LCG state.
- **Intended Solution**:
  The internal state space is bounded by $\mathbb{Z}_{256}$ (only 256 possible seeds). Iterate seed $S_0 \in [0, 255]$, generate the keystream, and check if the decrypted output starts with `flagfall{`.
- **Unintended Solution / Cheating Vectors**:
  - Known-plaintext leak: $P[0] = 'f' = 0x66$. State $S_0$ is instantly recovered without looping:
    $$S_0 = C[0] \oplus 0x66$$
  - Once $S_0$ is known, the entire PRNG sequence is completely deterministic and breaks in 1 operation.
- **Competition Failure Modes**:
  - Hex decoding error: `cipher.txt` stores the ciphertext as a hex string. Participants must parse hex bytes before XORing.

#### Challenge 05: The Transatlantic Cable (`05-double-agent-otp`)
- **Points**: 200 | **Category**: Cryptography | **Type**: File Download (`ciphertexts.txt`, `encrypt.py`)
- **Flag**: `flagfall{tw0_t1m3_p4d_c4bl3_c0ll1s10n_99}`
- **Vulnerability / Problem**:
  Two-Time Pad (One-Time Pad key reuse). Two different plaintexts ($M_1$ and $M_2$) were encrypted with the exact same secret key stream $K$:
  $$C_1 = M_1 \oplus K, \quad C_2 = M_2 \oplus K \implies C_1 \oplus C_2 = M_1 \oplus M_2$$
- **Intended Solution**:
  XOR the two ciphertexts together. The resulting byte stream is $M_1 \oplus M_2$. Perform "crib dragging" using known English phrases or the known flag format `flagfall{`. When `flagfall{` is XORed against $C_1 \oplus C_2$, it reveals the plaintext of the second message ("URGENT: AGENT VANCE...").
- **Unintended Solution / Cheating Vectors**:
  - The second plaintext is provided directly inside `encrypt.py` if the organizer accidentally includes the un-sanitized generation script!
  - Always verify that `encrypt.py` distributed to contestants does NOT contain the raw plaintext of message 2.
- **Competition Failure Modes**:
  - Non-printable characters: If contestants attempt simple ASCII string XOR instead of raw byte operations, byte encoding errors will occur.

#### Challenge 06: The Vanguard Satellite (`06-protocol-dh9000`)
- **Points**: 200 | **Category**: Cryptography | **Type**: File Download (`params.txt`, `dh.py`)
- **Flag**: `flagfall{dh_d1scr3t3_l0g_brut3_f0rc3d}`
- **Vulnerability / Problem**:
  Diffie-Hellman Key Exchange implemented over an insecurely small prime modulus:
  $p = 19997, g = 5, A = 2058, B = 5125$.
  Shared secret $S = B^a \pmod p = A^b \pmod p$ derives an AES key: $\text{SHA-256}(\text{str}(S))$.
- **Intended Solution**:
  Solve the Discrete Logarithm Problem: find $a$ such that $5^a \equiv 2058 \pmod{19997}$. Because $p < 20,000$, a linear brute-force loop from 1 to $p$ takes $< 10$ milliseconds. Once $a = 13371$ is found, compute $S = 5125^{13371} \pmod{19997} = 18857$, derive the AES key via SHA-256, and decrypt the payload via AES-CBC.
- **Unintended Solution / Cheating Vectors**:
  - The shared secret $S$ itself is bounded between $1$ and $19997$. A participant does not even need to solve the discrete log! They can simply loop $S \in [1, 19997]$, compute the candidate AES key, and attempt AES decryption until `flagfall{` emerges.
- **Competition Failure Modes**:
  - AES padding / IV handling: The IV is the first 16 bytes of the ciphertext payload. If a participant assumes a static zero IV, AES decryption will fail.

#### Challenge 07: The Digital Gold Vault (`07-mastermind-vault`)
- **Points**: 200 | **Category**: Cryptography | **Type**: File Download (`rsa.txt`, `encrypt.py`)
- **Flag**: `flagfall{qu4dr4t1c_f0rmul4_br34ks_sum_rs4}`
- **Vulnerability / Problem**:
  512-bit RSA modulus $N = p \cdot q$ where an audit leak provides the exact sum of the prime factors: $S = p + q$.
- **Intended Solution**:
  Algebraic reduction to a quadratic equation:
  $$(p - q)^2 = (p + q)^2 - 4pq = S^2 - 4N$$
  Compute $\Delta = \sqrt{S^2 - 4N}$ using integer square root (`math.isqrt`). Then:
  $$p = \frac{S + \Delta}{2}, \quad q = S - p$$
  With $p$ and $q$ recovered, compute Euler's totient $\phi(N) = (p-1)(q-1)$, private exponent $d = e^{-1} \pmod{\phi(N)}$, and decrypt ciphertext $c$: $m = c^d \pmod N$.
- **Unintended Solution / Cheating Vectors**:
  - Online factoring databases (Factordb) might have indexed $N$ if it was previously generated or queried during testing. Ensure the prime pairs are freshly generated and not queried on public web services.
- **Competition Failure Modes**:
  - Floating point inaccuracy: Using Python `math.sqrt()` instead of `math.isqrt()` will lose precision on 512-bit integers and produce incorrect primes.

#### Challenge 08: The Connected World (`08-baby-one-round`)
- **Points**: 250 | **Category**: Cryptography | **Type**: File Download (`cipher.txt`, `chall.py`)
- **Flag**: `flagfall{spn_n1bbl3_sw4p_d3f34ts_llm}`
- **Vulnerability / Problem**:
  1-round Substitution-Permutation Network (SPN) block cipher utilizing the standard AES S-box and 4-bit nibble swapping. The round keys `ROUND_KEY_0` and `ROUND_KEY_1` are fixed and visible in `chall.py`.
- **Intended Solution**:
  Invert each cryptographic layer in exact reverse order:
  1. $\text{State}_C = \text{Ciphertext} \oplus \text{RoundKey}_1$
  2. $\text{State}_B = \text{NibbleSwap}(\text{State}_C)$ (since swapping nibbles twice is an identity operation)
  3. $\text{State}_A = \text{InvSBox}[\text{State}_B]$
  4. $\text{Plaintext} = \text{State}_A \oplus \text{RoundKey}_0$
- **Unintended Solution / Cheating Vectors**:
  - Because `chall.py` contains the complete encryption implementation and both round keys, any LLM (Claude, ChatGPT) can invert the script with a single prompt.
- **Competition Failure Modes**:
  - Inverted S-Box generation: Contestants must correctly invert the 256-byte S-box mapping.

---

### Track 2: Steganography

#### Challenge 09: Secrets of the Ancient Archive (`01-ancient-archive`)
- **Points**: 50 | **Category**: Steganography | **Type**: Image Download (`image_1.jpeg`)
- **Flag**: `flagfall{secrets_of_the_first_scribes}`
- **Vulnerability / Problem**:
  Data concealment past the JPEG EOF marker. JPEG files terminate with the 2-byte marker `0xFF 0xD9`. Any bytes appended after this delimiter are ignored by image renderers.
- **Intended Solution**:
  Inspect raw bytes using `binwalk`, `xxd`, or `strings`:
  ```bash
  strings image_1.jpeg | grep "flagfall"
  ```
- **Unintended Solution / Cheating Vectors**:
  - Zero barriers to entry: Running the standard `strings` command or opening the file in VS Code / Notepad immediately exposes the plaintext flag string.
- **Competition Failure Modes**:
  - Image compression or re-saving: If a participant opens and saves the image in Paint/Photoshop, the appended bytes after `0xFF 0xD9` will be stripped.

#### Challenge 10: The Hidden Door (`02-hidden-door`)
- **Points**: 100 | **Category**: Steganography | **Type**: Image Download (`image_2.jpeg`)
- **Flag**: `flagfall{secrets_behind_the_wall}`
- **Vulnerability / Problem**:
  Steghide embedded payload protected by a riddle: *"A door is often built into me. I stand between you and what lies within..."* The answer to the riddle is `wall`.
- **Intended Solution**:
  Extract via steghide using passphrase `wall`:
  ```bash
  steghide extract -sf image_2.jpeg -p wall
  ```
- **Unintended Solution / Cheating Vectors**:
  - Wordlist brute-forcing: Because `wall` is an extremely common dictionary word, running `stegseek image_2.jpeg /usr/share/wordlists/rockyou.txt` cracks the passphrase in under 1 second without reading the riddle.
- **Competition Failure Modes**:
  - Operating system compatibility: `steghide` is difficult to install on modern macOS without Homebrew or compilation issues.

#### Challenge 11: The Emperor's Hidden Permissions (`03-emperors-permissions`)
- **Points**: 150 | **Category**: Steganography | **Type**: Image Download (`image_3.bmp`)
- **Flag**: `flagfall{archivist}`
- **Vulnerability / Problem**:
  Uncompressed BMP file containing forensic visual and administrative signature analysis. The flag identifies the rogue insider among the four imperial roles (Archivist, Guard, Treasurer, Administrator).
- **Intended Solution**:
  Inspect the parchment, wax seals, and forensic clues within the bitmap layers or metadata to deduce that the Archivist committed the unauthorized access.
- **Unintended Solution / Cheating Vectors**:
  - **Direct Guessing / Brute-force**: There are only 4 possible candidate roles! A participant can submit:
    1. `flagfall{archivist}`
    2. `flagfall{guard}`
    3. `flagfall{treasurer}`
    4. `flagfall{administrator}`
    One of these 4 attempts is guaranteed to be correct, allowing 100% bypass of the steganographic analysis!
  - **Mitigation Needed**: Implement rate limiting on CTFd submissions or dynamic multi-stage flag tokens.
- **Competition Failure Modes**:
  - CTFd submission lockout: Ensure brute-force submission limits don't lock participants out after 3 failed role attempts.

#### Challenge 12: The Pharaoh's Code (`04-pharaohs-code`)
- **Points**: 100 | **Category**: Steganography | **Type**: Image Download (`image_4.jpeg`)
- **Flag**: `flagfall{secrets_of_the_pharaoh}`
- **Vulnerability / Problem**:
  The image's EXIF metadata tags contain an embedded 64-character hexadecimal sequence:
  `666c616766616c6c7b736563726574735f6f665f7468655f70686172616f687d`
- **Intended Solution**:
  Extract metadata using `exiftool` or `strings`, then decode the hex sequence to ASCII:
  ```bash
  exiftool image_4.jpeg
  # Or via Python:
  python3 -c "print(bytes.fromhex('666c616766616c6c7b...').decode())"
  ```
- **Unintended Solution / Cheating Vectors**:
  - Running `strings image_4.jpeg | grep "666c61"` or `exiftool` immediately displays the hex string.
- **Competition Failure Modes**:
  - Metadata stripping during file transfer: If files are hosted on Discord or social chat platforms before CTFd upload, EXIF tags are stripped automatically.

---

### Track 3: Forensics

#### Challenge 13: Hidden in the Access Logs (`01-hidden-in-the-access-logs`)
- **Points**: 100 | **Category**: Forensics | **Type**: Log File (`apache_access_ctf.log`)
- **Flag**: `flagfall{1nsp3ct1ng_th3_l0gs}`
- **Vulnerability / Problem**:
  An Apache web access log contains hundreds of standard noise entries mixed with anomalous URL request paths holding fragmented 2-character hexadecimal bytes in chronological sequence.
- **Intended Solution**:
  Filter for suspicious or anomalous HTTP requests, sort by timestamp, extract the hex tokens from the URI paths, concatenate them, and decode to ASCII.
- **Unintended Solution / Cheating Vectors**:
  - Grepping for specific patterns:
    ```bash
    grep -o -E "0x[0-9a-fA-F]{2}" apache_access_ctf.log
    ```
    If the hex tokens are formatted distinctively, an analyst can extract them with a one-liner without reconstructing the full session context.
- **Competition Failure Modes**:
  - Timestamp ordering: Contestants who sort requests alphabetically instead of preserving log order will get scrambled plaintext.

#### Challenge 14: ZIP Over the Wire (`02-zip-over-the-wire`)
- **Points**: 150 | **Category**: Forensics | **Type**: PCAP File (`zip_download_forensics_flooded.pcap`)
- **Flag**: `flagfall{z1p_ov3r_n3tw0rk_c@ptur3}`
- **Vulnerability / Problem**:
  Packet capture flooded with junk TCP/UDP streams, DNS lookups, and decoy transactions. Deep inside the stream, an operative executed an HTTP GET request for `backup.zip`.
- **Intended Solution**:
  1. Open PCAP in Wireshark.
  2. Filter by `http.request.uri contains "zip"` or `http`.
  3. Export HTTP Objects (`File -> Export Objects -> HTTP`).
  4. Save `backup.zip`, unzip the archive, and read `flag.txt`.
- **Unintended Solution / Cheating Vectors**:
  - Automated carving via `foremost` or `binwalk`:
    ```bash
    foremost -t zip zip_download_forensics_flooded.pcap
    ```
    This automatically extracts the embedded zip without the contestant needing to inspect the network packets or HTTP streams.
- **Competition Failure Modes**:
  - Corrupted zip carving: If packet reconstruction has dropped frames or bad reassembly, the extracted zip may throw a CRC checksum error.

---

### Track 4: Web — Directory Brute-Forcing

#### Challenge 15: The Obvious Door (Port `5004`)
- **Points**: 75 | **Category**: Web | **Target**: `http://<HOST>:5004`
- **Flag**: `flagfall{the_obvious_door_unlocked}`
- **Vulnerability / Problem**:
  Unprotected administrative endpoint at the standard convention path `/admin`.
- **Intended Solution**:
  Use `ffuf`, `gobuster`, or manual browser navigation to `/admin`.
  ```bash
  ffuf -u http://<HOST>:5004/FUZZ -w common.txt
  ```
- **Unintended Solution / Cheating Vectors**:
  - Navigating to `/admin` is typically the very first attempt made by any web tester, requiring no wordlist.
- **Competition Failure Modes**:
  - Rate limiting / server overload: Contestants running `ffuf` with `-t 200` threads could overwhelm a single-threaded Flask server if not run with gevent/gunicorn.

#### Challenge 16: The Builder's Dictionary (Port `5005`)
- **Points**: 150 | **Category**: Web | **Target**: `http://<HOST>:5005`
- **Flag**: `flagfall{the_builders_dictionary_cracked}`
- **Vulnerability / Problem**:
  Target-specific directory discovery. Standard generic wordlists will not match. The hidden route `/granary` is included in the custom `wordlist.txt` provided on the portal landing page (`:5003`).
- **Intended Solution**:
  Download `wordlist.txt` from `:5003` and execute fuzzing against `:5005`:
  ```bash
  ffuf -u http://<HOST>:5005/FUZZ -w wordlist.txt
  ```
  Locate `/granary` (HTTP 200) and view the flag.
- **Unintended Solution / Cheating Vectors**:
  - Contextual guessing: In the Civilization theme, words like `granary`, `barracks`, `market`, and `temple` are high-probability guesses.
- **Competition Failure Modes**:
  - Contestants forgetting to use the custom wordlist and filing complaints that `rockyou.txt` or `dirb` lists failed.

#### Challenge 17: The Forgotten Backup (Port `5006`)
- **Points**: 150 | **Category**: Web | **Target**: `http://<HOST>:5006`
- **Flag**: `flagfall{the_forgotten_backup_found}`
- **Vulnerability / Problem**:
  Multi-tier discovery. The path `/backup/` returns directory contents containing `records.zip`.
- **Intended Solution**:
  Fuzz directories to discover `/backup/`, then discover or download `/backup/records.zip` (or `/records.zip`). The route returns an HTML representation of the decrypted archive holding the flag.
- **Unintended Solution / Cheating Vectors**:
  - Some participants run recursion (`ffuf -recursion`), immediately hitting `/backup/records.zip`.
- **Competition Failure Modes**:
  - Trailing slash sensitivity: Ensure Flask handles both `/backup` and `/backup/` without unexpected 308 redirects that drop tools.

#### Challenge 18: The Lost Extension (Port `5007`)
- **Points**: 175 | **Category**: Web | **Target**: `http://<HOST>:5007`
- **Flag**: `flagfall{the_lost_extension_recovered}`
- **Vulnerability / Problem**:
  Known stem with unknown file extension: `/ledger.[EXT]`.
- **Intended Solution**:
  Fuzz the extension using `extensions.txt`:
  ```bash
  ffuf -u http://<HOST>:5007/ledger.FUZZ -w extensions.txt
  ```
  Discovers `/ledger.old`, which renders the master settlement ledger and the flag.
- **Unintended Solution / Cheating Vectors**:
  - Testing common backup extensions manually: `.bak`, `.old`, `.orig`, `.backup`. `.old` is usually within the first 5 manual attempts.
- **Competition Failure Modes**:
  - `/ledger.txt` and `/ledger.bak` return custom 404 responses with hints. Tools filtering on HTTP status code alone must check status 200 vs 404.

---

### Track 5: Web — SQL Injection

#### Challenge 19: The Broken Archive (Port `5008`)
- **Points**: 150 | **Category**: Web | **Target**: `http://<HOST>:5008`
- **Flag**: `flagfall{sql1_un54f3_qu3ry_byp4ss_2026}`
- **Vulnerability / Problem**:
  1. **Route Reconnaissance**: The default `/login` route is disabled. Clues in `/investigate` reveal the private endpoint: `/supersecret1337xhackerpath`.
  2. **SQL Injection (Classic Auth Bypass)**: In `app/routes/auth.py`, the query is constructed using raw string formatting:
     ```python
     executed_query = f"SELECT id, username, role, security_clearance FROM users WHERE username = '{username}' AND password = '{password}'"
     ```
- **Intended Solution**:
  1. Navigate to `/investigate` and inspect the audit logs to find `/supersecret1337xhackerpath`.
  2. Navigate to `/supersecret1337xhackerpath`.
  3. Enter SQL injection payload in the username field:
     ```sql
     ' OR '1'='1' --
     ```
  4. The query returns the first user in the `users` table: `sysadmin_vault` (Clearance Level 5).
  5. The session is populated with `clearance=5` and redirected to `/vault`.
  6. The Level 5 record `ARC-999` is displayed, containing the flag.
- **Unintended Solution / Cheating Vectors**:
  - **Direct Database Extraction**: If the challenge host runs with improper file permissions or exposes a local file inclusion (LFI), `data/cybervault.db` can be downloaded directly.
  - **UNION Injection for Flag**: Instead of logging in as admin, an attacker can craft a UNION payload:
     ```sql
     ' UNION SELECT 1, 'admin', 'System Administrator', 5 --
     ```
     This bypasses checking existing users completely and establishes Level 5 clearance.
- **Competition Failure Modes**:
  - SQLite Database Locks: If multiple contestants run heavy SQL injection automation (e.g. `sqlmap -t 50`), SQLite can throw `sqlite3.OperationalError: database is locked`. The WAL mode (`PRAGMA journal_mode=WAL`) and 5000ms timeout mitigate this, but `sqlmap` can still generate high load.

---

### Track 6: Web — Insecure Direct Object References (IDOR)

#### Challenge 20: The Land Registry (Port `5009`)
- **Points**: 100 | **Category**: Web | **Target**: `http://<HOST>:5009`
- **Flag**: `flagfall{m4ss_4ss1gnm3nt_c0unc1l_cl41m_2026}`
- **Vulnerability / Problem**:
  Mass Assignment / Parameter Injection. In `challenge1/server.js`:
  ```javascript
  let plotRecord = { id: Date.now(), plotName: "Unassigned Land", accessLevel: "Settler" };
  Object.assign(plotRecord, req.body);
  if (plotRecord.accessLevel === "Council") { /* return flag */ }
  ```
- **Intended Solution**:
  Intercept the registration request `/api/claim-plot` using Burp Suite or `curl`, and inject `"accessLevel": "Council"` into the JSON payload:
  ```bash
  curl -X POST http://<HOST>:5009/api/claim-plot \
       -H "Content-Type: application/json" \
       -d '{"plotName": "Grand Citadel", "accessLevel": "Council"}'
  ```
- **Unintended Solution / Cheating Vectors**:
  - Inspecting frontend JavaScript: The frontend `index.html` might contain comments or schema references mentioning `accessLevel`.
- **Competition Failure Modes**:
  - Non-JSON payload: Sending form-urlencoded data instead of `application/json` will cause `req.body` to be empty or unparsed if body-parser is only configured for JSON.

#### Challenge 21: The Lost Directives (Port `5010`)
- **Points**: 150 | **Category**: Web | **Target**: `http://<HOST>:5010`
- **Flag**: `flagfall{uu1d_l34k_j5_r3c0n_2026}`
- **Vulnerability / Problem**:
  IDOR via leaked UUID identifier. In `servertwo.js`, the frontend script `/js/app.js` contains a developer comment:
  `// DEBUG: Archon test UUID: "archon_7710a-f9e8-2d1c"`
  The backend `/api/archive?uuid=...` performs no access control checks.
- **Intended Solution**:
  1. Open DevTools and inspect `/js/app.js`.
  2. Copy the leaked UUID `archon_7710a-f9e8-2d1c`.
  3. Submit the UUID in the form or query `/api/archive?uuid=archon_7710a-f9e8-2d1c`.
- **Unintended Solution / Cheating Vectors**:
  - Brute-forcing UUIDs is mathematically impossible (128-bit space). The only way to solve this challenge is reading the source code. If participants do not check DevTools / Network tabs, they cannot progress.
- **Competition Failure Modes**:
  - Browser caching: If `/js/app.js` is updated during the competition, aggressive browser caching might prevent contestants from seeing updates without a hard refresh (`Ctrl + F5`).

#### Challenge 22: The Blueprint Vault (Port `5011`)
- **Points**: 150 | **Category**: Web | **Target**: `http://<HOST>:5011`
- **Flag**: `flagfall{d1r3ct0ry_tr4v3rs4l_f1l3_l34k_2026}`
- **Vulnerability / Problem**:
  Parameter tampering on file download endpoint `/download?file=...`.
  - The UI downloads `public_blueprint.txt`, which contains a decoy flag:
    `flagfall{n3v3r_g0nn4_g1v3_y0u_up_2026}`.
  - Submitting the decoy triggers a meme modal with the clue: confidential files start with `classified_`.
- **Intended Solution**:
  Change the URL parameter from `file=public_blueprint.txt` to:
  ```
  http://<HOST>:5011/download?file=classified_blueprint.txt
  ```
- **Unintended Solution / Cheating Vectors**:
  - Guessing standard confidential names: `classified_blueprint.txt`, `secret.txt`, `admin.txt`.
- **Competition Failure Modes**:
  - Rickroll confusion: Many participants submit the decoy flag to CTFd and complain that the flag is broken. CTFd challenge hints or aliases must make sure contestants read the modal.

---

### Track 7: Web — Privilege Escalation

#### Challenge 23: High Council Sanctum (Port `5012`)
- **Points**: 150 | **Category**: Web | **Target**: `http://<HOST>:5012`
- **Flag**: `flagfall{c00k13_m4n1pul4t10n_succ355_2026}`
- **Vulnerability / Problem**:
  Insecure client-side session cookie storing serialized JSON encoded in Base64:
  `session_token = eyJ1c2VyIjoiU2V0dGxlcl8xMDQiLCJyb2xlIjoiQ2l0aXplbiJ9`
  (Decodes to `{"user":"Settler_104","role":"Citizen"}`).
- **Intended Solution**:
  1. Inspect browser cookies in DevTools.
  2. Base64 decode `session_token`.
  3. Modify `"role": "Citizen"` to `"role": "Archon"` (or `"Council"`).
  4. Base64 encode: `eyJ1c2VyIjoiU2V0dGxlcl8xMDQiLCJyb2xlIjoiQXJjaG9uIn0=`.
  5. Replace the cookie value and reload the page.
- **Unintended Solution / Cheating Vectors**:
  - The vulnerability has no signature validation or HMAC. Any contestant who checks their cookies can forge any role instantly.
- **Competition Failure Modes**:
  - Padding errors: Missing `=` padding on manual base64 encoding might cause `Buffer.from(..., 'base64')` parsing errors in older Node runtimes.

#### Challenge 24: Vault Authorization Node (Port `5013`)
- **Points**: 175 | **Category**: Web | **Target**: `http://<HOST>:5013`
- **Flag**: `flagfall{jwt_n0n3_4lg0r1thm_fl4w_2026}`
- **Vulnerability / Problem**:
  JWT signature bypass via `alg: "none"`. In `challenge2/privesc_stateless_json.js`:
  ```javascript
  if (header.alg && header.alg.toLowerCase() === 'none') {
      sessionData = payload; // Signature verification skipped!
  }
  ```
- **Intended Solution**:
  1. Intercept cookie `jwt_session` (`<header>.<payload>.<signature>`).
  2. Base64URL-decode header: change `{"alg":"HS256","typ":"JWT"}` to `{"alg":"none","typ":"JWT"}`.
  3. Base64URL-decode payload: change `"role":"Citizen"` to `"role":"Archon"`.
  4. Concatenate: `<encoded_header>.<encoded_payload>.` (trailing dot with empty signature).
  5. Update cookie and refresh to view the flag.
- **Unintended Solution / Cheating Vectors**:
  - Standard JWT exploitation extensions in Burp Suite (e.g. JWT Editor) automate the `alg: none` attack in 1 click.
- **Competition Failure Modes**:
  - Retaining the old signature: If an attacker modifies the header to `none` but forgets to delete the old signature hash from the 3rd segment, some JWT implementations reject it. The server code specifically checks `parts.length >= 2`.

---

### Track 8: OSINT — Open Source Intelligence

#### Challenge 25: The Nexus Breakout (Port `5014`)
- **Points**: 150 | **Category**: OSINT | **Target**: `http://<HOST>:5014`
- **Flag**: `flagfall{N3xuS_V1b3_0s1n7_m4573r}`
- **Vulnerability / Problem**:
  Reconnaissance across an archived social media footprint (`/archive`). Post #5 reveals:
  - Account: `founder@nexusvibe.ai`
  - Founding year: October `2024`
  - Password policy: `vibe_<founding_year>!` $\implies$ `vibe_2024!`
- **Intended Solution**:
  1. Access `http://<HOST>:5014/archive`.
  2. Inspect Post #5 to deduce password `vibe_2024!`.
  3. Log in at `http://<HOST>:5014` as `founder@nexusvibe.ai` / `vibe_2024!`.
  4. Extract flag from `/dashboard`.
- **Unintended Solution / Cheating Vectors**:
  - Direct GET to `/dashboard` without authentication: Check if the route is protected by session middleware! If `/dashboard` lacks authentication verification, participants can read the flag without logging in.
- **Critical Operational Failure Alert**:
  - **Missing Directory Bug**: In `OSINT/start_service.sh`, the script executes `cd "$DIR/challenge1"` and `node server.js`. However, `OSINT/challenge1` is **missing** from the repository! If port `5014` is meant to be running live, the service code for `challenge1` must be restored from backups or staged before tournament launch.

#### Challenge 26: The Royal Hearth (`evidence.png`)
- **Points**: 100 | **Category**: OSINT | **Type**: Image Attachment (`evidence.png`)
- **Flag**: `flagfall{shahi_sigdi}`
- **Vulnerability / Problem**:
  Geolocation / Geoguessr challenge. Operatives must analyze an image of a roadside dhaba/kitchen near PDEU / Raysan and identify the restaurant: "Shahi Sigdi".
- **Intended Solution**:
  Inspect background signage, vendor banners, and local landmarks in `evidence.png`. Search local restaurants around Raysan/Gandhinagar to find "Shahi Sigdi".
- **Unintended Solution / Cheating Vectors**:
  - **Reverse Image Search**: Google Lens or Yandex Images might instantly identify the exact storefront or signage.
  - EXIF GPS Tags: Check if `evidence.png` still contains raw GPS latitude/longitude metadata.
- **Competition Failure Modes**:
  - Spelling / Whitespace variations: Contestants might submit `flagfall{shahi sigdi}`, `flagfall{shahi-sigdi}`, or `flagfall{Shahi_Sigdi}`. Ensure CTFd has alias regex matching or case-insensitive validation.

#### Challenge 27: The Phantom Commit
- **Points**: 100 | **Category**: OSINT | **Type**: GitHub Repository Trace
- **Target**: `https://github.com/Yashasvi1202/OSINT`
- **Flag**: `flagfall{F0UNd_THE_FL@G_GFhvfywdvGDyajnr}`
- **Vulnerability / Problem**:
  Git commit history leak. The developer deleted the flag in commit `77b43d`, but it remains permanently accessible in the public git commit history.
- **Intended Solution**:
  1. Navigate to `https://github.com/Yashasvi1202/OSINT`.
  2. Browse commit history (`Commits`).
  3. Inspect commit `77b43d` in `quadratic.c` line 37 to recover the leaked flag comment.
- **Unintended Solution / Cheating Vectors**:
  - Clone and grep:
    ```bash
    git clone https://github.com/Yashasvi1202/OSINT
    git log -p | grep "flagfall{"
    ```
- **Competition Failure Modes**:
  - If the repository owner deletes the repository, makes it private, or force-pushes (`git push --force`) with squashed commits during the competition, the challenge becomes permanently unsolvable.

---

## 5. Operational Failure Modes & Cheating Mitigation

### Summary of Critical Risks & Mitigation Checklist

| Challenge | Risk Type | Threat Description | Prevention / Fix |
|---|---|---|---|
| **OSINT / Nexus Breakout** | **System Failure** | `OSINT/challenge1` directory is missing from repository; `start_service.sh` fails on launch. | Restore `OSINT/challenge1/server.js` or copy the service from previous release. |
| **Stego / Emperor's Permissions** | **Bypass / Guessing** | Flag is one of only 4 possible imperial roles (`archivist`, `guard`, `treasurer`, `administrator`). | Enforce submission rate limits (max 2 attempts per 10 minutes) on CTFd. |
| **SQLi / CyberVault** | **Resource Exhaustion** | Aggressive automated scanners (`sqlmap`) locking the SQLite database. | WAL mode is enabled, but monitor CPU; rate-limit requests via Nginx if needed. |
| **Crypto / Double-Agent OTP** | **Information Leak** | Distributing `encrypt.py` containing the raw plaintext of message 2. | Verify attachment in CTFd contains only `ciphertexts.txt` and scrubbed code. |
| **OSINT / The Phantom Commit** | **External Dependency** | Third-party GitHub repository (`Yashasvi1202/OSINT`) could be deleted or made private. | Create an official backup mirror or archive on the local competition domain. |
| **All Web Services** | **Port Filtering** | OCI firewall / Security Lists blocking ports `5003-5014`. | Verify Oracle Cloud Ingress Security Rules allow TCP `5003-5014` from `0.0.0.0/0`. |

