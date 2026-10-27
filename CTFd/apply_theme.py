from CTFd import create_app
from CTFd.models import db, Configs, Users, Teams
import os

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
    print("Theme header successfully applied to database!")
