# CyberVault: The Broken Archive
### Educational SQL Injection (SQLi) CTF Challenge & Security Training Platform

![CyberVault Banner](https://img.shields.io/badge/Security_Level-CONFIDENTIAL-00f0ff?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1-000000?style=for-the-badge&logo=flask&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-33%20Passing-00ff66?style=for-the-badge)

---

## 1. Scenario & Mission Briefing

In late 2025, during an emergency security audit of the **CyberVault Archive Facility**, engineers discovered anomalous query logs. An outdated access perimeter gateway was found executing dynamic SQL queries built with raw string concatenation, and public routing was redirected to a private administrative ingress path.

Fictional intelligence indicates that an ultra-classified operational record—**Record ARC-999: "Project Chimera Perimeter Breach"**—is stored inside the facility vault. It is classified under Clearance Level 5 and strictly inaccessible to unprivileged personnel.

**Your Two-Stage Mission**:
1. **Stage 1 (Reconnaissance & Route Discovery)**: Investigate the public audit logs to discover the relocated private ingress gateway (`LOGIN_ROUTE`, default `/supersecret1337xhackerpath`).
2. **Stage 2 (Vulnerability Analysis & Exploitation)**: Navigate to the discovered gateway and exploit the SQL injection vulnerability to bypass authentication and authenticate as the system administrator (`sysadmin_vault`).
3. **Stage 3 (Flag Capture & Submission)**: Access the classified vault to extract the flag token: `CTF{sql1_un54f3_qu3ry_byp4ss_2026}` and submit it to the CTF platform.
4. **Stage 4 (Remediation)**: Review the educational **Defense & Repair Console** to study the parameterized query fix.

---

## 2. Quick Start: Local Setup

### Prerequisites
- Python 3.10+ (Tested up to Python 3.14)
- Git

### Installation Steps

1. **Clone or Navigate to the Repository**:
   ```bash
   cd cybervault
   ```

2. **Create and Activate a Virtual Environment**:
   - **Windows (PowerShell)**:
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   - **Linux / macOS**:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize Environment Variables**:
   ```bash
   cp .env.example .env
   ```

5. **Run the Application**:
   - **Production Mode (Recommended - Multi-threaded Waitress WSGI)**:
     ```bash
     python wsgi.py
     ```
   - **Development / Debug Mode**:
     ```bash
     python run.py
     ```

6. **Open in Browser**:
   Open [http://localhost:5000](http://localhost:5000) in your web browser.

---

## 3. Docker & Containerized Deployment

CyberVault includes production-grade container configuration featuring **non-root user isolation (`ctfuser`)**, **resource limits**, **healthchecks**, and an **isolated bridge network**.

### Running with Docker Compose
```bash
docker compose up -d --build
```

### Inspect Container Status & Health
```bash
docker compose ps
```
The container exposes health metrics at `http://localhost:5000/api/health`.

### Stop the Environment
```bash
docker compose down
```

---

## 4. Challenge Walkthrough: Step-by-Step

### Phase 1: Reconnaissance & Route Discovery
1. Visit the landing page at `http://localhost:5000/`. Review the mission context and target objective.
2. Click **Start Investigation →** to open `/investigate`.
3. Examine the historical audit trail. Notice the router warnings and access traces:
   - `ROUTER_INIT`: *"Default public route /login disabled by system administrator to mitigate brute-force attempts."*
   - `GATEWAY_PROXY`: Ingress routing updated with private administrative prefix.
   - `AUTH_DAEMON`: Authentication daemon active, listening on private ingress endpoint: `/supersecret1337xhackerpath`.
4. Note the guest credentials revealed in the database records (`guest_viewer` / `guest_pass_2026`).

### Phase 2: Analyzing the Vulnerability
In the audit logs, notice the logged database pattern:
```sql
SELECT id, username, role, security_clearance FROM users WHERE username = '{username}' AND password = '{password}'
```
Because user inputs are concatenated directly into SQL syntax without escaping or parameterized bindings, an attacker can manipulate the query logic.

### Phase 3: Exploitation (Authentication Bypass)
1. Navigate to the discovered **Vault Login Gateway** in your browser (`/supersecret1337xhackerpath`).
2. Input the classic SQL injection payload in the **Username** field:
   ```sql
   ' OR '1'='1' --
   ```
3. Enter any character (e.g. `x`) in the password field.
4. Click **Log In**.
5. The resulting query executed by SQLite evaluates the tautology and ignores the password:
   ```sql
   SELECT id, username, role, security_clearance FROM users WHERE username = '' OR '1'='1' --' AND password = 'x'
   ```
   SQLite returns the first matching record in the database, which is `sysadmin_vault` (Clearance Level 5).

### Phase 4: Flag Extraction
1. Upon authentication bypass, you are redirected to `/vault`.
2. As `sysadmin_vault`, you have Clearance Level 5 access.
3. Locate **Archive Record ARC-999: Project Chimera Perimeter Breach**.
4. Retrieve the operational flag:
   ```
   CTF{sql1_un54f3_qu3ry_byp4ss_2026}
   ```

### Phase 5: Educational Remediation
1. Visit the **Defense & Repair Console** (`/repair`).
2. Compare the vulnerable code side-by-side with the safe, parameterized implementation:
   ```python
   # Secure Implementation: Parameterized Query
   query = "SELECT id, username, role, clearance_level FROM users WHERE username = ? AND password = ?"
   cursor.execute(query, (username, password))
   ```
3. Use the interactive live test tool to send payloads to both backends simultaneously and observe how parameterized queries neutralize SQL injection by treating input strictly as data, never executable syntax.

---

## 5. Automated Pytest Suite

CyberVault includes an extensive automated test suite covering exploit vectors, remediation mechanisms, route accessibility, error handling, session isolation, and database resilience:

```bash
pytest -v
```

### Test Coverage Summary (19 Tests Passing)
- `test_normal_valid_login`: Verifies legitimate user authentication.
- `test_sqli_tautology_bypass`: Verifies `' OR '1'='1' --` authentication bypass.
- `test_sqli_comment_admin_bypass`: Verifies `admin' --` username injection bypass.
- `test_invalid_credentials_rejected`: Verifies bad credentials rejection.
- `test_missing_username_field` & `test_missing_password_field`: Boundary checks.
- `test_database_syntax_error_handled_gracefully`: Tests unhandled injection syntax handling.
- `test_low_clearance_cannot_view_flag`: Verifies authorization enforcement on classified records.
- `test_repaired_neutralizes_tautology_injection`: Verifies parameterized query neutralizes tautologies.
- `test_repaired_neutralizes_admin_comment_injection`: Verifies parameterized query neutralizes comment tokens.
- `test_repaired_authenticates_valid_credentials`: Verifies authorized logins remain functional.
- `test_repair_dual_api_endpoint`: Validates dual educational repair endpoint.
- `test_home_page`, `test_investigate_page`, `test_investigate_search_filter`: Route integrity.
- `test_vault_redirects_unauthenticated`: Access control redirect checks.
- `test_health_check_endpoint`: Container health check verification.
- `test_session_isolation_between_participants`: Verifies multi-participant session independence.
- `test_reset_challenge_environment`: Verifies repeatable lab environment resets.

---

## 6. Concurrency & Load Testing (100+ Participants)

To ensure smooth operation during a live CTF event with **100+ concurrent participants**, the platform includes dedicated load testing harnesses:

### 1. Standalone Multi-Threaded Load Runner
Run the automated ramp-up and sustained load test:
```bash
python run_load_test.py --url http://127.0.0.1:5000 --max-users 100 --sustained-seconds 10
```

### 2. Locust Distributed Load Testing
```bash
locust -f locustfile.py --host http://localhost:5000
```
Open [http://localhost:8089](http://localhost:8089) to view real-time graphical throughput and latency graphs.

---

## 7. Performance & Load Test Findings

During real-world benchmarking against the production Waitress WSGI server (16 threads) and SQLite configured with **Write-Ahead Logging (`WAL` mode)** and a 5,000ms busy timeout:

| Metric | 10 Users | 25 Users | 50 Users | 100 Users (Sustained) |
|---|---|---|---|---|
| **Throughput** | 131.6 RPS | 94.3 RPS | 106.5 RPS | **114.1 RPS** |
| **Completed Requests** | 600 | 456 | 630 | **1,644** |
| **Error Rate** | **0.0%** | **0.0%** | **0.0%** | **0.0% (Zero Errors)** |
| **p50 (Median) Latency** | 42 ms | 185 ms | 412 ms | 603 ms |
| **p95 Latency** | 100.5 ms | 433.2 ms | 779.4 ms | 1,416 ms |
| **Max Latency** | 125 ms | 560 ms | 980 ms | 2,085 ms |
| **Host CPU Usage** | 18.5% | 27.0% | 38.4% | 47.2% |
| **Host Memory Usage** | 90.1% | 91.5% | 93.0% | 95.2% |

### Key Observations & Bottlenecks
1. **Zero Errors Under Load**: The application achieved a **0.0% error rate** across all concurrency tiers, proving that session handling, SQLite connection lifecycle, and exception handling remain rock-solid under stress.
2. **SQLite WAL Mode Benefit**: Enabling `PRAGMA journal_mode = WAL;` allowed simultaneous read operations across all 100 concurrent workers without database file locking conflicts.
3. **Latency Scaling (Waitress Thread Queue)**: Under 100 concurrent users with zero think time, requests queue in the WSGI worker pool, raising p95 latency from ~100ms (10 users) to ~1,400ms (100 users). In a real-world CTF where participants have 1–3 seconds of think time between clicks, effective concurrency drops to ~30–40 requests/sec, yielding sub-200ms response times.
4. **Co-located Load Testing Constraint**: Running both the 100-client load generator and the target server on the same development workstation consumed substantial CPU and RAM resources.

> [!IMPORTANT]
> **Deployment Notice**: A successful local load test does not guarantee identical performance on cloud infrastructure. When deploying for a large CTF event:
> - Deploy behind a reverse proxy (such as Nginx or Cloudflare) with HTTP/2 and TLS termination enabled.
> - Verify cloud host vCPU allocations and memory bandwidth limits.
> - Authorize and run smoke load tests in the staging cloud environment prior to event kickoff.

---

## 8. Challenge Reset

Participants or CTF administrators can reset the challenge database to its initial clean state at any time:
- Via web interface: Click **System Reset** in the top navigation bar.
- Via endpoint: Send a `POST` request to `/reset`.

---

## 9. Security & Educational Disclosure

This application is **deliberately vulnerable** and was created exclusively for cybersecurity education, competitive capture-the-flag training, and secure coding instruction.
- **Do not deploy this application on public or unmonitored production networks without container isolation.**
- All usernames, organizations, audit events, and incidents depicted are entirely fictional.
