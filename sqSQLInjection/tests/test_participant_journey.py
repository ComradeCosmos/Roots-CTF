import pytest
from app import create_app

def test_stage_1_ctf_entry_homepage(client, app):
    """
    Stage 1: CTF Entry
    Verifies that participants landing on the homepage receive a clear incident briefing,
    'Start Investigation' is the prominent call-to-action leading to /investigate,
    and neither the hidden login route nor the challenge flag are revealed on the homepage.
    """
    response = client.get('/')
    assert response.status_code == 200
    assert b"CyberVault: The Broken Archive" in response.data
    assert b"Beginner SQL Injection Challenge" in response.data
    assert b"Start Investigation" in response.data
    assert b"/investigate" in response.data
    assert b"Investigate &rarr; Test the Login &rarr; Find the Flag" in response.data or b"Test the Login" in response.data
    # Hidden route and flag must NOT be exposed on the homepage
    hidden_route = app.config.get('LOGIN_ROUTE', '/supersecret1337xhackerpath').encode('utf-8')
    assert hidden_route not in response.data
    assert b"CTF{" not in response.data

def test_stage_2_investigation_page_and_hidden_route_discovery(client, app):
    """
    Stage 2: Investigation & Hidden Route Discovery
    Verifies that the investigation page displays audit logs with realistic routing evidence
    from which participants can infer the hidden gateway, without leaking the secret flag
    or providing a direct clickable link to the hidden route.
    """
    response = client.get('/investigate')
    assert response.status_code == 200
    assert b"Vault System Investigation" in response.data
    assert b"Back to Home" in response.data
    # Direct button to login gateway should NOT be present to prevent trivial bypass
    assert b"Continue to Login Gateway" not in response.data
    # Evidence of route relocation must be present in the logs
    hidden_route = app.config.get('LOGIN_ROUTE', '/supersecret1337xhackerpath').encode('utf-8')
    assert hidden_route in response.data
    assert f'href="{app.config["LOGIN_ROUTE"]}"'.encode() not in response.data
    assert b"full address to enter is shown below" in response.data
    assert b"ROUTER" in response.data or b"AUTH_DAEMON" in response.data
    # Ensures the challenge flag is NOT leaked in raw logs or records
    assert b"CTF{t3st_fl4g_pr0v3n_2026}" not in response.data

def test_stage_3_gateway_challenge_unsuccessful_and_successful(client, app):
    """
    Stage 3: Gateway Challenge via Discovered Route
    Verifies that the discovered route serves the login challenge, handles invalid credentials,
    provides syntax error feedback, and enables successful SQL injection exploitation redirecting to /vault.
    """
    hidden_route = app.config.get('LOGIN_ROUTE', '/supersecret1337xhackerpath')

    # 1. Page view via discovered hidden route
    login_page = client.get(hidden_route)
    assert login_page.status_code == 200
    assert b"Archive Gateway Login" in login_page.data
    assert b"Return to Investigation Logs" in login_page.data
    assert b"Experiment with SQL" in login_page.data

    # The public /login alias remains disabled; use the discovered private route.
    default_login = client.get('/login')
    assert default_login.status_code == 404

    # 2. Invalid credentials attempt on hidden route
    bad_attempt = client.post(hidden_route, data={'username': 'invalid_user', 'password': 'wrong_password'})
    assert bad_attempt.status_code == 200
    assert b"Access Denied: Invalid credentials" in bad_attempt.data

    # 3. Syntax error probe on hidden route
    syntax_attempt = client.post(hidden_route, data={'username': "admin'", 'password': 'pwd'})
    assert syntax_attempt.status_code == 200
    assert b"Database Syntax Fault" in syntax_attempt.data

    # 4. Successful SQL injection bypass on hidden route
    exploit_attempt = client.post(hidden_route, data={'username': "' OR '1'='1' --", 'password': 'x'})
    assert exploit_attempt.status_code == 302
    assert '/vault' in exploit_attempt.headers['Location']

def test_stage_4_vault_and_flag_discovery(client):
    """
    Stage 4: Flag Discovery
    Verifies that upon successful administrative authentication, the secret flag
    is revealed, submission instructions are displayed, and a clear transition
    to the Educational Repair Suite is provided.
    """
    # Log in as admin via SQL injection
    client.post(client.application.config['LOGIN_ROUTE'], data={'username': "' OR '1'='1' --", 'password': 'x'})
    vault_resp = client.get('/vault')
    assert vault_resp.status_code == 200
    assert b"Congratulations! Flag Captured!" in vault_resp.data
    assert b"CHALLENGE COMPLETED" in vault_resp.data
    assert b"CTF{t3st_fl4g_pr0v3n_2026}" in vault_resp.data
    assert b"FLAG SUBMISSION INSTRUCTIONS" in vault_resp.data
    assert b"Learn How to Fix It" in vault_resp.data
    assert b"/repair" in vault_resp.data

