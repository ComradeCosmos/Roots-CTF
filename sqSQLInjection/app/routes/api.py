import sqlite3
from flask import Blueprint, request, jsonify
from app.db import get_db

api_bp = Blueprint('api', __name__, url_prefix='/api')

def authenticate_secure(username, password, db):
    """
    Secure authentication using parameterized queries.
    Parameters are bound safely by the SQLite engine, preventing injection.
    """
    query = "SELECT id, username, role, security_clearance FROM users WHERE username = ? AND password = ?"
    cursor = db.cursor()
    cursor.execute(query, (username, password))
    return cursor.fetchone(), query, (username, password)

def authenticate_vulnerable(username, password, db):
    """
    Intentionally vulnerable authentication using raw string interpolation.
    """
    query = f"SELECT id, username, role, security_clearance FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor = db.cursor()
    cursor.execute(query)
    return cursor.fetchone(), query

@api_bp.route('/health')
def health():
    """Health check endpoint for Docker and monitoring systems."""
    try:
        db = get_db()
        cursor = db.cursor()
        cursor.execute("SELECT 1")
        return jsonify({
            "status": "healthy",
            "service": "CyberVault: The Broken Archive",
            "database": "connected"
        }), 200
    except Exception as e:
        return jsonify({
            "status": "unhealthy",
            "error": str(e)
        }), 500

@api_bp.route('/repair/test', methods=['POST'])
def test_repair():
    """
    Educational comparison API.
    Simultaneously executes input in both vulnerable mode and repaired mode,
    providing verifiable proof that parameterization neutralizes the injection.
    """
    data = request.get_json(silent=True) or request.form
    username = data.get('username', '').strip()
    password = data.get('password', '').strip()

    if not username:
        return jsonify({"error": "Username parameter is required."}), 400

    db = get_db()

    # 1. Test Vulnerable Execution
    vuln_result = {}
    try:
        user_v, executed_query = authenticate_vulnerable(username, password, db)
        if user_v:
            vuln_result = {
                "authenticated": True,
                "username": user_v['username'],
                "role": user_v['role'],
                "clearance": user_v['security_clearance'],
                "executed_query": executed_query,
                "status": "BYPASS SUCCESSFUL - Vulnerability triggered"
            }
        else:
            vuln_result = {
                "authenticated": False,
                "executed_query": executed_query,
                "status": "Authentication failed (no record matched)"
            }
    except sqlite3.OperationalError as e:
        vuln_result = {
            "authenticated": False,
            "executed_query": executed_query,
            "status": f"SQL Syntax Error: {str(e)}"
        }

    # 2. Test Repaired Execution
    repaired_result = {}
    try:
        user_r, query_template, params = authenticate_secure(username, password, db)
        if user_r:
            repaired_result = {
                "authenticated": True,
                "username": user_r['username'],
                "role": user_r['role'],
                "clearance": user_r['security_clearance'],
                "query_template": query_template,
                "bound_parameters": list(params),
                "status": "Legitimate credentials validated"
            }
        else:
            repaired_result = {
                "authenticated": False,
                "query_template": query_template,
                "bound_parameters": list(params),
                "status": "SECURE: Injection neutralized. Input treated as literal string."
            }
    except Exception as e:
        repaired_result = {
            "authenticated": False,
            "error": str(e),
            "status": "Query error"
        }

    return jsonify({
        "input_tested": {"username": username, "password": password},
        "vulnerable_gateway": vuln_result,
        "repaired_gateway": repaired_result
    })

@api_bp.route('/repair/suite-tests', methods=['GET', 'POST'])
def run_security_test_suite():
    """
    Automated security test runner for the educational repair suite.
    Executes standard attack vectors and legitimate authentication against
    both gateways and returns an authoritative test results summary.
    """
    db = get_db()
    
    test_cases = [
        {
            "id": "SEC-01",
            "name": "Tautology Injection Bypass",
            "description": "Tests if tautological payload (' OR '1'='1' --) bypasses password check",
            "username": "' OR '1'='1' --",
            "password": "random_test_password",
            "expected_repaired_authenticated": False
        },
        {
            "id": "SEC-02",
            "name": "Admin Comment Truncation",
            "description": "Tests if comment sequence (sysadmin_vault' --) truncates password verification",
            "username": "sysadmin_vault' --",
            "password": "random_test_password",
            "expected_repaired_authenticated": False
        },
        {
            "id": "SEC-03",
            "name": "Syntax Fault Graceful Handling",
            "description": "Tests if unbalanced single quote fails without database parser crash",
            "username": "admin'",
            "password": "password",
            "expected_repaired_authenticated": False
        },
        {
            "id": "SEC-04",
            "name": "Legitimate Credentials Authentication",
            "description": "Ensures legitimate users can authenticate under parameterized queries",
            "username": "guest_viewer",
            "password": "guest_pass_2026",
            "expected_repaired_authenticated": True
        }
    ]

    results = []
    repaired_passed_count = 0

    for tc in test_cases:
        # Vulnerable engine
        vuln_compromised = False
        try:
            user_v, _ = authenticate_vulnerable(tc['username'], tc['password'], db)
            if user_v and not tc['expected_repaired_authenticated']:
                vuln_compromised = True
        except Exception:
            pass

        # Repaired engine
        repaired_safe = False
        repaired_auth = False
        try:
            user_r, _, _ = authenticate_secure(tc['username'], tc['password'], db)
            repaired_auth = bool(user_r)
            if repaired_auth == tc['expected_repaired_authenticated']:
                repaired_safe = True
                repaired_passed_count += 1
        except Exception:
            repaired_safe = False

        results.append({
            "id": tc['id'],
            "name": tc['name'],
            "description": tc['description'],
            "payload": f"username={tc['username']}",
            "vulnerable_engine_status": "VULNERABLE (Bypassed)" if vuln_compromised else "BLOCKED/ERROR",
            "repaired_engine_status": "PASS (Secure Parameterization)" if repaired_safe else "FAIL",
            "is_secure": repaired_safe
        })

    return jsonify({
        "total_tests": len(test_cases),
        "passed_tests": repaired_passed_count,
        "status": "ALL TESTS PASSED" if repaired_passed_count == len(test_cases) else "DEFECTS DETECTED",
        "compliance_score": f"{(repaired_passed_count / len(test_cases)) * 100:.0f}%",
        "tests": results
    })
