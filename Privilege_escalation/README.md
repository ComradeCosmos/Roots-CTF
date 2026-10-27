# ⚡ Privilege Escalation Challenges

This directory contains the **Privilege Escalation** challenge suite for FlagFall CTF, exploring client-side trust assumptions and state tampering.

---

## 🎯 Challenges Overview

| # | Challenge Name | Port | Points | Technique / Vulnerability | Primary Flag |
|:---:|:---|:---:|:---:|:---|:---|
| **01** | **High Council Sanctum** | `5012` | 150 | Base64 cookie tampering & role forgery (`session_token`) | `flagfall{b4s3n_c00k13_t4mp3r1ng_p3rv1l3g3_2026}` |

---

## 🚀 Running the Service

### Prerequisites
- Node.js 18+ & npm

### Install Dependencies
```bash
cd challenge1 && npm install && cd ..
```

### Start the Service
```bash
chmod +x start_service.sh
./start_service.sh
```

### Import into CTFd
```bash
python setup_ctfd.py
```
