# 🚪 FlagFall: Civilization — Directory & File Brute Forcing Suite

A series of 4 web capture-the-flag challenges teaching directory and file brute-forcing techniques, from beginner URL guessing to custom wordlists, backup identification, and file extension fuzzing.

---

## 📋 Challenge Overview (4 Challenges • 550 Total Points)

| # | Challenge Name | Port | Points | Technique | Target Flag |
|:---:|:---|:---:|:---:|:---|:---|
| **01** | **The Obvious Door** | `5004` | 75 | Predictable administrative endpoint discovery | `flagfall{the_obvious_door_unlocked}` |
| **02** | **The Builder's Dictionary** | `5005` | 150 | Target-specific wordlist brute-forcing | `flagfall{custom_wordlist_success}` |
| **03** | **The Forgotten Backup** | `5006` | 150 | Unprotected archive discovery via standard wordlists | `flagfall{common_directory_found}` |
| **04** | **The Lost Extension** | `5007` | 175 | File extension fuzzing on known document stems | `flagfall{extension_fuzzing_master}` |

**Landing Portal & Wordlist Server:** [http://flagfallctf.duckdns.org:5003](http://flagfallctf.duckdns.org:5003)

---

## 🚀 Deployment Guide (For Organizers)

### Option 1: Systemd Service (Production Deployment)

The brute forcing challenges are managed via systemd:
```bash
sudo systemctl status bruteforce-challenges.service
sudo systemctl restart bruteforce-challenges.service
```

### Option 2: Docker Compose

```bash
# 1. Start all containers
docker-compose up --build -d

# 2. Check container status
docker-compose ps

# 3. Stop containers
docker-compose down
```

### Option 3: Python Runner (Local Testing)

```bash
pip3 install -r requirements.txt
chmod +x run_all.sh
./run_all.sh
```

---

## 🎯 Contestant Guide & Walkthroughs

### Prerequisites
Install common directory brute-forcing and fuzzing tools:
```bash
# Ubuntu / Debian
sudo apt update && sudo apt install -y gobuster dirb ffuf

# macOS
brew install gobuster ffuf
```

### Challenge 1: The Obvious Door (75 pts)
- **Target:** `http://flagfallctf.duckdns.org:5004`
- **Method:** Inspect common administrative endpoint names in your browser (`/admin`, `/administrator`, `/login`, etc.).
- **Flag:** `flagfall{the_obvious_door_unlocked}`

### Challenge 2: The Builder's Dictionary (150 pts)
- **Target:** `http://flagfallctf.duckdns.org:5005`
- **Wordlist:** Download custom architectural wordlist from `http://flagfallctf.duckdns.org:5003/download/wordlist.txt`
- **Scan Command:**
  ```bash
  gobuster dir -u http://flagfallctf.duckdns.org:5005 -w wordlist.txt
  ```
- **Flag:** `flagfall{custom_wordlist_success}`

### Challenge 3: The Forgotten Backup (150 pts)
- **Target:** `http://flagfallctf.duckdns.org:5006`
- **Wordlist:** Download common wordlist from `http://flagfallctf.duckdns.org:5003/download/common.txt`
- **Scan Command:**
  ```bash
  gobuster dir -u http://flagfallctf.duckdns.org:5006 -w common.txt
  ```
- **Flag:** `flagfall{common_directory_found}`

### Challenge 4: The Lost Extension (175 pts)
- **Target:** `http://flagfallctf.duckdns.org:5007`
- **Extension List:** Download extensions list from `http://flagfallctf.duckdns.org:5003/download/extensions.txt`
- **Fuzzing Command:**
  ```bash
  ffuf -u http://flagfallctf.duckdns.org:5007/ledger.FUZZ -w extensions.txt
  ```
- **Flag:** `flagfall{extension_fuzzing_master}`

---

## 📁 Project Structure

```
BruteForcing/
├── README.md               # Challenge documentation and walkthroughs
├── requirements.txt        # Python dependencies (Flask)
├── Dockerfile              # Docker container specification
├── docker-compose.yml      # Container orchestration
├── run_all.sh              # Start all challenge servers
├── stop_all.sh             # Terminate challenge servers
├── wordlist.txt            # Custom wordlist for Challenge 2
├── extensions.txt          # File extension dictionary for Challenge 4
├── landing/                # Portal and downloads server (:5003)
├── challenge1/             # The Obvious Door (:5004)
├── challenge2/             # The Builder's Dictionary (:5005)
├── challenge3/             # The Forgotten Backup (:5006)
└── challenge4/             # The Lost Extension (:5007)
```
