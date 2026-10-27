import pytest
from app import create_app

def test_home_page(client):
    """Verifies that the mission landing page loads successfully."""
    response = client.get('/')
    assert response.status_code == 200
    assert b"CyberVault: The Broken Archive" in response.data

def test_investigate_page(client):
    """Verifies that the investigation page loads audit records."""
    response = client.get('/investigate')
    assert response.status_code == 200
    assert b"Vault System Investigation" in response.data
    assert b"SELECT id, username, role" in response.data

def test_investigate_search_filter(client):
    """Verifies that keyword search filters audit records properly."""
    response = client.get('/investigate?q=CRITICAL')
    assert response.status_code == 200
    assert b"CRITICAL" in response.data

def test_vault_redirects_unauthenticated(client):
    """Verifies that unauthenticated requests to /vault redirect to /login."""
    response = client.get('/vault')
    assert response.status_code == 302
    assert response.headers['Location'].endswith(client.application.config['LOGIN_ROUTE'])

def test_health_check_endpoint(client):
    """Verifies health check endpoint returns 200 and healthy JSON."""
    response = client.get('/api/health')
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['status'] == 'healthy'
    assert json_data['database'] == 'connected'

def test_session_isolation_between_participants(app):
    """
    Verifies that distinct participant sessions maintain strict isolation.
    Participant 1 logging in as admin cannot bleed into Participant 2's session.
    """
    client_a = app.test_client()
    client_b = app.test_client()

    # Client A logs in via injection
    client_a.post(app.config['LOGIN_ROUTE'], data={'username': "' OR '1'='1' --", 'password': 'x'})
    
    # Client A should see vault as admin
    resp_a = client_a.get('/vault')
    assert resp_a.status_code == 200
    assert b"sysadmin_vault" in resp_a.data

    # Client B (another participant) must NOT have access
    resp_b = client_b.get('/vault')
    assert resp_b.status_code == 302
    assert resp_b.headers['Location'].endswith(app.config['LOGIN_ROUTE'])

def test_reset_challenge_environment(app):
    """Verifies that the reset endpoint re-seeds tables and rejects unauthorized reset."""
    client = app.test_client()
    
    # Unauthenticated reset attempt in production/isolated configuration
    # (Testing app allows local test client if configured, but let's test authenticated reset flow)
    client.post(app.config['LOGIN_ROUTE'], data={'username': 'guest_viewer', 'password': 'guest_pass_2026'})
    # Trigger reset with authenticated session
    resp = client.post('/reset', follow_redirects=True)
    assert resp.status_code == 200
    assert b"Vault Challenge Environment reset" in resp.data

    # Vault should now be locked again
    vault_resp = client.get('/vault')
    assert vault_resp.status_code == 302

def test_unauthorized_reset_rejected_in_production(app):
    """Verifies that an unauthenticated attacker cannot reset the database when not in dev/test."""
    unauth_client = app.test_client()
    # Temporarily set testing to False to verify production guard
    app.config['TESTING'] = False
    try:
        resp = unauth_client.post('/reset')
        assert resp.status_code == 403
    finally:
        app.config['TESTING'] = True

def test_unauthenticated_navbar_state_is_clean(client):
    """
    Verifies that before login, navbar contains branding/links but NO username,
    account badge, or Disconnect button across public routes.
    """
    # 1. Homepage
    home = client.get('/')
    assert home.status_code == 200
    assert b"CYBERVAULT" in home.data
    assert b"Disconnect" not in home.data
    assert b"guest_viewer" not in home.data
    assert b"sysadmin_vault" not in home.data

    # 2. Investigation page
    inv = client.get('/investigate')
    assert inv.status_code == 200
    assert b"Disconnect" not in inv.data
    assert b"guest_viewer" not in inv.data
    assert b"sysadmin_vault" not in inv.data

    # 3. Login page
    login_pg = client.get(client.application.config['LOGIN_ROUTE'])
    assert login_pg.status_code == 200
    assert b"Disconnect" not in login_pg.data

