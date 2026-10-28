#!/usr/bin/env python3
"""
Importer script for OSINT Challenges into CTFd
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

try:
    from CTFd import create_app
    from CTFd.models import db, Challenges, Flags, Hints, Tags
except ImportError:
    print("[-] Error: Unable to import CTFd. Make sure this script is run within CTFd environment.")
    sys.exit(1)

CHALLENGES = [
    {
        "name": "The Nexus Breakout (NexusVibe OSINT)",
        "category": "OSINT",
        "description": (
            "A stealthy AI/tech startup named **NexusVibe** recently went offline overnight, and its elusive founder has vanished. "
            "Rumors are swirling that they were either breached or leaked proprietary source code before shutting down.\n\n"
            "Word on the underground forum is that recovery credentials to their internal developer dashboard are hidden in plain sight "
            "across their public digital footprint. Can you piece together the breadcrumbs, access their developer portal, and retrieve the company's ultimate secret?\n\n"
            "---\n"
            "**Target Service / Developer Portal:** [http://flagfallctf.duckdns.org:5014](http://flagfallctf.duckdns.org:5014)\n"
            "**Public Intelligence Dossier:** [http://flagfallctf.duckdns.org:5014/archive](http://flagfallctf.duckdns.org:5014/archive) (or check `@nexusvibe_tech`)"
        ),
        "value": 150,
        "type": "standard",
        "state": "visible",
        "flags": [
            "flagfall{N3xuS_V1b3_0s1n7_m4573r}",
            "flag{N3xuS_V1b3_0s1n7_m4573r}",
            "CTF{N3xuS_V1b3_0s1n7_m4573r}"
        ],
        "tags": ["osint", "recon", "social-engineering"],
        "hints": [
            {
                "content": "Check the public footprint of NexusVibe on social media (@nexusvibe_tech) or visit the archived dossier link at the bottom of the portal.",
                "cost": 0
            },
            {
                "content": "Inspect Post #5 on their feed. Look closely at the caption and infographic details regarding the founding year and their internal password policy.",
                "cost": 20
            },
            {
                "content": "Username is `founder@nexusvibe.ai`. The password policy states `vibe_<founding_year>!`. Since the company was founded in 2024, the recovery key is `vibe_2024!`.",
                "cost": 40
            }
        ]
    }
]

def setup_challenges():
    app = create_app()
    with app.app_context():
        for ch_data in CHALLENGES:
            print(f"[*] Processing: {ch_data['name']}")
            chal = Challenges.query.filter_by(name=ch_data["name"]).first()
            if not chal:
                chal = Challenges(
                    name=ch_data["name"],
                    category=ch_data["category"],
                    description=ch_data["description"],
                    value=ch_data["value"],
                    type=ch_data.get("type", "standard"),
                    state=ch_data.get("state", "visible")
                )
                db.session.add(chal)
                db.session.commit()
                print(f"    [+] Creating challenge: {chal.name}")
            else:
                chal.description = ch_data["description"]
                chal.value = ch_data["value"]
                chal.category = ch_data["category"]
                chal.state = ch_data.get("state", "visible")
                db.session.commit()
                print(f"    [*] Updating challenge: {chal.name}")

            # Flags
            for f_val in ch_data["flags"]:
                existing_flag = Flags.query.filter_by(challenge_id=chal.id, content=f_val).first()
                if not existing_flag:
                    flg = Flags(
                        challenge_id=chal.id,
                        type="static",
                        content=f_val
                    )
                    db.session.add(flg)
                    print(f"    [+] Setting flag: {f_val}")
            db.session.commit()

            # Hints
            for h in ch_data.get("hints", []):
                existing_hint = Hints.query.filter_by(challenge_id=chal.id, content=h["content"]).first()
                if not existing_hint:
                    hint = Hints(
                        challenge_id=chal.id,
                        content=h["content"],
                        cost=h.get("cost", 0)
                    )
                    db.session.add(hint)
                    print(f"    [+] Adding hint: {h['content'][:40]}... ({h.get('cost', 0)} pts)")
            db.session.commit()

            # Tags
            for t in ch_data.get("tags", []):
                existing_tag = Tags.query.filter_by(challenge_id=chal.id, value=t).first()
                if not existing_tag:
                    tag = Tags(
                        challenge_id=chal.id,
                        value=t
                    )
                    db.session.add(tag)
                    print(f"    [+] Adding tag: {t}")
            db.session.commit()

        print("\n[+] OSINT challenges successfully imported into CTFd!")

if __name__ == "__main__":
    setup_challenges()
