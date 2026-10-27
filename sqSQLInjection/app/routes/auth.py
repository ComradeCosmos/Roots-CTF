import sqlite3
from flask import Blueprint, render_template, request, redirect, url_for, session, flash, current_app
from app.db import get_db, init_db

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/_login', methods=['GET', 'POST'])
def login():
    error = None
    sql_error_detail = None
    executed_query = None

    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()

        if not username:
            error = "Authentication Error: Username field cannot be empty."
            return render_template('login.html', error=error), 400

        if not password:
            error = "Authentication Error: Password field cannot be empty."
            return render_template('login.html', error=error), 400

        # Intentionally vulnerable query construction: Raw string formatting
        # This replicates classic legacy authentication vulnerabilities
        executed_query = f"SELECT id, username, role, security_clearance FROM users WHERE username = '{username}' AND password = '{password}'"

        db = get_db()
        try:
            # Vulnerable execution
            cursor = db.cursor()
            cursor.execute(executed_query)
            user = cursor.fetchone()

            if user:
                # Login successful - populate session
                session['user_id'] = user['id']
                session['username'] = user['username']
                session['role'] = user['role']
                session['clearance'] = user['security_clearance']
                session['is_challenge_solved'] = bool(user['security_clearance'] >= 5)
                flash(f"Access Granted: Welcome {user['username']} ({user['role']}). Clearance Level {user['security_clearance']}.", "success")
                return redirect(url_for('archive.vault'))
            else:
                error = "Access Denied: Invalid credentials. Check your input or inspect archive logs."
        except sqlite3.OperationalError as sqle:
            # Provide helpful CTF feedback on SQL syntax errors
            error = "Database Syntax Fault: Query execution aborted by database engine."
            sql_error_detail = f"SQLite Error: {str(sqle)}"

    return render_template(
        'login.html',
        error=error,
        sql_error_detail=sql_error_detail,
        executed_query=executed_query
    )

@auth_bp.route('/logout')
def logout():
    session.clear()
    flash("Session terminated. You have been disconnected from CyberVault.", "info")
    return redirect(url_for('main.index'))

@auth_bp.route('/reset', methods=['POST'])
def reset_challenge():
    """
    Resets the challenge database to pristine seed condition and clears session.
    Restricted to authenticated sessions, local development, or requests with organizer key
    to prevent unauthorized reset of shared CTF state.
    """
    is_local_dev = current_app.config.get('ENV') == 'development' or current_app.debug or current_app.testing
    is_authenticated_user = 'user_id' in session
    organizer_token = request.headers.get('X-Admin-Reset-Key') or request.form.get('reset_token')
    configured_key = current_app.config.get('SECRET_KEY')

    if not (is_local_dev or is_authenticated_user or (organizer_token and organizer_token == configured_key)):
        flash("Reset operation restricted. Only authenticated sessions or organizers may reset.", "danger")
        return redirect(url_for('secret_login')), 403

    try:
        init_db()
        session.clear()
        flash("Vault Challenge Environment reset to pristine state. All tables re-seeded.", "success")
    except Exception as e:
        flash(f"Reset failed: {str(e)}", "danger")
    return redirect(url_for('main.index'))
