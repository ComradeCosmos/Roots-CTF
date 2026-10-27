import pytest
from app.db import get_db
from app.routes.api import authenticate_secure, authenticate_vulnerable

def test_repaired_neutralizes_tautology_injection(app):
    """
    Verifies that the repaired query implementation prevents authentication bypass
    when tested with classic tautology payload (' OR '1'='1' --).
    """
    with app.app_context():
        db = get_db()
        payload = "' OR '1'='1' --"
        user, query, params = authenticate_secure(payload, "dummy_pass", db)
        # Should NOT authenticate because no user exists with literal username "' OR '1'='1' --"
        assert user is None
        assert "?" in query
        assert params == (payload, "dummy_pass")

def test_repaired_neutralizes_admin_comment_injection(app):
    """
    Verifies that targeting sysadmin_vault with comment injection fails in repaired version.
    """
    with app.app_context():
        db = get_db()
        payload = "sysadmin_vault' --"
        user, query, params = authenticate_secure(payload, "wrong_password", db)
        assert user is None
        assert params == (payload, "wrong_password")

def test_repaired_authenticates_valid_credentials(app):
    """
    Verifies that legitimate credentials work as expected in repaired version.
    """
    with app.app_context():
        db = get_db()
        user, query, params = authenticate_secure("guest_viewer", "guest_pass_2026", db)
        assert user is not None
        assert user['username'] == 'guest_viewer'
        assert user['security_clearance'] == 1

def test_repair_dual_api_endpoint(client):
    """
    Verifies that the educational /api/repair/test API endpoint runs both modes
    and clearly shows vulnerable bypass succeeding while repaired mode safely rejects it.
    """
    response = client.post('/api/repair/test', json={
        'username': "' OR '1'='1' --",
        'password': 'test_password'
    })
    assert response.status_code == 200
    data = response.get_json()

    # Vulnerable gateway should report bypass successful
    assert data['vulnerable_gateway']['authenticated'] is True
    assert data['vulnerable_gateway']['username'] == 'sysadmin_vault'

    # Repaired gateway should report authentication rejected / neutralized
    assert data['repaired_gateway']['authenticated'] is False
    assert "Injection neutralized" in data['repaired_gateway']['status']
