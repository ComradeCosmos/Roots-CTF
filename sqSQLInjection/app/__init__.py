import os
import time
from collections import defaultdict
from threading import Lock
from flask import Flask, render_template, request, jsonify
from app.config import Config
from app.db import close_db, init_db

class BucketRateLimiter:
    """
    Thread-safe in-memory rate limiter per IP / participant token with granular route buckets.
    Protects against runaway scripts and denial-of-service without impacting normal participant interaction.
    """
    def __init__(self, limits_dict=None):
        self.limits = limits_dict or {
            'global': 300,
            'auth': 120,
            'repair': 120,
            'reset': 10
        }
        self.requests = defaultdict(list)
        self.lock = Lock()

    def is_allowed(self, client_id: str, bucket: str = 'global') -> bool:
        limit = self.limits.get(bucket, self.limits.get('global', 300))
        if limit <= 0:
            return True
        now = time.time()
        window_start = now - 60.0
        key = f"{client_id}:{bucket}"
        with self.lock:
            valid_times = [t for t in self.requests[key] if t > window_start]
            if len(valid_times) >= limit:
                self.requests[key] = valid_times
                return False
            valid_times.append(now)
            self.requests[key] = valid_times
            return True

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    login_route = str(app.config.get('LOGIN_ROUTE') or '/supersecret1337xhackerpath').strip()
    if not login_route.startswith('/'):
        login_route = f'/{login_route}'
    login_route = login_route.rstrip('/') or '/'
    app.config['LOGIN_ROUTE'] = login_route

    # Initialize rate limiter with granular bucket configuration
    limits = {
        'global': app.config.get('RATE_LIMIT_GLOBAL', app.config.get('RATE_LIMIT_PER_MINUTE', 300)),
        'auth': app.config.get('RATE_LIMIT_AUTH', 120),
        'repair': app.config.get('RATE_LIMIT_REPAIR', 120),
        'reset': app.config.get('RATE_LIMIT_RESET', 10)
    }
    limiter = BucketRateLimiter(limits_dict=limits)
    app.rate_limiter = limiter

    @app.before_request
    def check_rate_limit():
        # Exempt static assets and healthcheck from rate limiting
        if request.path.startswith('/static') or request.path == '/api/health':
            return None

        # Resolve client identifier:
        # 1. Custom participant token / identifier (e.g. from CTF load tests or participant session)
        # 2. X-Participant-IP / X-Real-IP
        # 3. First entry in X-Forwarded-For (client IP before proxies)
        # 4. Fallback to remote_addr
        client_id = (
            request.headers.get('X-Participant-Token') or
            request.headers.get('X-Participant-IP') or
            request.headers.get('X-Real-IP') or
            request.headers.get('X-Forwarded-For') or
            request.remote_addr or
            '127.0.0.1'
        )
        client_id = client_id.split(',')[0].strip()

        # Determine route bucket
        login_route = app.config.get('LOGIN_ROUTE', '/supersecret1337xhackerpath')
        if request.path == '/reset':
            bucket = 'reset'
        elif request.path == login_route:
            bucket = 'auth'
        elif request.path.startswith('/api/repair'):
            bucket = 'repair'
        else:
            bucket = 'global'

        if not limiter.is_allowed(client_id, bucket=bucket):
            retry_after = 60
            if request.is_json or request.path.startswith('/api'):
                response = jsonify({"error": f"Rate limit exceeded for {bucket}. Please wait a moment before retrying."})
                response.headers['Retry-After'] = str(retry_after)
                return response, 429
            response = render_template(
                'error.html',
                error_code=429,
                error_title="Rate Limit Exceeded",
                error_message=f"Too many requests to the {bucket} sector from your network node. Please pause for a moment before retrying."
            )
            return response, 429, {'Retry-After': str(retry_after)}


    # DB teardown
    app.teardown_appcontext(close_db)

    # Ensure database exists and route clues match the active configured route.
    with app.app_context():
        db_path = app.config['DATABASE_PATH']
        if not os.path.exists(db_path):
            init_db()
        else:
            from app.db import sync_login_route_audit_logs
            sync_login_route_audit_logs(login_route)

    @app.context_processor
    def inject_global_context():
        return {
            'ctf_platform_url': app.config.get('CTF_PLATFORM_URL', ''),
            'current_endpoint': request.endpoint or ''
        }

    # Register blueprints
    from app.routes.main import main_bp
    from app.routes.auth import auth_bp
    from app.routes.archive import archive_bp
    from app.routes.repair import repair_bp
    from app.routes.api import api_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(archive_bp)
    app.register_blueprint(repair_bp)
    app.register_blueprint(api_bp)

    # Register the configured challenge gateway as the canonical login endpoint.
    # Keep the blueprint's legacy /_login route for compatibility, but all app
    # redirects and generated challenge links use this configured endpoint.
    app.add_url_rule(
        login_route,
        endpoint='secret_login',
        view_func=app.view_functions['auth.login'],
        methods=['GET', 'POST']
    )

    # Error Handlers
    @app.errorhandler(404)
    def not_found(e):
        return render_template('error.html', error_code=404, error_title="Archive Node Not Found", error_message="The requested sector does not exist in the vault index."), 404

    @app.errorhandler(413)
    def payload_too_large(e):
        return render_template('error.html', error_code=413, error_title="Payload Overrun", error_message="Inbound request exceeds the 16KB perimeter buffer limit."), 413

    @app.errorhandler(500)
    def server_error(e):
        return render_template('error.html', error_code=500, error_title="System Fault", error_message="An internal vault process failed. Database error handled safely."), 500

    return app
