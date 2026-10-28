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
            "Rumors are swirling across underground channels that their developer recovery scheme was accidentally exposed through their public digital footprint.\n\n"
            "Word on the underground forum is that the recovery credentials to their internal developer dashboard are hidden across their public social media presence. "
            "Can you piece together the breadcrumbs, track down their official Instagram page, and breach the developer portal to retrieve the company's ultimate secret?\n\n"
            "---\n"
            "**Target Service / Developer Portal:** [http://flagfallctf.duckdns.org:5014](http://flagfallctf.duckdns.org:5014)\n"
            "*(Reconnaissance Note: Inspect the portal carefully for hints and trails pointing toward the startup's public social footprint.)*"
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
                "content": "Check the developer portal source code, robots.txt, or security contact files for company handle clues.",
                "cost": 0
            },
            {
                "content": "Search for NexusVibe's official handle on Instagram matching their registered apex domain name.",
                "cost": 20
            },
            {
                "content": "Inspect Post #5 on their Instagram page (@nexusvibe.ai). Note the founding year and recovery password policy.",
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

            # Hints: update/add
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

        print("\n[+] OSINT challenges successfully synchronized in CTFd!")

if __name__ == "__main__":
    setup_challenges()
