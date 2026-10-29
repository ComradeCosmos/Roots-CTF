# 🏛️ FlagFall: Civilization CTF Platform

A turnkey, production-grade cybersecurity competition platform based on [CTFd](https://ctfd.io/), customized for the **FlagFall: Civilization** Capture The Flag event.

FlagFall weaves an overarching historical narrative spanning the development of human records, trust, and infrastructure—from ancient tally sticks and royal wax seals to telegraph cables, block ciphers, directory brute-forcing, and web application injection vulnerabilities.

---

## 🌐 Live Competition Infrastructure

- **CTFd Public URL**: [https://flagfallctf.duckdns.org](https://flagfallctf.duckdns.org)
- **Live Scoreboard**: [https://flagfallctf.duckdns.org/scoreboard](https://flagfallctf.duckdns.org/scoreboard)
- **Brute Forcing Landing Portal**: `http://flagfallctf.duckdns.org:5003`
- **SQL Injection Challenge Service**: `http://flagfallctf.duckdns.org:5008`
- **IDOR Target Services**: `http://flagfallctf.duckdns.org:5009`, `:5010`, `:5011`
- **Privilege Escalation Services**: `http://flagfallctf.duckdns.org:5012`, `:5013`
- **OSINT Target Service**: `http://flagfallctf.duckdns.org:5014`
- **Flag Format**: `flagfall{<flag_content>}`

---

## 📊 Challenge Matrix (24 Challenges • 3,425 Total Points)

| # | Category | Challenge Name | Points | Type / Delivery | Technique / Description |
|:---:|:---|:---|:---:|:---|:---|
| **01** | Cryptography | **The Firekeeper's Bone** | 50 | Downloadable Artifact | Position-dependent shifting Caesar cipher based on ancient tally marks |
| **02** | Cryptography | **The Diplomat's Oath** | 100 | Downloadable Artifact | Classical autokey cipher vulnerability exploiting known plaintext prefixes |
| **03** | Cryptography | **The Granary Ledger** | 150 | Downloadable Artifact | Affine modular arithmetic cipher decryption ($ax + b \pmod{26}$) |
| **04** | Cryptography | **The Sentry's Clockwork** | 150 | Downloadable Artifact | Linear Congruential Generator (LCG) PRNG state recovery |
| **05** | Cryptography | **The Transatlantic Cable** | 200 | Downloadable Artifact | Two-Time Pad (One-Time Pad key reuse / XOR crib dragging) |
| **06** | Cryptography | **The Vanguard Satellite** | 200 | Downloadable Artifact | Diffie-Hellman small-modulus discrete logarithm problem |
| **07** | Cryptography | **The Digital Gold Vault** | 250 | Downloadable Artifact | Multi-prime RSA parameter recovery via sum and difference quadratic relations |
| **08** | Cryptography | **The Connected World** | 250 | Downloadable Artifact | Custom Substitution-Permutation Network (SPN) 4-round block cipher analysis |
| **09** | Steganography | **Secrets of the Ancient Archive** | 50 | Downloadable Image | Data concealment appended beyond the JPEG End-Of-File marker (`0xFF 0xD9`) |
| **10** | Steganography | **The Hidden Door** | 100 | Downloadable Image | Steghide embedded payload protected by contextual passphrase riddle |
| **11** | Steganography | **The Emperor's Hidden Permissions** | 150 | Downloadable Image | Bitmap payload forensics and administrative permission hierarchy extraction |
| **12** | Steganography | **The Pharaoh's Code** | 100 | Downloadable Image | EXIF metadata analysis and embedded hexadecimal reconstruction |
| **13** | Brute Forcing | **The Obvious Door** | 75 | Live Web Service (`:5004`) | Administrative endpoint discovery via predictable URL path conventions |
| **14** | Brute Forcing | **The Builder's Dictionary** | 150 | Live Web Service (`:5005`) | Directory discovery using target-specific architectural wordlists |
| **15** | Brute Forcing | **The Forgotten Backup** | 150 | Live Web Service (`:5006`) | Unprotected backup directory and archive artifact identification |
| **16** | Brute Forcing | **The Lost Extension** | 175 | Live Web Service (`:5007`) | Known-stem file discovery using extension fuzzing (`/ledger.EXT`) |
| **17** | SQL Injection | **The Broken Archive** | 150 | Live Web Service (`:5008`) | Auth bypass via SQLi (`' OR '1'='1' --`) to extract Level 5 record `ARC-999` |
| **18** | IDOR | **The Land Registry** | 100 | Live Web Service (`:5009`) | Mass assignment exploitation via JSON body merge (`/api/claim-plot`) |
| **19** | IDOR | **The Lost Directives** | 150 | Live Web Service (`:5010`) | UUID enumeration via debug comments in frontend scripts (`/js/app.js`) |
| **20** | IDOR | **The Blueprint Vault** | 150 | Live Web Service (`:5011`) | File download parameter tampering to extract confidential schematics |
| **21** | Privilege Escalation | **High Council Sanctum** | 150 | Live Web Service (`:5012`) | Base64 cookie tampering & role forgery (`session_token`) |
| **22** | Privilege Escalation | **Vault Authorization Node** | 175 | Live Web Service (`:5013`) | JWT `alg: "none"` signature bypass (`jwt_session`) |
| **23** | OSINT | **The Nexus Breakout** | 150 | Live Web Service (`:5014`) | Reconnaissance across startup social footprint (@nexusvibe.ai) to recover root credentials |
| **24** | OSINT | **The Royal Hearth** | 100 | Downloadable Artifact | Geolocation and environmental visual intelligence to identify a blurred establishment |
| **25** | OSINT | **The Phantom Commit** | 100 | GitHub Reconnaissance (Yashasvi1202/OSINT) | Git commit history reconnaissance and code diff inspection to uncover residual secrets |
| **26** | Forensics | **Hidden in the Access Logs** | 100 | Downloadable Artifact | Log carving & hex reconstruction of anomalous HTTP request paths |
| **27** | Forensics | **ZIP Over the Wire** | 150 | Downloadable Artifact | Wireshark PCAP HTTP object export & ZIP artifact carving |

---

## 🏛️ Theme & Platform Features

### 1. Civilization Theme (Charcoal & Emerald)
- **Deep Palette**: High-contrast, dark mode interface (`#14171E` base, `#1B202A` cards, emerald `#3FC67C` accents, and `#D4A94C` gold highlights).
- **Light / Dark Mode Switcher**: Fully reactive theme toggle with purpose-built light mode styling ensuring challenge cards and modals remain crisp and legible in both modes.
- **Embedded Identity**: Transparent vector Civilization logo integrated cleanly into the sticky navigation bar.

### 2. Calibrated ECharts Scoreboard
- **Dynamic Timeline**: Live score progression timeline showing participant teams.
- **Toolbox Zoom & Reset**: Interactive box zoom and panning with dedicated **Reset Zoom** (`restore`) button.
- **Slider Collision Prevention**: Custom margin and grid offsets (`grid.top = 95px`, `dataZoom.top = 38px`) so the zoom slider never collides with score lines or data point pins.

### 3. Dedicated Live Stage Scoreboard
- Standalone `/scoreboard` display optimized for overhead projectors, auditorium screens, and live competition monitoring without navigation chrome.

---

## 📁 Repository Structure

```
Roots-CTF/
├── CTFd/                             # CTFd platform root
│   ├── CTFd/
│   │   ├── ctfd.db                   # Pre-seeded SQLite database (challenges, theme, clean solves)
│   │   ├── uploads/                  # Logos and downloadable challenge artifacts
│   │   └── themes/core/              # Core theme templates & assets
│   ├── apply_theme.py                # Injects theme CSS & scoreboard scripts into CTFd config
│   ├── theme_header.html             # Source CSS, fonts, and ECharts calibration code
│   ├── live_scoreboard.html          # Clean standalone scoreboard view
│   ├── serve.py                      # CTFd application entry point
│   ├── requirements.txt              # Platform dependencies
│   └── docker-compose.yml            # Multi-container Docker deployment configuration
│
├── Cryptography/                     # 8 Cryptography challenges (50 - 250 pts)
│   ├── challenges/                   # Challenge YAMLs, ciphers, and solver verification scripts
│   ├── ctfd_challenges.csv           # Challenge metadata export
│   └── setup_ctfd.py                 # Automated deployment script for Cryptography challenges
│
├── Steganography/                    # 4 Steganography challenges (50 - 150 pts)
│   ├── challenges/                   # Stego media (JPEG/BMP), challenge YAMLs, solver scripts
│   └── setup_ctfd.py                 # Automated deployment script for Steganography challenges
│
├── BruteForcing/                     # 4 Brute Forcing challenges + Portal (75 - 175 pts)
│   ├── landing/                      # Portal app (:5003) with wordlist download routes
│   ├── challenge1/                   # Port 5004: The Obvious Door
│   ├── challenge2/                   # Port 5005: The Builder's Dictionary
│   ├── challenge3/                   # Port 5006: The Forgotten Backup
│   ├── challenge4/                   # Port 5007: The Lost Extension
│   ├── challenges/                   # Challenge YAML definitions for CTFd
│   ├── start_service.sh              # Service runner for all 5 web targets
│   ├── setup_ctfd.py                 # Automated deployment script for Brute Forcing challenges
│   └── requirements.txt              # Flask dependencies
│
├── sqSQLInjection/                   # SQL Injection challenge (250 pts)
│   ├── app/                          # CyberVault Flask application
│   │   ├── routes/                   # Ingress auth bypass, archive vault, repair console
│   │   ├── static/                   # CyberVault CSS, JS terminal emulator
│   │   └── templates/                # Jinja2 views
│   ├── challenges/                   # Challenge YAML definition for CTFd
│   ├── data/cybervault.db            # SQLite database with encrypted records & ARC-999 flag
│   ├── server.py                     # Entry point for port 5008
│   ├── start_service.sh              # Service launcher script
│   ├── setup_ctfd.py                 # Automated deployment script for SQL Injection challenge
│   └── requirements.txt              # Dependencies
│
├── setup_duckdns_oci.sh              # VM deployment automation script (Nginx, Certbot, DuckDNS)
├── start.bat                         # 1-Click launcher for Windows local testing
├── start.sh                          # 1-Click launcher for Linux/macOS local testing
└── README.md                         # This master documentation
```

---

## 🚀 Local Development & Quick Start

### Prerequisites
- Python 3.10+ (Python 3.11 recommended)
- `pip` or [`uv`](https://docs.astral.sh/uv/)

### 1-Click Launch (CTFd Server)

- **Windows**:
  ```cmd
  start.bat
  ```
- **Linux / macOS**:
  ```bash
  chmod +x start.sh
  ./start.sh
  ```
The CTFd platform will be available at `http://localhost:8000`.

---

### Running the Live Target Services Locally

#### Brute Forcing Challenges (Ports 5003–5007)
```bash
cd BruteForcing
pip install -r requirements.txt
./start_service.sh
```
- Portal: `http://localhost:5003`
- Challenges 1–4: `http://localhost:5004`, `:5005`, `:5006`, `:5007`

#### SQL Injection Challenge (Port 5008)
```bash
cd sqSQLInjection
pip install -r requirements.txt
python server.py
```
- Access at `http://localhost:5008`

---

## ⚙️ Production Deployment (Oracle Cloud VM)

The live production deployment runs on an Oracle Cloud Infrastructure (OCI) Ubuntu instance (`130.210.16.115`) behind Nginx with automatic DuckDNS SSL resolution (`flagfallctf.duckdns.org`).

### Production Systemd Services

All services run 24/7 as managed systemd units:

```bash
# CTFd Platform Service (port 8000 -> proxied by Nginx to https://flagfallctf.duckdns.org)
sudo systemctl status ctfd.service

# Brute Forcing Target Cluster (ports 5003, 5004, 5005, 5006, 5007)
sudo systemctl status bruteforce-challenges.service

# SQL Injection Target Service (port 5008)
sudo systemctl status sqlinjection-challenge.service

# IDOR Target Cluster (ports 5009, 5010, 5011)
sudo systemctl status idor-challenges.service

# Privilege Escalation Target Cluster (ports 5012, 5013)
sudo systemctl status privesc-challenges.service

```

### Firewall & Port Configuration

The target challenge services listen directly on public TCP ports:
- `80`, `443` — CTFd Web Platform (Nginx Reverse Proxy)
- `5003` — Brute Forcing Landing Portal & Wordlist Server
- `5004` — Challenge: The Obvious Door
- `5005` — Challenge: The Builder's Dictionary
- `5006` — Challenge: The Forgotten Backup
- `5007` — Challenge: The Lost Extension
- `5008` — Challenge: The Broken Archive (SQL Injection)
- `5009` — Challenge: The Land Registry (IDOR)
- `5010` — Challenge: The Lost Directives (IDOR)
- `5011` — Challenge: The Blueprint Vault (IDOR)
- `5012` — Challenge: High Council Sanctum (Privilege Escalation)
- `5013` — Challenge: Vault Authorization Node (Privilege Escalation)

Ensure the Oracle Cloud **VCN Ingress Security Rules** permit TCP traffic on ports `80`, `443`, and `5003-5013`.

---

## 🚩 Flag Standards & Evaluation

1. **Standard Flag Format**:
   All challenge flags conform to the `flagfall{...}` structure:
   - Example: `flagfall{sql1_un54f3_qu3ry_byp4ss_2026}`
   - Example: `flagfall{the_obvious_door_unlocked}`
2. **Compatibility Aliases**:
   CTFd is configured with alias flag entries (`flag{...}` and `CTF{...}`) alongside `flagfall{...}` to prevent penalizing participants who submit alternative wrapper conventions.
3. **Automated Synchronization**:
   To update or redeploy any category into CTFd, execute `python setup_ctfd.py` inside that category's directory using the platform virtual environment.
