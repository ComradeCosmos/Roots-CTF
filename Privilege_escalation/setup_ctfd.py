#!/usr/bin/env python3
"""
Importer script for Privilege Escalation Challenges into CTFd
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
        "name": "High Council Sanctum",
        "category": "Privilege Escalation",
        "description": (
            "The High Council Sanctum controls the governance directives and civic decrees for the entire civilization. "
            "Access to the Inner Chamber is restricted strictly to high-ranking officials holding Archon status.\n\n"
            "Civic terminals evaluate permissions directly from client session state stored in a `session_token` cookie. "
            "Inspect your browser's session token, tamper with your assigned role to achieve Archon elevation, and claim the directive flag.\n\n"
            "---\n"
            "**Target Service:** [http://flagfallctf.duckdns.org:5012](http://flagfallctf.duckdns.org:5012)"
        ),
        "value": 150,
        "type": "standard",
        "state": "visible",
        "flags": [
            "flagfall{b4s3n_c00k13_t4mp3r1ng_p3rv1l3g3_2026}",
            "flag{b4s3n_c00k13_t4mp3r1ng_p3rv1l3g3_2026}",
            "CTF{b4s3n_c00k13_t4mp3r1ng_p3rv1l3g3_2026}"
        ],
        "tags": ["web", "privilege-escalation", "cookie-tampering"],
        "hints": [
            {
                "content": "Open your browser's Developer Tools (Application / Storage tab) and inspect the `session_token` cookie assigned to your session.",
                "cost": 0
            },
            {
                "content": "The cookie is a Base64-encoded JSON string (`{\"user\":\"Settler_104\",\"role\":\"Citizen\"}`). Decode it, alter the `role` attribute to `'Archon'`, encode it back to Base64, update your browser cookie, and refresh the page.",
                "cost": 20
            }
        ]
    },
    {
        "name": "Vault Authorization Node",
        "category": "Privilege Escalation",
        "description": (
            "The Vault Authorization Node coordinates authentication across civilization research enclaves. Rather than keeping "
            "centralized session state, the gateway relies on stateless three-part JSON Web Tokens stored in the `jwt_session` cookie.\n\n"
            "Standard tokens are cryptographically signed with the internal Council secret, but the gateway's token parser blindly follows "
            "instructions declared within the token header itself. Exploit the classic algorithm confusion vulnerability to forge an unsigned Archon "
            "authorization token and unlock the vault directives.\n\n"
            "---\n"
            "**Target Service:** [http://flagfallctf.duckdns.org:5013](http://flagfallctf.duckdns.org:5013)"
        ),
        "value": 175,
        "type": "standard",
        "state": "visible",
        "flags": [
            "flagfall{jwt_n0n3_4lg0r1thm_fl4w_2026}",
            "flag{jwt_n0n3_4lg0r1thm_fl4w_2026}",
            "CTF{jwt_n0n3_4lg0r1thm_fl4w_2026}"
        ],
        "tags": ["web", "privilege-escalation", "jwt", "crypto"],
        "hints": [
            {
                "content": "Inspect the `jwt_session` cookie in your browser's Developer Tools. Notice it is structured as three Base64URL-encoded segments (`header.payload.signature`).",
                "cost": 0
            },
            {
                "content": "The server trusts the `alg` field in the header. If `alg` is set to `none`, signature verification is skipped! Change the header to `{\"alg\":\"none\",\"typ\":\"JWT\"}`, change the payload role to `'Archon'`, and send the token without a signature (`<header>.<payload>.`).",
                "cost": 25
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

        print("\n[+] Privilege Escalation challenges successfully imported into CTFd!")

if __name__ == "__main__":
    setup_challenges()

