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
| **Archived Footprint Dossier** | [http://flagfallctf.duckdns.org:5014/archive](http://flagfallctf.duckdns.org:5014/archive) |
| **Target Flag** | `flagfall{N3xuS_V1b3_0s1n7_m4573r}` |

---

## 📖 Narrative & Storyline

A stealthy AI/tech startup named **NexusVibe** recently went offline overnight, and its elusive founder has vanished. Rumors are swirling across underground channels that they were either hacked or leaked proprietary neural weights before shutting down.

Word on the underground forum is that the recovery credentials to their internal developer dashboard are hidden in plain sight across their public digital footprint. Can you piece together the breadcrumbs, access their developer portal, and retrieve the company's ultimate secret?

---

## 🗺️ Challenge Architecture & Flow

```mermaid
flowchart TD
    A["[Start] Challenge Prompt & Clue"] --> B["Find Social Footprint (@nexusvibe_tech / /archive)"]
    B --> C["Inspect Bio / Profile Description"]
    C --> D["Discover Portal URL: flagfallctf.duckdns.org:5014"]
    B --> E["Analyze Feed Grid & Navigate to Post #5"]
    E --> F["Extract Credentials Clues:\n• Founder Email: founder@nexusvibe.ai\n• Founding Year: October 2024\n• Passcode Policy: vibe_YYYY!"]
    F --> G["Reconstruct Passcode: vibe_2024!"]
    D & G --> H["Authenticate at Developer Portal (/api/login)"]
    H --> I["Access Neural Core Vault Dashboard (/dashboard)"]
    I --> J["Retrieve Target Flag:\nflagfall{N3xuS_V1b3_0s1n7_m4573r}"]
```

---

## 📱 Social Footprint Setup (Instagram / Social Profile)

For organizers wanting to run this challenge on live Instagram, the pre-rendered 800x800 graphical assets are provided in [`assets/`](file:///c:/Users/alkes/.gemini/antigravity-ide/scratch/Roots-CTF/OSINT/assets).

### Profile Setup:
- **Handle:** `@nexusvibe_tech` (or `@nexusvibe_official`)
- **Display Name:** NexusVibe Technologies
- **Bio:**
  ```text
  NexusVibe Official // Building the future of autonomous intelligence. [Status: OFFLINE]
  🔗 https://flagfallctf.duckdns.org:5014
  ```
- **Profile Picture:** [`assets/nexusvibe_avatar.png`](file:///c:/Users/alkes/.gemini/antigravity-ide/scratch/Roots-CTF/OSINT/assets/nexusvibe_avatar.png)
- **Following:** 5 relevant AI/tech accounts (e.g. `@openai`, `@anthropic`, `@deepmind`, `@github`, `@ycombinator`).

### Post Grid Setup (5 Posts):
All post graphics are generated in `assets/`:

1. **Post 1:** [`assets/post1_launch.png`](file:///c:/Users/alkes/.gemini/antigravity-ide/scratch/Roots-CTF/OSINT/assets/post1_launch.png)
   - *Caption:* `Excited to announce the public reveal of NexusVibe! 🚀 We are pioneering autonomous intelligence nodes to redefine low-latency agent orchestration. #NexusVibe #AI #TechLaunch #StartupLife`
2. **Post 2:** [`assets/post2_tech.png`](file:///c:/Users/alkes/.gemini/antigravity-ide/scratch/Roots-CTF/OSINT/assets/post2_tech.png)
   - *Caption:* `Under the hood of the Neural Bridge v1.0. ⚡ 4,000+ commits this quarter and sub-2ms round-trip latency across our multi-region nodes. #Infrastructure #SystemsEngineering #Golang #Rust`
3. **Post 3:** [`assets/post3_funding.png`](file:///c:/Users/alkes/.gemini/antigravity-ide/scratch/Roots-CTF/OSINT/assets/post3_funding.png)
   - *Caption:* `Thrilled to close our $4.2M Seed Round led by Apex Frontiers! 💼 Grateful to our partners who share our belief in decentralized machine cognitive architectures. #VentureCapital #SeedRound #Startups`
4. **Post 4:** [`assets/post4_portal.png`](file:///c:/Users/alkes/.gemini/antigravity-ide/scratch/Roots-CTF/OSINT/assets/post4_portal.png)
   - *Caption:* `The internal developer portal is now online for all certified personnel. Remember to route your telemetry through the central gateway. Security first! 🛡️ #DeveloperExperience #CloudNative #DevSecOps`
5. **Post 5 (The Key Clue):** [`assets/post5_founder_note.png`](file:///c:/Users/alkes/.gemini/antigravity-ide/scratch/Roots-CTF/OSINT/assets/post5_founder_note.png)
   - *Caption:*
     ```text
     Throwback to Day 1 when NexusVibe was founded in October 2024! 🎂 What started as a late-night whiteboard session turned into an autonomous intelligence revolution. 💡

     To all engineering personnel who submitted access tickets:
     Our root recovery account is founder@nexusvibe.ai
     As declared in our internal standard security policy, emergency maintenance passcodes always follow the strict format: vibe_<founding_year>!

     Keep your recovery keys safe! 🔐 #NexusVibe #FoundersJourney #October2024 #DevOps #SecurityPolicy
     ```

> [!NOTE]  
> A built-in, standalone interactive simulation of this Instagram profile is hosted live on the challenge service at [`/archive`](http://flagfallctf.duckdns.org:5014/archive) to ensure contestants who cannot access Instagram due to firewalls or login barriers can still solve the challenge reliably.

---

## 🔍 Detailed Walkthrough & Solution

### Step 1: Reconnaissance
1. Navigate to the developer portal login page at `http://flagfallctf.duckdns.org:5014`.
2. Notice the warning badge `OFFLINE // MAINTENANCE RECOVERY` and footer link to the social footprint.
3. Access the social profile either by searching for `@nexusvibe_tech` or clicking `Inspect Archived Social Dossier` (`/archive`).

### Step 2: Extracting Credentials
1. Browse to **Post #5** on the profile grid.
2. Read the post image and caption:
   - **Account ID:** `founder@nexusvibe.ai`
   - **Founding Date:** October **2024**
   - **Password Format:** `vibe_<founding_year>!`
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
[*] Step 1: Performing OSINT reconnaissance on http://localhost:5014/archive...
[+] Retrieved public social dossier.
[+] Found Root Account: founder@nexusvibe.ai
[+] Reconstructed recovery passcode: vibe_2024!
[*] Step 2: Attempting portal authentication with (founder@nexusvibe.ai, vibe_2024!)...
[+] Login response: {'success': True, 'redirect': '/dashboard'}
[*] Step 3: Accessing authenticated dashboard at http://localhost:5014/dashboard...

[+] Flag successfully retrieved: flagfall{N3xuS_V1b3_0s1n7_m4573r}
```

---

## 🚀 Deployment

### Local / Standalone:
```bash
cd challenge1
npm install
PORT=5014 node server.js
```

### Automatic CTFd Database Import:
```bash
python setup_ctfd.py
```



---

## 💻 Challenge 3: The Phantom Commit (Git Trace)

| Property | Value |
|---|---|
| **Challenge Name** | The Phantom Commit |
| **Category** | OSINT (Open Source Intelligence) |
| **Difficulty** | Easy – Medium |
| **Points** | 100 pts |
| **Target Profile** | [https://github.com/Yashasvi1202](https://github.com/Yashasvi1202) |
| **Target Repository** | [https://github.com/Yashasvi1202/OSINT](https://github.com/Yashasvi1202/OSINT) |
| **Target Flag** | lagfall{F0UNd_THE_FL@G_GFhvfywdvGDyajnr} |

### Narrative & Storyline
Yash, a student developer, was working late into the night building a utility application for a campus project. After finalizing the features, he pushed a major code refactor to his public repository and announced that the tool was ready for deployment. On the surface, the repository appears clean, well-structured, and production-ready.

### Walkthrough & Architecture
1. **Search Developer Profile**: Navigate to developer profile (https://github.com/Yashasvi1202).
2. **Locate Target Repository**: Inspect repositories and find OSINT.
3. **Inspect Repository**: Review repository files (id_password.c, quadratic.c).
4. **Access Commit History**: Click on 'Commits' or browse git commit log.
5. **Analyze Deleted / Early Commits**: Inspect commit 77b43d (quadratic.c).
6. **Retrieve Flag**: Extract the leaked flag comment from line 37:
   lagfall{F0UNd_THE_FL@G_GFhvfywdvGDyajnr}
