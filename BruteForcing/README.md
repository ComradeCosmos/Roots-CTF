# 🛡️ CTF: Directory Brute-Forcing Challenges

> **Era II: The Settlement** — A series of 4 CTF challenges teaching directory and file brute-forcing techniques, from beginner URL guessing to extension fuzzing.

---

## 🎯 Challenge Overview

| # | Challenge | Port | Points | Technique |
|---|-----------|------|--------|-----------|
| 1 | The Obvious Door | 5004 | 75 pts | Manual URL guessing |
| 2 | The Builder's Dictionary | 5005 | 150 pts | Wordlist-based dir brute-force |
| 3 | The Forgotten Backup | 5006 | 150 pts | Dir brute-force (default wordlists) |
| 4 | The Lost Extension | 5007 | 175 pts | File extension fuzzing |

**Landing Page / Dashboard:** `http://<server-ip>:5003`

---

## 🚀 For CTF Organizers — Deployment Guide

### Option 1: Docker Compose (Recommended)

```bash
# 1. Clone the repository
git clone <repo-url>
cd CTF_WEB_APP

# 2. Create your .env file with custom flags
cp .env.example .env

# 3. Edit the flags (use your own unique flags!)
nano .env

# 4. Build and start all challenges
docker-compose up --build -d

# 5. Verify everything is running
docker-compose ps
```

To stop:
```bash
docker-compose down
```

### Option 2: Run Directly with Python

```bash
# 1. Clone the repository
git clone <repo-url>
cd CTF_WEB_APP

# 2. Install dependencies
pip3 install -r requirements.txt

# 3. Create your .env file with custom flags
cp .env.example .env
nano .env

# 4. Start all servers
chmod +x run_all.sh
./run_all.sh

# 5. Stop all servers (Ctrl+C or in another terminal)
chmod +x stop_all.sh
./stop_all.sh
```

### ⚠️ Important: Set Your Own Flags!

The `.env.example` file has placeholder flags. **You must create a `.env` file with your own flags before the event.** The `.env` file is git-ignored so your flags stay secret.

```bash
# .env
FLAG_1=CTF{your_custom_flag_1}
FLAG_2=CTF{your_custom_flag_2}
FLAG_3=CTF{your_custom_flag_3}
FLAG_4=CTF{your_custom_flag_4}
```

---

## 🏁 For Contestants — How to Play

### Prerequisites
Make sure you have these tools installed on your machine (Kali Linux has all of them pre-installed):

```bash
# Install on Ubuntu/Debian
sudo apt install gobuster dirb ffuf

# Install on macOS
brew install gobuster ffuf
```

### Challenge 1: The Obvious Door (75 pts)
> No tools needed — just your browser!

Open `http://<server-ip>:5004` in your browser and try guessing common admin directory names in the URL bar.

### Challenge 2: The Builder's Dictionary (150 pts)
> Tools: Gobuster, Dirb, or FFuf

1. Download the wordlist from the landing page: `http://<server-ip>:5003/download/wordlist.txt`
2. Run a directory brute-force scan:
```bash
gobuster dir -u http://<server-ip>:5005 -w wordlist.txt
```
3. Visit the discovered directory in your browser.

### Challenge 3: The Forgotten Backup (150 pts)
> Tools: Gobuster or Dirb with standard wordlists

1. Download the standard wordlist from the landing page: `http://<server-ip>:5003/download/common.txt` (or use your system's `dirb` wordlist)
2. Run a directory brute-force scan:
```bash
# Using Gobuster with the downloaded common.txt:
gobuster dir -u http://<server-ip>:5006 -w common.txt

# OR on Kali Linux using dirb's built-in list:
dirb http://<server-ip>:5006
```
Explore the discovered directory and its files.

### Challenge 4: The Lost Extension (175 pts)
> Tools: FFuf or Gobuster

1. Download the extensions list from the landing page: `http://<server-ip>:5003/download/extensions.txt`
2. You know the file is called `ledger` — fuzz the extension:
```bash
ffuf -u http://<server-ip>:5007/ledger.FUZZ -w extensions.txt
```
3. Open the discovered file in your browser.

---

## 📂 Project Structure

```
CTF_WEB_APP/
├── .env.example            # Template — copy to .env and set flags
├── .env                    # Your actual flags (git-ignored)
├── .gitignore              # Keeps .env out of the repo
├── README.md               # This file
├── requirements.txt        # Python dependencies (Flask)
├── Dockerfile              # Container image definition
├── docker-compose.yml      # One-command deployment
├── run_all.sh              # Start all servers (non-Docker)
├── stop_all.sh             # Stop all servers (non-Docker)
├── wordlist.txt            # 10-word micro-wordlist (Challenge 2)
├── extensions.txt          # Common file extensions (Challenge 4)
├── landing/
│   └── app.py              # Dashboard & resource downloads (:5003)
├── challenge1/
│   └── app.py              # The Obvious Door (:5004)
├── challenge2/
│   └── app.py              # The Builder's Dictionary (:5005)
├── challenge3/
│   └── app.py              # The Forgotten Backup (:5006)
└── challenge4/
    └── app.py              # The Lost Extension (:5007)
```

---

## 🔧 Customization

| What | How |
|------|-----|
| Change flags | Edit `.env` (never hardcoded in source) |
| Change ports | Edit `app.run(port=...)` in each `app.py` + `docker-compose.yml` |
| Add decoy routes | Add more `@app.route` handlers in challenge `app.py` files |
| Edit wordlists | Modify `wordlist.txt` / `extensions.txt` |

---

## 📝 License

For educational purposes only. Use responsibly.
