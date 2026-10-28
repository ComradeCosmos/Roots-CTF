# ⚡ Privilege Escalation Challenges

This directory contains the **Privilege Escalation** challenge suite for FlagFall CTF, exploring client-side trust assumptions, cookie state tampering, and cryptographic token algorithm confusion.

---

## 📋 Challenge Matrix

| # | Challenge Name | Port | Points | Technique / Vulnerability | Flag |
|:---:|:---|:---:|:---:|:---|:---|
| **01** | **High Council Sanctum** | `5012` | 150 | Base64 cookie tampering (`session_token`) | `flagfall{b4s3n_c00k13_t4mp3r1ng_p3rv1l3g3_2026}` |
| **02** | **Vault Authorization Node** | `5013` | 175 | JWT `alg: "none"` algorithm confusion (`jwt_session`) | `flagfall{jwt_n0n3_4lg0r1thm_fl4w_2026}` |

---

## 🛠️ Challenge Architecture & Solutions

### 1. High Council Sanctum (Port 5012)
- **Concept**: Web application parses client privileges directly from an unverified Base64-encoded cookie.
- **Default State**:
  ```json
  {"user":"Settler_104","role":"Citizen"}
  ```
  Base64: `eyJ1c2VyIjoiU2V0dGxlcl8xMDQiLCJyb2xlIjoiQ2l0aXplbiJ9`
- **Exploitation**:
  1. Base64 decode the cookie.
  2. Change `"role": "Citizen"` to `"role": "Archon"`.
  3. Re-encode payload: `eyJ1c2VyIjoiU2V0dGxlcl8xMDQiLCJyb2xlIjoiQXJjaG9uIn0=`
  4. Update cookie and refresh the page to retrieve the flag.

### 2. Vault Authorization Node (Port 5013)
- **Concept**: Authentication relies on stateless JSON Web Tokens. The gateway trusts the token header's `alg` specification.
- **Default State**:
  - Header: `{"alg":"HS256","typ":"JWT"}`
  - Payload: `{"user":"Settler_104","role":"Citizen"}`
  - Signature: `signature_hash_placeholder`
- **Exploitation**:
  1. Decode token header and payload.
  2. Change header algorithm to `none`: `{"alg":"none","typ":"JWT"}` -> Base64URL: `eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0`
  3. Change payload role to `Archon`: `{"user":"High_Archon","role":"Archon"}` -> Base64URL: `eyJ1c2VyIjoiSGlnaF9BcmNob24iLCJyb2xlIjoiQXJjaG9uIn0`
  4. Assemble unsigned JWT (`<header>.<payload>.`):
     ```
     eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJ1c2VyIjoiSGlnaF9BcmNob24iLCJyb2xlIjoiQXJjaG9uIn0.
     ```
  5. Set cookie `jwt_session` and reload to receive the flag.

---

## 🚀 Running the Services

```bash
chmod +x start_service.sh
./start_service.sh
```

## 📥 CTFd Integration

To import or sync these challenges with CTFd:
```bash
python setup_ctfd.py
```

