import os
import sqlite3
from flask import g, current_app

def get_db():
    """
    Returns a per-request SQLite connection with WAL mode and busy timeout configured.
    Ensures safe concurrent access for 100+ participants.
    """
    if 'db' not in g:
        db_path = current_app.config['DATABASE_PATH']
        os.makedirs(os.path.dirname(os.path.abspath(db_path)), exist_ok=True)
        
        conn = sqlite3.connect(
            db_path,
            timeout=10.0
        )
        conn.row_factory = sqlite3.Row
        
        # Configure WAL mode & busy timeout for high concurrency
        conn.execute("PRAGMA journal_mode = WAL;")
        conn.execute("PRAGMA busy_timeout = 5000;")
        conn.execute("PRAGMA synchronous = NORMAL;")
        
        g.db = conn
    return g.db

def close_db(e=None):
    """Closes the current request's database connection."""
    db = g.pop('db', None)
    if db is not None:
        db.close()

def sync_login_route_audit_logs(login_route):
    """Keep persisted route-discovery clues aligned with the active app route."""
    prefix = login_route.split('1337')[0] if '1337' in login_route else login_route[:12]
    suffix = login_route[len(prefix):] if len(login_route) > len(prefix) else ''
    route_logs = [
        ('GATEWAY_PROXY', '2026-10-10 20:18:22', 'INFO',
         f'Ingress routing updated: Legacy authentication relocated under private administrative prefix [{prefix}...].'),
        ('DEBUG_DISPATCH', '2026-10-10 20:45:00', 'DEBUG',
         f'Route table dispatch mapping registered: Ingress token [{suffix}] appended to administrative prefix.'),
        ('AUTH_DAEMON', '2026-10-10 21:04:12', 'INFO',
         f'Authentication daemon active: Private ingress endpoint listening at {login_route}.'),
        ('HTTP_ACCESS', '2026-10-11 00:45:10', 'WARN',
         f'Route access trace: HTTP 200 POST received on private endpoint {login_route} from subnet node 10.0.4.12.'),
    ]
    db_path = current_app.config['DATABASE_PATH']
    os.makedirs(os.path.dirname(os.path.abspath(db_path)), exist_ok=True)
    conn = sqlite3.connect(db_path, timeout=10.0)
    try:
        conn.execute("""CREATE TABLE IF NOT EXISTS audit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            service TEXT NOT NULL,
            severity TEXT NOT NULL,
            message TEXT NOT NULL
        )""")
        for service, timestamp, severity, message in route_logs:
            row = conn.execute(
                'SELECT id FROM audit_logs WHERE service = ? ORDER BY id LIMIT 1',
                (service,)
            ).fetchone()
            if row:
                conn.execute('UPDATE audit_logs SET message = ? WHERE service = ?', (message, service))
            else:
                conn.execute(
                    'INSERT INTO audit_logs (timestamp, service, severity, message) VALUES (?, ?, ?, ?)',
                    (timestamp, service, severity, message)
                )
        conn.commit()
    finally:
        conn.close()

