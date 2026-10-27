from flask import Blueprint, render_template, session

repair_bp = Blueprint('repair', __name__)

@repair_bp.route('/repair')
def repair():
    user = {
        'username': session.get('username'),
        'role': session.get('role'),
        'clearance': session.get('clearance')
    } if 'username' in session else None

    # Code snippets for side-by-side educational analysis
    vulnerable_code = '''# VULNERABLE IMPLEMENTATION (CyberVault Challenge Gateway)
# Location: app/routes/auth.py

def authenticate_vulnerable(username, password):
    # DANGER: Directly concatenating or formatting user input into SQL
    query = f"SELECT id, username, role, security_clearance FROM users WHERE username = '{username}' AND password = '{password}'"
    
    cursor = db.cursor()
    # The database parser executes user input as SQL commands!
    cursor.execute(query)
    return cursor.fetchone()'''

    repaired_code = '''# REPAIRED SECURE IMPLEMENTATION (Production Best Practice)
# Location: app/routes/api.py -> authenticate_secure

def authenticate_secure(username, password):
    # SAFE: Using parameterized queries (placeholders '?')
    query = "SELECT id, username, role, security_clearance FROM users WHERE username = ? AND password = ?"
    
    cursor = db.cursor()
    # Parameters are sent separately and treated strictly as literal data!
    cursor.execute(query, (username, password))
    return cursor.fetchone()'''

    return render_template(
        'repair.html',
        vulnerable_code=vulnerable_code,
        repaired_code=repaired_code,
        user=user
    )