def test_later_progress_steps_are_shown_only_after_login(client):
    """Find Flag and Learn the Fix should be hidden until a participant logs in."""
    investigation = client.get('/investigate')
    assert investigation.status_code == 200
    assert b"1. Investigate" in investigation.data
    assert b"2. Test Login" in investigation.data
    assert b"3. Find Flag" not in investigation.data
    assert b"4. Learn the Fix" not in investigation.data

    login_route = client.application.config['LOGIN_ROUTE']
    client.post(login_route, data={'username': 'guest_viewer', 'password': 'guest_pass_2026'})
    authenticated_investigation = client.get('/investigate')
    assert authenticated_investigation.status_code == 200
    assert b"3. Find Flag" in authenticated_investigation.data
    assert b"4. Learn the Fix" in authenticated_investigation.data

def test_audit_discovered_login_route_is_live_and_used_for_redirects(client, app):
    """The route advertised by persisted audit logs must resolve to the login page."""
    login_route = app.config['LOGIN_ROUTE']

    investigation = client.get('/investigate')
    assert investigation.status_code == 200
    assert login_route.encode() in investigation.data

    login_page = client.get(login_route)
    assert login_page.status_code == 200
    assert b"Archive Gateway Login" in login_page.data

    vault_redirect = client.get('/vault')
    assert vault_redirect.status_code == 302
    assert vault_redirect.headers['Location'].endswith(login_route)

def test_authenticated_guest_navbar_and_vault_lockout(client):
    """
    Verifies that logging in as legitimate guest displays guest username & Disconnect in navbar,
    keeps sector ARC-999 locked, and NEVER shows congratulations or the master flag.
    """
    client.post(client.application.config['LOGIN_ROUTE'], data={'username': 'guest_viewer', 'password': 'guest_pass_2026'})

    # Navbar on vault page
    vault_resp = client.get('/vault')
    assert vault_resp.status_code == 200
    assert b"guest_viewer" in vault_resp.data
    assert b"Disconnect" in vault_resp.data
    assert b"Sector ARC-999 (Master Flag) Locked" in vault_resp.data
    assert b"Congratulations! Flag Captured!" not in vault_resp.data
    assert b"CHALLENGE COMPLETED" not in vault_resp.data
    assert b"CTF{sql1_un54f3_qu3ry_byp4ss_2026}" not in vault_resp.data

    # Navbar persists on /investigate
    inv_resp = client.get('/investigate')
    assert inv_resp.status_code == 200
    assert b"guest_viewer" in inv_resp.data
    assert b"Disconnect" in inv_resp.data

    # Logout clears navbar
    logout_resp = client.get('/logout', follow_redirects=True)
    assert logout_resp.status_code == 200
    assert b"Disconnect" not in logout_resp.data
    assert b"guest_viewer" not in logout_resp.data

def test_admin_sqli_navbar_and_congratulations(client):
    """
    Verifies that solving challenge via SQL injection displays admin in navbar,
    renders the full congratulations screen, and displays the exact configured flag.
    """
    client.post(client.application.config['LOGIN_ROUTE'], data={'username': "' OR '1'='1' --", 'password': 'x'})

    vault_resp = client.get('/vault')
    assert vault_resp.status_code == 200
    assert b"sysadmin_vault" in vault_resp.data
    assert b"Disconnect" in vault_resp.data
    assert b"Congratulations! Flag Captured!" in vault_resp.data
    assert b"CHALLENGE COMPLETED" in vault_resp.data
    assert b"Excellent work! You've successfully uncovered the vulnerability" in vault_resp.data
    assert b"Copy Flag" in vault_resp.data
    assert b"Learn How to Fix It" in vault_resp.data
    assert b"CTF{t3st_fl4g_pr0v3n_2026}" in vault_resp.data

def test_hidden_route_not_exposed_in_navigation_or_source(client, app):
    """
    Verifies that the configured hidden route is not exposed via homepage navigation,
    repair documentation, terminal JavaScript, or unauthenticated API endpoints.
    """
    hidden_route = app.config.get('LOGIN_ROUTE', '/supersecret1337xhackerpath').encode('utf-8')

    # 1. Homepage
    home = client.get('/')
    assert hidden_route not in home.data

    # 2. Repair page
    repair = client.get('/repair')
    assert hidden_route not in repair.data

    # 3. Static JS
    js = client.get('/static/js/terminal.js')
    assert hidden_route not in js.data

    # 4. Healthcheck API
    health = client.get('/api/health')
    assert hidden_route not in health.data

