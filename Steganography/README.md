# 🖼️ FlagFall: Civilization — Steganography Suite

This directory contains the **Steganography** challenge category for the FlagFall CTF competition, exploring digital forensic artifact recovery, metadata extraction, Steghide passphrases, and file format structures.

---

## 📋 Challenges Overview (4 Challenges • 400 Total Points)

| # | Challenge Name | Difficulty / Points | Technique | Flag |
|:---:|---|:---:|---|---|
| **01** | **Secrets of the Ancient Archive** | Easy (50 pts) | Appended text hidden after JPEG EOF delimiter (`0xFF 0xD9`) | `flagfall{secrets_of_the_first_scribes}` |
| **02** | **The Hidden Door** | Medium (100 pts) | Password-protected data hidden via Steghide (Passphrase riddle: `wall`) | `flagfall{secrets_behind_the_wall}` |
| **03** | **The Emperor's Hidden Permissions** | Medium-Hard (150 pts) | Forensic inspection of royal decree and privilege hierarchy | `flagfall{archivist}` |
| **04** | **The Pharaoh's Code** | Medium (100 pts) | Image metadata analysis and hexadecimal decoding | `flagfall{secrets_of_the_pharaoh}` |

---

## 📁 Directory Structure

```
Steganography/
├── README.md
├── setup_ctfd.py
└── challenges/
    ├── 01-ancient-archive/
    │   ├── challenge.yml
    │   ├── image_1.jpeg
    │   └── solve.py
    ├── 02-hidden-door/
    │   ├── challenge.yml
    │   ├── image_2.jpeg
    │   └── solve.py
    ├── 03-emperors-permissions/
    │   ├── challenge.yml
    │   ├── image_3.bmp
    │   └── solve.py
    └── 04-pharaohs-code/
        ├── challenge.yml
        ├── image_4.jpeg
        └── solve.py
```

---

## 🚀 CTFd Platform Deployment

To import and sync all challenges directly into CTFd:
```bash
python setup_ctfd.py
```
