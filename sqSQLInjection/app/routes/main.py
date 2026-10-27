from flask import Blueprint, render_template, session

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    user = {
        'username': session.get('username'),
        'role': session.get('role'),
        'clearance': session.get('clearance')
    } if 'username' in session else None

    return render_template('index.html', user=user)