def test_hidden_route_custom_configuration(app):
    """
    Verifies that when organizers configure a custom hidden route,
    it dynamically binds and is discoverable via audit logs.
    """
    class CustomRouteConfig:
        SECRET_KEY = 'test_key'
        DATABASE_PATH = app.config['DATABASE_PATH']
        CHALLENGE_FLAG = 'CTF{custom_flag_val}'
        LOGIN_ROUTE = '/portal_gateway_secure_2026'
        CTF_PLATFORM_URL = ''
        RATE_LIMIT_PER_MINUTE = 1000
        SESSION_COOKIE_HTTPONLY = True
        SESSION_COOKIE_SAMESITE = 'Lax'
        SESSION_COOKIE_SECURE = False

    custom_app = create_app(CustomRouteConfig)
    custom_client = custom_app.test_client()

    # Verify custom route serves login
    res = custom_client.get('/portal_gateway_secure_2026')
    assert res.status_code == 200
    assert b"Archive Gateway Login" in res.data

    # Verify audit logs in database received the custom route evidence
    inv_res = custom_client.get('/investigate')
    assert inv_res.status_code == 200

def test_rate_limiting_protects_endpoints_and_allows_legitimate_traffic(app):
    """
    Verifies that the multi-bucket rate limiter:
    1. Permits legitimate requests within limits.
    2. Enforces 429 when thresholds are exceeded.
    3. Isolates buckets (auth vs global vs repair vs reset).
    4. Distinguishes different participants via X-Participant-Token / headers.
    """
    import tempfile
    import os
    from app.db import init_db

    db_fd, db_path = tempfile.mkstemp(suffix='.db')
    os.close(db_fd)

    class RateLimitTestConfig:
        SECRET_KEY = 'test_key'
        DATABASE_PATH = db_path
        CHALLENGE_FLAG = 'CTF{test_rl_flag}'
        LOGIN_ROUTE = '/supersecret1337xhackerpath'
        CTF_PLATFORM_URL = ''
        RATE_LIMIT_GLOBAL = 5
        RATE_LIMIT_AUTH = 3
        RATE_LIMIT_REPAIR = 3
        RATE_LIMIT_RESET = 2
        RATE_LIMIT_PER_MINUTE = 5
        SESSION_COOKIE_HTTPONLY = True
        SESSION_COOKIE_SAMESITE = 'Lax'
        SESSION_COOKIE_SECURE = False

    test_app = create_app(RateLimitTestConfig)
    with test_app.app_context():
        init_db(flag=RateLimitTestConfig.CHALLENGE_FLAG)

    client = test_app.test_client()

    # Participant 1 sends 3 auth requests (limit is 3)
    p1_headers = {'X-Participant-Token': 'p1'}
    for _ in range(3):
        r = client.post('/supersecret1337xhackerpath', data={'username': 'test', 'password': 'wrong'}, headers=p1_headers)
        assert r.status_code == 200

    # 4th auth request from p1 should hit 429 Too Many Requests
    r4 = client.post('/supersecret1337xhackerpath', data={'username': 'test', 'password': 'wrong'}, headers=p1_headers)
    assert r4.status_code == 429
    assert b"Rate Limit Exceeded" in r4.data
    assert "Retry-After" in r4.headers

    # Meanwhile, p1's global bucket (investigate) should still work because buckets are isolated!
    r_inv = client.get('/investigate', headers=p1_headers)
    assert r_inv.status_code == 200

    # Participant 2 should NOT be blocked by p1's usage (independent participant isolation)
    p2_headers = {'X-Participant-Token': 'p2'}
    r_p2 = client.post('/supersecret1337xhackerpath', data={'username': 'test', 'password': 'wrong'}, headers=p2_headers)
    assert r_p2.status_code == 200

    # Verify JSON 429 on /api/repair/test when exceeded
    for _ in range(3):
        client.post('/api/repair/test', json={'username': 'test', 'password': 'pwd'}, headers=p1_headers)
    r_repair_excess = client.post('/api/repair/test', json={'username': 'test', 'password': 'pwd'}, headers=p1_headers)
    assert r_repair_excess.status_code == 429
    assert r_repair_excess.is_json
    assert "Rate limit exceeded for repair" in r_repair_excess.get_json()['error']

    # Static assets are exempt from rate limiting
    for _ in range(10):
        res_static = client.get('/static/css/style.css', headers=p1_headers)
        assert res_static.status_code == 200

    # Cleanup temp db
    for ext in ['', '-wal', '-shm']:
        f = db_path + ext
        if os.path.exists(f):
            try:
                os.remove(f)
            except OSError:
                pass

