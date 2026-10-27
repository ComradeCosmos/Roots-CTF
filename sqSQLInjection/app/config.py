import os

class Config:
    SECRET_KEY = os.environ.get('FLASK_SECRET_KEY', 'cybervault_dev_secret_token_change_in_prod_128941')
    DATABASE_PATH = os.environ.get('DATABASE_PATH', os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'cybervault.db'))
    CHALLENGE_FLAG = os.environ.get('CHALLENGE_FLAG', 'flagfall{sql1_un54f3_qu3ry_byp4ss_2026}')
    LOGIN_ROUTE = os.environ.get('LOGIN_ROUTE', '/supersecret1337xhackerpath').strip()
    CTF_PLATFORM_URL = os.environ.get('CTF_PLATFORM_URL', '').strip()
    MAX_CONTENT_LENGTH = int(os.environ.get('MAX_CONTENT_LENGTH', 16 * 1024)) # 16KB limit
    # Rate Limiting configuration (per participant IP / token)
    RATE_LIMIT_GLOBAL = int(os.environ.get('RATE_LIMIT_GLOBAL', 300))       # General browsing (pages, investigate, etc.) / min
    RATE_LIMIT_AUTH = int(os.environ.get('RATE_LIMIT_AUTH', 120))           # Login attempts / min
    RATE_LIMIT_REPAIR = int(os.environ.get('RATE_LIMIT_REPAIR', 120))       # Educational repair test / min
    RATE_LIMIT_RESET = int(os.environ.get('RATE_LIMIT_RESET', 10))          # Reset challenge attempts / min
    RATE_LIMIT_PER_MINUTE = int(os.environ.get('RATE_LIMIT_PER_MINUTE', RATE_LIMIT_GLOBAL)) # Backwards compatibility
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    SESSION_COOKIE_SECURE = False  # Set to True if deploying behind HTTPS

