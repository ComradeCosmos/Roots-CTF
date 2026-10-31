import os
import sqlite3

def update_via_sqlite():
    db_paths = [
        os.path.join(os.path.dirname(__file__), 'CTFd', 'ctfd.db'),
        os.path.join(os.path.dirname(__file__), 'ctfd.db'),
    ]
    header_path = os.path.join(os.path.dirname(__file__), 'theme_header.html')
    with open(header_path, 'r', encoding='utf-8') as f:
        header_content = f.read()

    updated = False
    for p in db_paths:
        if os.path.exists(p):
            conn = sqlite3.connect(p)
            c = conn.cursor()
            c.execute('SELECT id FROM config WHERE key = "theme_header"')
            if c.fetchone():
                c.execute('UPDATE config SET value = ? WHERE key = "theme_header"', (header_content,))
            else:
                c.execute('INSERT INTO config (key, value) VALUES ("theme_header", ?)', (header_content,))
            conn.commit()
            conn.close()
            print(f"[+] Theme header successfully applied to {p} via SQLite!")
            updated = True
            break
    if not updated:
        print("[-] Warning: No local SQLite database found to update directly.")

try:
    from CTFd import create_app
    from CTFd.models import db, Configs, Users, Teams

    app = create_app()
    with app.app_context():
        # 1. Ensure admin accounts and teams are visible
        for u in Users.query.all():
            u.hidden = False
        for t in Teams.query.all():
            t.hidden = False

        # 2. Load theme_header from file
        header_path = os.path.join(os.path.dirname(__file__), 'theme_header.html')
        with open(header_path, 'r', encoding='utf-8') as f:
            header_content = f.read()

        h = Configs.query.filter_by(key='theme_header').first()
        if not h:
            h = Configs(key='theme_header', value='')
            db.session.add(h)
        h.value = header_content

        db.session.commit()
        print("[+] Theme header successfully applied to database via CTFd SQLAlchemy!")
except Exception as e:
    print(f"[*] Note: CTFd SQLAlchemy initialization skipped ({e}). Falling back to direct SQLite update...")
    update_via_sqlite()
