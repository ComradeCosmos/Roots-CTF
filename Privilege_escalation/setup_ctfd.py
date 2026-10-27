#!/usr/bin/env python3
"""
Importer script for Privilege Escalation Challenge into CTFd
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

PRIVESC_CHALLENGES = [
    {
        "name": "High Council Sanctum",
        "category": "Privilege Escalation",
        "value": 150,
        "type": "standard",
        "state": "visible",
        "description": (
            "<p>Deep within the settlement lies the High Council Sanctum, where executive directives are locked behind automated access gates. The entry system checks an active session token cookie to determine whether a visitor holds citizen or Archon authority.</p>"
            "<p>Inspect your active browser session cookie (<code>session_token</code>), decode the client-side session payload, tamper with your assigned role to claim Archon status, and refresh the chamber to unlock the high council flag.</p>"
            "<hr>"
            "<p><strong>Target Service:</strong> <a href=\"http://flagfallctf.duckdns.org:5012\" target=\"_blank\"><code>http://flagfallctf.duckdns.org:5012</code></a></p>"
        ),
        "flags": [
            "flagfall{b4s3n_c00k13_t4mp3r1ng_p3rv1l3g3_2026}",
            "flag{b4s3n_c00k13_t4mp3r1ng_p3rv1l3g3_2026}",
            "CTF{b4s3n_c00k13_t4mp3r1ng_p3rv1l3g3_2026}"
        ],
        "tags": ["web", "privilege-escalation", "cookie-tampering"],
        "hints": [
            {
                "content": "Open your browser's Developer Tools (Application / Storage tab) and inspect the `session_token` cookie.",
                "cost": 0
            },
            {
                "content": "The cookie is a Base64-encoded JSON string: `{\"user\":\"Settler_104\",\"role\":\"Citizen\"}`. Decode it, change your role to `Archon`, re-encode it in Base64, and update your cookie.",
                "cost": 20
            }
        ]
    }
]

def setup_challenges():
    app = create_app()
    with app.app_context():
        for data in PRIVESC_CHALLENGES:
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

        print("\n[+] Privilege Escalation challenges successfully imported into CTFd!")

if __name__ == "__main__":
    setup_challenges()
