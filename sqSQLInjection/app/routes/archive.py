from flask import Blueprint, render_template, session, redirect, url_for, flash, request, current_app
from app.db import get_db

archive_bp = Blueprint('archive', __name__)

@archive_bp.route('/investigate')
def investigate():
    db = get_db()
    cursor = db.cursor()

    # Search filter for logs
    search = request.args.get('q', '').strip()
    if search:
        cursor.execute("SELECT * FROM audit_logs WHERE message LIKE ? OR service LIKE ? ORDER BY id ASC", (f"%{search}%", f"%{search}%"))
    else:
        cursor.execute("SELECT * FROM audit_logs ORDER BY id ASC")
    logs = cursor.fetchall()

    # Public and unclassified records for investigation
    cursor.execute("SELECT record_code, title, classification, required_clearance, content FROM archive_records WHERE required_clearance <= 3 ORDER BY required_clearance ASC")
    records = cursor.fetchall()

    user = {
        'username': session.get('username'),
        'role': session.get('role'),
        'clearance': session.get('clearance')
    } if 'username' in session else None

    return render_template(
        'investigate.html',
        logs=logs,
        records=records,
        search=search,
        user=user,
        login_route=current_app.config['LOGIN_ROUTE'],
        site_origin=request.host_url.rstrip('/')
    )

@archive_bp.route('/vault')
def vault():
    if 'user_id' not in session:
        flash("Restricted Sector: You must authenticate before accessing the Archive Vault.", "warning")
        return redirect(url_for('secret_login'))

    user_clearance = session.get('clearance', 1)
    username = session.get('username', 'Anonymous')
    role = session.get('role', 'Unverified')

    db = get_db()
    cursor = db.cursor()

    # Query records matching the participant's clearance level
    cursor.execute(
        "SELECT record_code, title, classification, required_clearance, content, created_at "
        "FROM archive_records WHERE required_clearance <= ? ORDER BY required_clearance DESC",
        (user_clearance,)
    )
    unlocked_records = cursor.fetchall()

    # Check if classified Level 5 ARC-999 flag record is accessible
    flag_record = None
    is_solved = bool(user_clearance >= 5 and session.get('is_challenge_solved', False))
    if is_solved:
        cursor.execute("SELECT * FROM archive_records WHERE record_code = 'ARC-999'")
        flag_record = cursor.fetchone()

    user = {
        'username': username,
        'role': role,
        'clearance': user_clearance
    }

    return render_template(
        'vault.html',
        user=user,
        records=unlocked_records,
        flag_record=flag_record,
        is_challenge_solved=is_solved
    )
