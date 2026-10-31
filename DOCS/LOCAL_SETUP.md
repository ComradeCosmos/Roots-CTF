# 🛠️ FlagFall: Roots-CTF — Local Development & Deployment Guide

This document provides a comprehensive, step-by-step onboarding guide for running the entire **FlagFall / Roots-CTF** platform on a local development workstation (macOS, Linux, or Windows).

---

## 📑 Table of Contents
1. [Prerequisites](#1-prerequisites)
2. [Port Allocation & Architecture Matrix](#2-port-allocation--architecture-matrix)
3. [Quick Start: 1-Click Launchers](#3-quick-start-1-click-launchers)
4. [Step-by-Step Manual Environment Setup](#4-step-by-step-manual-environment-setup)
   - [Step 4.1: Python Virtual Environment](#step-41-python-virtual-environment)
   - [Step 4.2: Running the CTFd Platform](#step-42-running-the-ctfd-platform)
   - [Step 4.3: Running the Brute-Forcing Cluster (Ports 5003–5007)](#step-43-running-the-brute-forcing-cluster-ports-50035007)
   - [Step 4.4: Running CyberVault SQL Injection (Port 5008)](#step-44-running-cybervault-sql-injection-port-5008)
   - [Step 4.5: Running IDOR Microservices (Ports 5009–5011)](#step-45-running-idor-microservices-ports-50095011)
   - [Step 4.6: Running Privilege Escalation Microservices (Ports 5012–5013)](#step-46-running-privilege-escalation-microservices-ports-50125013)
   - [Step 4.7: Running OSINT Target Portal (Port 5014)](#step-47-running-osint-target-portal-port-5014)
5. [Automated Challenge Ingestion into CTFd](#5-automated-challenge-ingestion-into-ctfd)
6. [Testing & Health Checks](#6-testing--health-checks)
7. [Troubleshooting & FAQs](#7-troubleshooting--faqs)

---

## 1. Prerequisites

Ensure your development environment meets the following software requirements:

| Tool | Recommended Version | Verification Command |
|---|---|---|
| **Python** | 3.10+ (3.11 recommended) | `python3 --version` |
| **Node.js** | 18.x or 20.x LTS | `node --version` |
| **npm** | 9.x or higher | `npm --version` |
| **Git** | 2.30+ | `git --version` |
| **cURL** | Standard | `curl --version` |
| **Docker** *(Optional for CTFd)* | Docker 24+ / Compose v2 | `docker compose version` |

> [!NOTE]
> macOS users must ensure Xcode Command Line Tools are installed:
> ```bash
> xcode-select --install
> ```

---

## 2. Port Allocation & Architecture Matrix

When the full platform is active, the following local TCP ports are bound:

| Port | Service / Application | Runtime Engine | Directory | Description / Role |
|:---:|:---|:---:|:---|:---|
| **`8000`** | **CTFd Scoring Engine** | Python / Flask (WSGI) | `CTFd/` | Main CTF dashboard, scoreboards, flag submission engine |
| **`5003`** | **Brute-Force Hub** | Python / Flask | `BruteForcing/landing/` | Challenge dashboard & wordlist distribution point |
| **`5004`** | **The Obvious Door** | Python / Flask | `BruteForcing/challenge1/` | Fuzzing challenge: `/admin` discovery |
| **`5005`** | **The Builder's Dictionary** | Python / Flask | `BruteForcing/challenge2/` | Fuzzing challenge: `/granary` custom wordlist |
| **`5006`** | **The Forgotten Backup** | Python / Flask | `BruteForcing/challenge3/` | Fuzzing challenge: `/backup/records.zip` |
| **`5007`** | **The Lost Extension** | Python / Flask | `BruteForcing/challenge4/` | Fuzzing challenge: `/ledger.old` extension fuzzing |
| **`5008`** | **CyberVault (SQLi)** | Python / Flask | `sqSQLInjection/` | Realistic SQL injection vulnerability & repair portal |
| **`5009`** | **The Land Registry** | Node.js / Express | `IDOR/challenge1/` | IDOR / Mass Assignment (`/api/claim-plot`) |
| **`5010`** | **The Lost Directives** | Node.js / Express | `IDOR/challenge2/` | IDOR / Leaked UUID in client JS (`/api/archive`) |
| **`5011`** | **The Blueprint Vault** | Node.js / Express | `IDOR/challenge3/` | IDOR / File download parameter tampering (`/download`) |
| **`5012`** | **High Council Sanctum** | Node.js / Express | `Privilege_escalation/challenge1/` | PrivEsc / Base64 session cookie tampering |
| **`5013`** | **Vault Authorization Node** | Node.js / Express | `Privilege_escalation/challenge2/` | PrivEsc / JWT `alg: "none"` signature bypass |
| **`5014`** | **The Nexus Breakout** | Node.js / Express | `OSINT/challenge1/` | OSINT developer recovery gateway & social dossier |

---

## 3. Quick Start: 1-Click Launchers

The repository provides launch scripts to get the core CTFd platform online quickly.

### On macOS / Linux:
```bash
# Make the launch script executable (first time only)
chmod +x start.sh

# Run CTFd
./start.sh
```

### On Windows:
Double-click `start.bat` or run in Command Prompt:
```cmd
start.bat
```

CTFd will now be accessible at: **`http://localhost:8000`**

---

## 4. Step-by-Step Manual Environment Setup

To run the complete platform—including all live challenge services—follow these step-by-step instructions.

### Step 4.1: Python Virtual Environment

It is strongly recommended to use a single shared virtual environment at the repository root.

```bash
# Navigate to repository root
cd /path/to/Roots-CTF

# Create Python virtual environment
python3 -m venv .venv

# Activate virtual environment
# On macOS / Linux:
source .venv/bin/activate
# On Windows (cmd):
# .venv\Scripts\activate.bat
# On Windows (PowerShell):
# .venv\Scripts\Activate.ps1

# Upgrade pip
pip install --upgrade pip
```

---

### Step 4.2: Running the CTFd Platform

Install CTFd dependencies and start the local development server:

```bash
cd CTFd
pip install -r requirements.txt

# Start CTFd on port 8000
python serve.py --port 8000
```

1. Open your browser to `http://localhost:8000`.
2. Follow the setup wizard to create an Administrator account.
3. Keep this terminal window open.

---

### Step 4.3: Running the Brute-Forcing Cluster (Ports 5003–5007)

Open a **new terminal tab/window**:

```bash
cd /path/to/Roots-CTF
source .venv/bin/activate

cd BruteForcing
pip install -r requirements.txt

# Option A: Run all services in background via script
chmod +x run_all.sh
./run_all.sh

# Option B: Run each manually if testing individually:
# python landing/app.py &    # Binds to 5003
# python challenge1/app.py & # Binds to 5004
# python challenge2/app.py & # Binds to 5005
# python challenge3/app.py & # Binds to 5006
# python challenge4/app.py & # Binds to 5007
```

Verify services:
- Landing Hub: `http://localhost:5003`
- Challenges: `http://localhost:5004` through `http://localhost:5007`

---

### Step 4.4: Running CyberVault SQL Injection (Port 5008)

Open a **new terminal tab/window**:

```bash
cd /path/to/Roots-CTF
source .venv/bin/activate

cd sqSQLInjection
pip install -r requirements.txt

# Start the CyberVault service
PORT=5008 python server.py
```

Access CyberVault at: **`http://localhost:5008`**

> [!TIP]
> You can run the automated test suite to verify the SQLi challenge environment:
> ```bash
> pytest tests/ -v
> ```

---

### Step 4.5: Running IDOR Microservices (Ports 5009–5011)

Open a **new terminal tab/window**:

```bash
cd /path/to/Roots-CTF/IDOR

# Install dependencies for all 3 challenges
(cd challenge1 && npm install)
(cd challenge2 && npm install)
(cd challenge3 && npm install)

# Start all three servers
chmod +x start_service.sh
./start_service.sh
```

- Challenge 1 (The Land Registry): `http://localhost:5009`
- Challenge 2 (The Lost Directives): `http://localhost:5010`
- Challenge 3 (The Blueprint Vault): `http://localhost:5011`

---

### Step 4.6: Running Privilege Escalation Microservices (Ports 5012–5013)

Open a **new terminal tab/window**:

```bash
cd /path/to/Roots-CTF/Privilege_escalation

# Install dependencies for both challenges
(cd challenge1 && npm install)
(cd challenge2 && npm install)

# Start both servers
chmod +x start_service.sh
./start_service.sh
```

- Challenge 1 (High Council Sanctum): `http://localhost:5012`
- Challenge 2 (Vault Authorization Node): `http://localhost:5013`

---

### Step 4.7: Running OSINT Target Portal (Port 5014)

```bash
cd /path/to/Roots-CTF/OSINT

# Start the portal
chmod +x start_service.sh
./start_service.sh
```

Target Portal: `http://localhost:5014`

---

## 5. Automated Challenge Ingestion into CTFd

Once CTFd is running on `http://localhost:8000` and you have completed the initial admin wizard, you can populate all challenges, hints, point values, flags, and attachments automatically using the provided REST API provisioning scripts.

### Step 1: Generate a CTFd Admin API Token
1. Log in to `http://localhost:8000` as an administrator.
2. Click on **Settings** (top right profile icon -> Settings).
3. Navigate to the **Access Tokens** tab.
4. Click **Generate Token**.
5. Set an expiration date and click **Generate**.
6. Copy the generated token string.

### Step 2: Run Provisioning Scripts
In your terminal with the virtual environment activated, run `setup_ctfd.py` for each category:

```bash
export CTFD_TOKEN="your_copied_api_token_here"
export CTFD_URL="http://localhost:8000"

# 1. Cryptography (8 Challenges)
python Cryptography/setup_ctfd.py --url $CTFD_URL --token $CTFD_TOKEN

# 2. Steganography (4 Challenges)
python Steganography/setup_ctfd.py --url $CTFD_URL --token $CTFD_TOKEN

# 3. Forensics (2 Challenges)
python Forensics/setup_ctfd.py --url $CTFD_URL --token $CTFD_TOKEN

# 4. Brute Forcing (4 Challenges)
python BruteForcing/setup_ctfd.py --url $CTFD_URL --token $CTFD_TOKEN

# 5. SQL Injection (1 Challenge)
python sqSQLInjection/setup_ctfd.py --url $CTFD_URL --token $CTFD_TOKEN

# 6. IDOR (3 Challenges)
python IDOR/setup_ctfd.py --url $CTFD_URL --token $CTFD_TOKEN

# 7. Privilege Escalation (2 Challenges)
python Privilege_escalation/setup_ctfd.py --url $CTFD_URL --token $CTFD_TOKEN

# 8. OSINT (3 Challenges)
python OSINT/setup_ctfd.py --url $CTFD_URL --token $CTFD_TOKEN
```

All 24 challenges will now be fully provisioned in CTFd with descriptions, points, flags, progressive hints, and downloadable files attached.

---

## 6. Testing & Health Checks

Execute the following bash loop to verify all local endpoints respond with HTTP 200 OK:

```bash
for port in 8000 5003 5004 5005 5006 5007 5008 5009 5010 5011 5012 5013 5014; do
    echo -n "Checking port $port: "
    curl -s -o /dev/null -w "%{http_code}\n" "http://localhost:$port/" || echo "FAILED"
done
```

**Expected output:**
```text
Checking port 8000: 200 (or 302 if redirecting to setup/login)
Checking port 5003: 200
Checking port 5004: 200
Checking port 5005: 200
Checking port 5006: 200
Checking port 5007: 200
Checking port 5008: 200
Checking port 5009: 200
Checking port 5010: 200
Checking port 5011: 200
Checking port 5012: 200
Checking port 5013: 200
Checking port 5014: 200
```

---

## 7. Troubleshooting & FAQs

### Q: Port already in use (`Address already in use` or `EADDRINUSE`)
**A:** Another instance or background process is holding the port. Find and terminate the process:
```bash
# On macOS / Linux:
lsof -i :5008
# Kill the PID found
kill -9 <PID>
```
To shut down all background brute-forcing services cleanly:
```bash
./BruteForcing/stop_all.sh
```

### Q: CyberVault SQLite database locked
**A:** If intense concurrent tests were run, the database file `sqSQLInjection/data/cybervault.db` might have an active lock or corrupted WAL journal. Reset the database to seed condition:
```bash
cd sqSQLInjection
python -c "from app import create_app; from app.db import init_db; app = create_app(); app.app_context().push(); init_db()"
```
Or send a POST request to `/reset` from your browser or via curl:
```bash
curl -X POST http://localhost:5008/reset
```

### Q: Node modules missing error (`Cannot find module 'express'`)
**A:** Run `npm install` inside that specific challenge folder:
```bash
cd IDOR/challenge1 && npm install
```

### Q: How do I tear down all running services?
```bash
# Terminate node processes
pkill -f node || true

# Terminate Python challenge processes
pkill -f "python server.py" || true
pkill -f "python challenge" || true
pkill -f "python landing" || true
```

