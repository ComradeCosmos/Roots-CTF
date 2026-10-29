# 🔬 FlagFall: Civilization — Forensics Suite

This directory contains the **Digital Forensics** challenge category for the FlagFall CTF competition, exploring web server access log analysis, packet capture (PCAP) inspection, stream carving, PowerShell script reversing, and timeline reconstruction.

---

## 📋 Challenges Overview (3 Challenges • 350 Total Points)

| # | Challenge Name | Difficulty / Points | Technique | Flag |
|:---:|---|:---:|---|---|
| **01** | **Hidden in the Access Logs** | Easy (100 pts) | Log carving & hex reconstruction of anomalous HTTP request paths | `flagfall{1nsp3ct1ng_th3_l0gs}` |
| **02** | **ZIP Over the Wire** | Easy–Medium (150 pts) | Wireshark PCAP HTTP object export & ZIP artifact carving | `flagfall{z1p_ov3r_n3tw0rk_c@ptur3}` |
| **03** | **The Silent Script** | Easy–Medium (100 pts) | PowerShell script reversing, variable reassembly & Base64 decoding | `flagfall{decode_the_script}` |

---

## 📁 Directory Structure

```
Forensics/
├── README.md
├── setup_ctfd.py
└── challenges/
    ├── 01-hidden-in-the-access-logs/
    │   ├── challenge.yml
    │   ├── apache_access_ctf.log
    │   └── solve.py
    ├── 02-zip-over-the-wire/
    │   ├── challenge.yml
    │   ├── zip_download_forensics_flooded.pcap
    │   └── solve.py
    └── 03-ps-script-reverse/
        ├── challenge.yml
        ├── silent_script.ps1
        ├── solve.py
        ├── README.md
        └── solution.md
```

---

## 🔍 Challenge Details & Walkthroughs

### 1. Hidden in the Access Logs
- **Points:** 100
- **Category:** Forensics
- **Artifact:** `apache_access_ctf.log`
- **Objective:** Analyze the provided Apache HTTP access log, identify anomalous requests containing hexadecimal substrings, sort them in chronological order, and decode the hex string to recover the destination URL (`https://pastebin.com/raw/8QmWxjSP`).
- **Flag:** `flagfall{1nsp3ct1ng_th3_l0gs}`

### 2. ZIP Over the Wire
- **Points:** 150
- **Category:** Forensics
- **Artifact:** `zip_download_forensics_flooded.pcap`
- **Objective:** Open the packet capture in Wireshark or via script, filter for HTTP transactions, locate the request for `/downloads/backup.zip` from client `192.168.56.101` to server `192.168.56.20`, carve out the downloaded ZIP archive, and read `flag.txt`.
- **Flag:** `flagfall{z1p_ov3r_n3tw0rk_c@ptur3}`

### 3. The Silent Script
- **Points:** 100
- **Category:** Forensics
- **Artifact:** `silent_script.ps1`
- **Objective:** Analyze the recovered PowerShell diagnostic script, disregard decoy markers, identify contributing variables (`$partA` and `$partB`), concatenate them in the order executed by the script, and Base64-decode the reconstructed string to recover the flag.
- **Flag:** `flagfall{decode_the_script}`

---

## ⚡ Automated Verification

Each challenge contains an automated solver:

```bash
# Challenge 1
python challenges/01-hidden-in-the-access-logs/solve.py

# Challenge 2
python challenges/02-zip-over-the-wire/solve.py

# Challenge 3
python challenges/03-ps-script-reverse/solve.py
```

---

## 🚀 CTFd Platform Deployment

To import and sync all Forensics challenges directly into CTFd:
```bash
python setup_ctfd.py
```
