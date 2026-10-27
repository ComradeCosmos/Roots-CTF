import os
import sys
import tempfile
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app
from app.db import init_db
from app.config import Config

class TestConfig(Config):
    TESTING = True
    WTF_CSRF_ENABLED = False
    CHALLENGE_FLAG = 'CTF{t3st_fl4g_pr0v3n_2026}'
    RATE_LIMIT_PER_MINUTE = 1000  # High limit so tests aren't blocked

@pytest.fixture
def app():
    # Use an isolated temporary database for test run
    db_fd, db_path = tempfile.mkstemp(suffix='.db')
    os.close(db_fd)

    class CustomConfig(TestConfig):
        DATABASE_PATH = db_path

    app = create_app(CustomConfig)

    with app.app_context():
        init_db(flag=CustomConfig.CHALLENGE_FLAG)

    yield app

    # Cleanup temporary test database files
    for ext in ['', '-wal', '-shm']:
        f = db_path + ext
        if os.path.exists(f):
            try:
                os.remove(f)
            except OSError:
                pass

@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture
def runner(app):
    return app.test_cli_runner()
