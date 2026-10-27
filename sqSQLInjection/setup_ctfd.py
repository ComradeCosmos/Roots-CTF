#!/usr/bin/env python3
"""
Importer script for SQL Injection Challenge into CTFd
Uses CTFd models and application context to directly populate database.
"""
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
candidate_paths = [
    os.path.abspath(os.path.join(SCRIPT_DIR, "..", "CTFd")),
    os.path.abspath(os.path.join(SCRIPT_DIR, "CTFd")),
    "/home/ubuntu/Roots-CTF/CTFd"
]
for p in candidate_paths:
    if os.path.exists(p) and p not in sys.path:
        sys.path.insert(0, p)
        break

from CTFd import create_app
from CTFd.models import db, Challenges, Flags, Hints, Tags

SQLI_CHALLENGES = [
    {
        "name": "The Broken Archive",
        "category": "SQL Injection",
        "value": 150,
        "type": "standard",
        "state": "visible",
        "description": (
            "<p>In the late digital age, automated storage facilities known as CyberVaults safeguarded critical municipal archives. Following an infrastructure migration, operators reported authentication anomalies and database syntax faults within the legacy gateway.</p>"
            "<p>Investigate the archive system logs, discover the relocated administration gateway, and exploit the vulnerable database query to bypass authentication and recover the Archon Master Flag from Sector ARC-999.</p>"
            "<hr>"
            "<p><strong>Target Service:</strong> <a href=\"http://flagfallctf.duckdns.org:5008\" target=\"_blank\"><code>http://flagfallctf.duckdns.org:5008</code></a></p>"
        ),
        "flags": [
            "flagfall{sql1_un54f3_qu3ry_byp4ss_2026}",
            "flag{sql1_un54f3_qu3ry_byp4ss_2026}",
            "CTF{sql1_un54f3_qu3ry_byp4ss_2026}"
        ],
        "tags": ["web", "sql-injection"],
        "hints": [
            {
                "content": "Review the system audit logs on the /investigate page to locate the relocated login path.",
                "cost": 0
            },
            {
                "content": "The login query uses string concatenation: SELECT * FROM users WHERE username = '...' AND password = '...'. Use an SQL injection tautology like ' OR '1'='1' -- in the username field.",
                "cost": 20
            }
        ]
    }
]

def setup_challenges():
    app = create_app()
    with app.app_context():
        for data in SQLI_CHALLENGES:
            print(f"[*] Processing: {data['name']}")
            chall = Challenges.query.filter_by(name=data["name"]).first()

            if chall:
                print(f"    [*] Updating existing challenge (ID: {chall.id})")
                chall.description = data["description"]
                chall.value = data["value"]
                chall.category = data["category"]
                chall.state = data["state"]
                db.session.commit()
            else:
                print(f"    [+] Creating challenge: {data['name']}")
                chall = Challenges(
                    name=data["name"],
                    category=data["category"],
                    description=data["description"],
                    value=data["value"],
                    state=data["state"],
                    type=data["type"]
                )
                db.session.add(chall)
                db.session.commit()

            # Tags
            existing_tags = [t.value for t in Tags.query.filter_by(challenge_id=chall.id).all()]
            for t_val in data.get("tags", []):
                if t_val not in existing_tags:
                    tag_obj = Tags(challenge_id=chall.id, value=t_val)
                    db.session.add(tag_obj)
            db.session.commit()

            # Flags
            Flags.query.filter_by(challenge_id=chall.id).delete()
            db.session.commit()
            for f_text in data["flags"]:
                print(f"    [+] Setting flag: {f_text}")
                flag_obj = Flags(challenge_id=chall.id, content=f_text, type="static")
                db.session.add(flag_obj)
            db.session.commit()

            # Hints
            existing_hint_texts = [h.content for h in Hints.query.filter_by(challenge_id=chall.id).all()]
            for h_info in data["hints"]:
                if h_info["content"] not in existing_hint_texts:
                    print(f"    [+] Adding hint: {h_info['content'][:40]}... ({h_info['cost']} pts)")
                    hint_obj = Hints(
                        challenge_id=chall.id,
                        content=h_info["content"],
                        cost=h_info["cost"],
                        type="standard"
                    )
                    db.session.add(hint_obj)
            db.session.commit()

        print("\n[+] SQL Injection challenges successfully imported into CTFd!")

if __name__ == "__main__":
    setup_challenges()