def test_stage_4_ctf_platform_url_behavior(app):
    """
    Stage 4 CTF Platform URL check:
    - When CTF_PLATFORM_URL is empty, no fabricated external link is shown.
    - When CTF_PLATFORM_URL is configured, the 'Return to CTF Platform' button is rendered.
    """
    # Case A: CTF_PLATFORM_URL is not set / empty
    client_default = app.test_client()
    client_default.post(client_default.application.config['LOGIN_ROUTE'], data={'username': "' OR '1'='1' --", 'password': 'x'})
    resp_no_url = client_default.get('/vault')
    assert b"Return to CTF Platform" not in resp_no_url.data
    assert b"FLAG SUBMISSION INSTRUCTIONS" in resp_no_url.data

    # Case B: Custom app instance with configured CTF_PLATFORM_URL
    class CustomConfig:
        SECRET_KEY = 'test_key'
        DATABASE_PATH = app.config['DATABASE_PATH']
        CHALLENGE_FLAG = 'CTF{t3st_fl4g_pr0v3n_2026}'
        CTF_PLATFORM_URL = 'https://ctf.cyberarchive.org/challenges/broken-archive'
        RATE_LIMIT_PER_MINUTE = 1000
        SESSION_COOKIE_HTTPONLY = True
        SESSION_COOKIE_SAMESITE = 'Lax'
        SESSION_COOKIE_SECURE = False

    custom_app = create_app(CustomConfig)
    client_custom = custom_app.test_client()
    client_custom.post(client_custom.application.config['LOGIN_ROUTE'], data={'username': "' OR '1'='1' --", 'password': 'x'})
    resp_with_url = client_custom.get('/vault')
    assert b"Return to CTF Platform" in resp_with_url.data
    assert b"https://ctf.cyberarchive.org/challenges/broken-archive" in resp_with_url.data

def test_stage_4_direct_access_protection_and_low_clearance(client):
    """
    Verifies that unauthenticated requests to /vault redirect to /login,
    and that low-clearance (guest) users cannot access the master flag.
    """
    # 1. Unauthenticated direct access
    unauth_resp = client.get('/vault')
    assert unauth_resp.status_code == 302
    assert unauth_resp.headers['Location'].endswith(client.application.config['LOGIN_ROUTE'])

    # 2. Low-clearance legitimate guest
    client.post(client.application.config['LOGIN_ROUTE'], data={'username': 'guest_viewer', 'password': 'guest_pass_2026'})
    guest_vault = client.get('/vault')
    assert guest_vault.status_code == 200
    assert b"INSUFFICIENT CLEARANCE" in guest_vault.data
    assert b"CTF{t3st_fl4g_pr0v3n_2026}" not in guest_vault.data
    assert b"Return to Gateway Login" in guest_vault.data

def test_stage_5_educational_repair_suite(client):
    """
    Stage 5: Educational Repair Suite
    Verifies that the repair suite is accessible independently, visually distinguished,
    features parameterized query comparisons, and runs automated security tests.
    """
    # 1. Independent access
    repair_resp = client.get('/repair')
    assert repair_resp.status_code == 200
    assert b"EDUCATIONAL LAB MODE" in repair_resp.data
    assert b"SQL Injection Anatomy" in repair_resp.data
    assert b"Parameterized Repair" in repair_resp.data
    assert b"SECURE: PARAMETERIZED QUERY" in repair_resp.data
    assert b"Automated Security Regression Suite" in repair_resp.data

    # 2. API test suite runner
    api_resp = client.get('/api/repair/suite-tests')
    assert api_resp.status_code == 200
    data = api_resp.get_json()
    assert data['status'] == 'ALL TESTS PASSED'
    assert data['passed_tests'] == 4
    assert data['total_tests'] == 4
    assert data['compliance_score'] == '100%'

def test_session_lifecycle_refresh_and_logout(client):
    """
    Verifies that sessions persist across browser refreshes, terminate properly on logout,
    and block direct URL access after disconnect.
    """
    # Log in as admin
    client.post(client.application.config['LOGIN_ROUTE'], data={'username': "' OR '1'='1' --", 'password': 'x'})
    
    # Refresh /vault
    refresh_1 = client.get('/vault')
    assert refresh_1.status_code == 200
    assert b"Congratulations! Flag Captured!" in refresh_1.data

    refresh_2 = client.get('/vault')
    assert refresh_2.status_code == 200
    assert b"Congratulations! Flag Captured!" in refresh_2.data

    # Logout
    logout_resp = client.get('/auth/logout', follow_redirects=True)
    if logout_resp.status_code == 404:
        logout_resp = client.get('/logout', follow_redirects=True)
    assert logout_resp.status_code == 200

    # Post-logout vault access must redirect
    vault_after = client.get('/vault')
    assert vault_after.status_code == 302
    assert vault_after.headers['Location'].endswith(client.application.config['LOGIN_ROUTE'])
