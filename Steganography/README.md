# Steganography Challenges — Roots CTF

This directory contains the **Steganography** challenge category for the Roots CTF competition.

## Challenges Overview

| # | Challenge Name | Difficulty / Points | Technique | Key / Flag |
|---|---|---|---|---|
| 1 | **Secrets of the Ancient Archive** | Easy (50 pts) | Appended text hidden after JPEG EOF delimiter (`0xFF 0xD9`) | `flag{secrets_of_the_first_scribes}` |
| 2 | **The Hidden Door** | Medium (100 pts) | Password-protected data hidden via Steghide (Passphrase riddle: `wall`) | `flag{secrets_behind_the_wall}` |
| 3 | **The Emperor's Hidden Permissions** | Medium-Hard (150 pts) | Forensic inspection of royal decree and privilege hierarchy | `flag{administrator}` / `flag{the_administrator}` |
| 4 | **The Pharaoh's Code** | Medium (100 pts) | Image metadata analysis and hexadecimal decoding | `flag{secrets_of_the_pharaoh}` |

## Directory Structure

```
Steganography/
├── README.md
├── setup_ctfd.py
├── Challenge 1 Secrets of the Ancient.txt
├── challenges/
│   ├── 01-ancient-archive/
│   │   ├── challenge.yml
│   │   ├── image_1.jpeg
│   │   └── solve.py
│   ├── 02-hidden-door/
│   │   ├── challenge.yml
│   │   ├── image_2.jpeg
│   │   └── solve.py
│   ├── 03-emperors-permissions/
│   │   ├── challenge.yml
│   │   ├── image_3.jpg
│   │   └── solve.py
│   └── 04-pharaohs-code/
│       ├── challenge.yml
│       ├── image_4.jpeg
│       └── solve.py
```

## Deployment

To import and sync all challenges into CTFd, run:
```bash
python setup_ctfd.py
```
