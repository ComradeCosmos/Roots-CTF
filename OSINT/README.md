# 🔍 FlagFall CTF: OSINT Track — The Nexus Breakout

> **Open Source Intelligence (OSINT) Challenge Suite**  
> Uncover digital breadcrumbs, reconstruct lost corporate identity, and penetrate an offline AI startup's recovery gateway.

---

## 📌 Challenge Overview

| Property | Value |
|---|---|
| **Challenge Name** | The Nexus Breakout (NexusVibe OSINT) |
| **Category** | OSINT (Open Source Intelligence) |
| **Difficulty** | Easy – Medium |
| **Points** | 150 pts |
| **Target Service** | [http://flagfallctf.duckdns.org:5014](http://flagfallctf.duckdns.org:5014) |
| **Live Instagram Presence** | `@nexusvibe.ai` (found through reconnaissance) |
| **Target Flag** | `flagfall{N3xuS_V1b3_0s1n7_m4573r}` |

---

## 📖 Narrative & Storyline

A stealthy AI/tech startup named **NexusVibe** recently went offline overnight, and its elusive founder has vanished. Rumors are swirling across underground channels that their developer recovery scheme was accidentally exposed through their public digital footprint.

Word on the underground forum is that the recovery credentials to their internal developer dashboard are hidden across their public social media presence. Can you piece together the breadcrumbs, track down their official Instagram page, and breach the developer portal to retrieve the company's ultimate secret?

---

## 🗺️ Challenge Architecture & OSINT Flow

```mermaid
flowchart TD
    A["[Start] Challenge Prompt & Portal (flagfallctf.duckdns.org:5014)"] --> B["Inspect Portal Reconnaissance Surface:\n• HTML Source Comments\n• /robots.txt\n• /.well-known/security.txt\n• Company Apex Domain: nexusvibe.ai"]
    B --> C["Discover Official Instagram Handle:\n@nexusvibe.ai"]
    C --> D["Navigate to Instagram Search / Profile: @nexusvibe.ai"]
    D --> E["Inspect Feed Grid & Locate Key Post #5"]
    E --> F["Extract Credentials Clues:\n• Founder Email: founder@nexusvibe.ai\n• Founding Date: October 2024\n• Passcode Scheme: vibe_YYYY!"]
    F --> G["Reconstruct Passcode: vibe_2024!"]
    G --> H["Authenticate at Developer Portal (/api/login)"]
    H --> I["Access Neural Core Vault Dashboard (/dashboard)"]
    I --> J["Retrieve Target Flag:\nflagfall{N3xuS_V1b3_0s1n7_m4573r}"]
```

---

## 🕵️ Reconnaissance Vectors (How Contestants Find the Instagram Page)

Contestants must actively investigate the target using standard web reconnaissance techniques—no direct link is provided:

1. **Company Domain & Identity Discovery:**
   - The developer portal specifies the entity as **NexusVibe Technologies** operating on domain `nexusvibe.ai`.
   - Searching Instagram for `nexusvibe.ai` or `NexusVibe` immediately identifies the official handle **`@nexusvibe.ai`**.

2. **Web Robot Instructions (`/robots.txt`):**
   - Navigating to `http://flagfallctf.duckdns.org:5014/robots.txt` displays:
     ```text
     User-agent: *
     Disallow: /dashboard
     Disallow: /api/
     # Internal Security Policy: Corporate social announcements published exclusively on Instagram (@nexusvibe.ai).
     # Do not leak emergency recovery passcodes in public post media or captions.
     ```

3. **Security Disclosure (`/.well-known/security.txt`):**
   - Querying `http://flagfallctf.duckdns.org:5014/.well-known/security.txt` yields:
     ```text
     Contact: mailto:founder@nexusvibe.ai
     # Public Intelligence Note: Official startup updates & founder timeline available on Instagram: @nexusvibe.ai
     ```

4. **Source Code & Console Inspection:**
   - Viewing the portal page source reveals developer comments and author metadata pointing to `nexusvibe.ai`.

---

## 🔍 Detailed Walkthrough & Solution

### Step 1: Reconnaissance
1. Browse to `http://flagfallctf.duckdns.org:5014`.
2. Inspect `robots.txt` or search Instagram for the startup's handle `nexusvibe.ai`.
3. Locate the official profile: **`@nexusvibe.ai`**.

### Step 2: Extracting Credentials from Post #5
1. Browse the post grid on `@nexusvibe.ai` and open **Post #5**.
2. Examine the post graphic and caption:
   - **Account ID:** `founder@nexusvibe.ai`
   - **Founding Date:** October **2024**
   - **Passcode Format:** `vibe_<founding_year>!`
3. Reconstruct the recovery passcode:
   $$\text{Password} = \text{"vibe\_"} + 2024 + \text{"!"} = \text{"vibe\_2024!"}$$

### Step 3: Portal Login & Flag Capture
1. Return to the portal at `http://flagfallctf.duckdns.org:5014`.
2. Enter:
   - **Username / Email:** `founder@nexusvibe.ai`
   - **Password:** `vibe_2024!`
3. Click **Authenticate Gateway**.
4. The system validates the credentials, establishes a session, and redirects to `/dashboard`.
5. The flag is displayed in the green decrypted vault banner:
   ```text
   flagfall{N3xuS_V1b3_0s1n7_m4573r}
   ```

---

## ⚡ Automated Verification

Run the automated solver script:
```bash
python solve.py http://localhost:5014
```
**Output:**
```text
[*] Targeting NexusVibe Developer Portal: http://localhost:5014
[*] Step 1: Performing OSINT reconnaissance on http://localhost:5014/robots.txt...
[+] Discovered Instagram handle from robots.txt: @nexusvibe.ai
[+] Found Root Account: founder@nexusvibe.ai
[+] Reconstructed recovery passcode: vibe_2024!
[*] Step 2: Attempting portal authentication with (founder@nexusvibe.ai, vibe_2024!)...
[+] Login response: {'success': True, 'redirect': '/dashboard'}
[*] Step 3: Accessing authenticated dashboard at http://localhost:5014/dashboard...

[+] Flag successfully retrieved: flagfall{N3xuS_V1b3_0s1n7_m4573r}
```
