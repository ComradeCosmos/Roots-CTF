#!/usr/bin/env python3
"""
Importer script for IDOR Challenges into CTFd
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

IDOR_CHALLENGES = [
    {
        "name": "The Land Registry",
        "category": "IDOR",
        "value": 100,
        "type": "standard",
        "state": "visible",
        "description": (
            "<p>The settlement's expansion required an official registry to catalog parcel ownership and territory claims. Standard settler registrations are automatically assigned public clearance, but administrative land grants under Council Authority remain reserved for governance officials.</p>"
            "<p>Submit a land claim and exploit the object assignment flaw in the registration endpoint (<code>/api/claim-plot</code>) to elevate your territory claim to Council Authority and retrieve the flag.</p>"
            "<hr>"
            "<p><strong>Target Service:</strong> <a href=\"http://flagfallctf.duckdns.org:5009\" target=\"_blank\"><code>http://flagfallctf.duckdns.org:5009</code></a></p>"
        ),
        "flags": [
            "flagfall{m4ss_4ss1gnm3nt_c0unc1l_cl41m_2026}",
            "flag{m4ss_4ss1gnm3nt_c0unc1l_cl41m_2026}",
            "CTF{m4ss_4ss1gnm3nt_c0unc1l_cl41m_2026}"
        ],
        "tags": ["web", "idor", "mass-assignment"],
        "hints": [
            {
                "content": "Inspect how the client submits plot requests to `/api/claim-plot` using your browser's Developer Tools (Network tab).",
                "cost": 0
            },
            {
                "content": "The backend directly merges incoming JSON properties into the plot record using Object.assign. Try including an `accessLevel` property set to `'Council'` in your JSON payload.",
                "cost": 20
            }
        ]
    },
    {
        "name": "The Lost Directives",
        "category": "IDOR",
        "value": 150,
        "type": "standard",
        "state": "visible",
        "description": (
            "<p>The civilization's historical archive stores citizen logs and secret Archon directives indexed by unique record identifiers. Scribes believed standard citizens could never guess the randomized UUID keys securing high council directives.</p>"
            "<p>Examine the archive application's client assets to discover a leaked internal Archon identifier, then query the archive endpoint (<code>/api/archive?uuid=...</code>) to retrieve the classified directive and recover the flag.</p>"
            "<hr>"
            "<p><strong>Target Service:</strong> <a href=\"http://flagfallctf.duckdns.org:5010\" target=\"_blank\"><code>http://flagfallctf.duckdns.org:5010</code></a></p>"
        ),
        "flags": [
            "flagfall{uu1d_l34k_j5_r3c0n_2026}",
            "flag{uu1d_l34k_j5_r3c0n_2026}",
            "CTF{uu1d_l34k_j5_r3c0n_2026}"
        ],
        "tags": ["web", "idor", "recon"],
        "hints": [
            {
                "content": "Inspect the frontend source code and loaded scripts (such as `/js/app.js`) for lingering developer comments or test credentials.",
                "cost": 0
            },
            {
                "content": "The script reveals the debug Archon UUID: `archon_7710a-f9e8-2d1c`. Query the archive with this identifier to view the classified record.",
                "cost": 20
            }
        ]
    },
    {
        "name": "The Blueprint Vault",
        "category": "IDOR",
        "value": 150,
        "type": "standard",
        "state": "visible",
        "description": (
            "<p>The master architect stores municipal schematics and classified settlement defense plans in an automated document vault. While public water mill schematics are available for download, restricted blueprints are hidden under confidential naming conventions.</p>"
            "<p>Analyze the file download mechanism (<code>/download?file=...</code>) to bypass the public schematic download and retrieve the restricted defense plan (<code>classified_blueprint.txt</code>) to extract the authentic flag.</p>"
            "<hr>"
            "<p><strong>Target Service:</strong> <a href=\"http://flagfallctf.duckdns.org:5011\" target=\"_blank\"><code>http://flagfallctf.duckdns.org:5011</code></a></p>"
        ),
        "flags": [
            "flagfall{d1r3ct0ry_tr4v3rs4l_f1l3_l34k_2026}",
            "flag{d1r3ct0ry_tr4v3rs4l_f1l3_l34k_2026}",
            "CTF{d1r3ct0ry_tr4v3rs4l_f1l3_l34k_2026}"
        ],
        "tags": ["web", "idor", "path-traversal"],
        "hints": [
            {
                "content": "Notice the `file` query parameter in the download link: `/download?file=public_blueprint.txt`.",
                "cost": 0
            },
            {
                "content": "Public documents use the prefix `public_`. What happens if you request `classified_blueprint.txt`?",
                "cost": 20
            }
        ]
    }
]

def setup_challenges():
    app = create_app()
    with app.app_context():
        for data in IDOR_CHALLENGES:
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

        print("\n[+] IDOR challenges successfully imported into CTFd!")

if __name__ == "__main__":
    setup_challenges()