def init_db(flag=None, login_route=None):
    """
    Initializes tables and seeds fictional data.
    Callable on app startup or on challenge reset.
    """
    flag = flag or current_app.config.get('CHALLENGE_FLAG', 'CTF{sql1_un54f3_qu3ry_byp4ss_2026}')
    login_route = login_route or current_app.config.get('LOGIN_ROUTE', '/supersecret1337xhackerpath')
    db_path = current_app.config['DATABASE_PATH']
    os.makedirs(os.path.dirname(os.path.abspath(db_path)), exist_ok=True)

    conn = sqlite3.connect(db_path, timeout=10.0)
    conn.execute("PRAGMA journal_mode = WAL;")
    conn.execute("PRAGMA busy_timeout = 5000;")
    cursor = conn.cursor()

    # Drop existing tables for a clean, deterministic state
    cursor.executescript("""
        DROP TABLE IF EXISTS users;
        DROP TABLE IF EXISTS archive_records;
        DROP TABLE IF EXISTS audit_logs;
        DROP TABLE IF EXISTS system_status;

        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL,
            security_clearance INTEGER NOT NULL,
            email TEXT
        );

        CREATE TABLE archive_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            record_code TEXT UNIQUE NOT NULL,
            title TEXT NOT NULL,
            classification TEXT NOT NULL,
            required_clearance INTEGER NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE audit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            service TEXT NOT NULL,
            severity TEXT NOT NULL,
            message TEXT NOT NULL
        );

        CREATE TABLE system_status (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        );
    """)

    # Seed fictional users
    # Notice: sysadmin_vault has Level 5 clearance and is the first user in the table
    cursor.executemany("""
        INSERT INTO users (username, password, role, security_clearance, email)
        VALUES (?, ?, ?, ?, ?)
    """, [
        ('sysadmin_vault', 'v@ult_master_k3y_9921_classified', 'System Administrator', 5, 'admin@cybervault.internal'),
        ('archivist_elena', 'elena_novak_902', 'Lead Archivist', 2, 'elena@cybervault.internal'),
        ('analyst_marcus', 'marcus_auditor_31', 'Security Auditor', 3, 'marcus@cybervault.internal'),
        ('guest_viewer', 'guest_pass_2026', 'Guest Researcher', 1, 'guest@cybervault.internal')
    ])

    # Seed fictional archive records (Flag is stored in classified ARC-999)
    cursor.executemany("""
        INSERT INTO archive_records (record_code, title, classification, required_clearance, content)
        VALUES (?, ?, ?, ?, ?)
    """, [
        ('ARC-001', 'Core Architecture System Blueprint v1.0', 'PUBLIC', 1, 'CyberVault Archive Facility overview and data preservation specifications. Redundant node clusters operating in sub-level 1.'),
        ('ARC-042', 'Sub-level 4 Cryptographic Interface Manual', 'RESTRICTED', 2, 'Protocol specifications for automated hardware security module rotation. Keys synchronized across vault perimeter nodes.'),
        ('ARC-789', 'Incident Investigation: Query Anomaly in Legacy Gateway', 'CONFIDENTIAL', 3, 'Diagnostic Report #2026-X: Legacy authentication gateway constructs SQL statements by concatenating raw username strings. Vulnerability allows arbitrary condition bypass.'),
        ('ARC-999', 'CLASSIFIED VAULT ARTIFACT: AEGIS MASTER FLAG', 'TOP SECRET // ARCHON ONLY', 5, f'Flag token verified: {flag}')
    ])

    # Seed coherent investigation logs with realistic evidence distributed across entries:
    # Clues reveal:
    # 1. Routing fragments and relocation to the ingress gateway (e.g. prefix, fragment, and full endpoint audit)
    # 2. Database query construction flaw with user input concatenation
    prefix = login_route.split('1337')[0] if '1337' in login_route else login_route[:12]
    suffix = login_route[len(prefix):] if len(login_route) > len(prefix) else ""
    cursor.executemany("""
        INSERT INTO audit_logs (timestamp, service, severity, message)
        VALUES (?, ?, ?, ?)
    """, [
        ('2026-10-10 20:15:00', 'ROUTER_INIT', 'WARN', 'Default public route /login disabled by system administrator to mitigate brute-force attempts.'),
        ('2026-10-10 20:18:22', 'GATEWAY_PROXY', 'INFO', f"Ingress routing updated: Legacy authentication relocated under private administrative prefix [{prefix}...]."),
        ('2026-10-10 20:45:00', 'DEBUG_DISPATCH', 'DEBUG', f"Route table dispatch mapping registered: Ingress token [{suffix}] appended to administrative prefix."),
        ('2026-10-10 21:04:12', 'AUTH_DAEMON', 'INFO', f"Authentication daemon active: Private ingress endpoint listening at {login_route}."),
        ('2026-10-10 22:30:19', 'DB_ROUTER', 'DEBUG', "Query template registered: SELECT id, username, role, security_clearance FROM users WHERE username = '<input>' AND password = '<input>'"),
        ('2026-10-11 00:45:10', 'HTTP_ACCESS', 'WARN', f"Route access trace: HTTP 200 POST received on private endpoint {login_route} from subnet node 10.0.4.12."),
        ('2026-10-11 01:14:45', 'SECURITY_MON', 'WARN', "Syntax anomaly recorded on terminal #3: Unrecognized token near '' OR '1'='1' --'"),
        ('2026-10-11 02:40:00', 'VAULT_CORE', 'INFO', 'ARC-999 Master Flag secured in Level 5 storage partition. Administrator authentication required.'),
        ('2026-10-11 03:52:11', 'AUDIT_CRON', 'CRITICAL', 'WARNING: Legacy login module uses direct string formatting f"SELECT ... WHERE username=\'{username}\'..." instead of bound parameters!'),
        ('2026-10-11 04:10:00', 'SYSTEM_DIAG', 'INFO', 'Archive integrity 98.4%. Investigation console active for certified trainees.')
    ])

    cursor.execute("INSERT INTO system_status (key, value) VALUES ('vault_status', 'STANDBY_CORRUPTED')")
    cursor.execute("INSERT INTO system_status (key, value) VALUES ('auth_mode', 'CHALLENGE_VULNERABLE')")

    conn.commit()
    conn.close()
