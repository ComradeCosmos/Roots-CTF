# 🔍 IDOR (Insecure Direct Object Reference) Challenges

This directory contains the **IDOR** challenge suite for FlagFall CTF, teaching parameter tampering, client asset reconnaissance, and mass assignment vulnerabilities across automated settlement infrastructure.

---

## 🎯 Challenges Overview

| # | Challenge Name | Port | Points | Technique / Vulnerability | Primary Flag |
|:---:|:---|:---:|:---:|:---|:---|
| **01** | **The Land Registry** | `5009` | 100 | Mass Assignment via JSON object merge (`/api/claim-plot`) | `flagfall{m4ss_4ss1gnm3nt_c0unc1l_cl41m_2026}` |
| **02** | **The Lost Directives** | `5010` | 150 | UUID Reconnaissance via exposed client scripts (`/js/app.js`) | `flagfall{uu1d_l34k_j5_r3c0n_2026}` |
| **03** | **The Blueprint Vault** | `5011` | 150 | Direct Object Reference parameter tampering (`/download?file=...`) | `flagfall{d1r3ct0ry_tr4v3rs4l_f1l3_l34k_2026}` |

---

## 🚀 Running the Services

### Prerequisites
- Node.js 18+ & npm

### Install Dependencies
```bash
cd challenge1 && npm install && cd ..
cd challenge2 && npm install && cd ..
cd challenge3 && npm install && cd ..
```

### Start All Services
```bash
chmod +x start_service.sh
./start_service.sh
```

### Import into CTFd
```bash
python setup_ctfd.py
```
