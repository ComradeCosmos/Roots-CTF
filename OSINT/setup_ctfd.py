#!/usr/bin/env python3
"""
Importer script for OSINT Challenges into CTFd
Synchronized directly from CTFd platform state.
"""
import os
import sys
import hashlib
import shutil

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
    from CTFd.models import db, Challenges, Flags, Hints, Tags, ChallengeFiles
except ImportError:
    print("[-] Error: Unable to import CTFd. Make sure this script is run within CTFd environment.")
    sys.exit(1)

CHALLENGES = [
    {
        "name": "The Nexus Breakout",
        "category": "OSINT",
        "description": (
            "A stealthy AI/tech startup named **NexusVibe** recently went offline overnight, and its elusive founder has vanished. "
            "Rumors are swirling across underground channels that their developer recovery scheme was accidentally exposed through their public digital footprint.\n\n"
            "Word on the underground forum is that the recovery credentials to their internal developer dashboard are hidden across their public social media presence. "
            "Can you piece together the breadcrumbs, track down their official Instagram page, and breach the developer portal to retrieve the company's ultimate secret?"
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
                "content": "Visit the official NexusVibe Instagram page (@nexusvibe.ai).",
                "cost": 10
            },
            {
                "content": "Inspect the posts on the Instagram feed—the flag / credentials are hidden in one of the posts.",
                "cost": 25
            }
        ]
    },
    {
        "name": "The Royal Hearth",
        "category": "OSINT",
        "description": (
            "Since the earliest dawns of human civilization, communities have gathered around the glowing embers of charcoal hearths—sharing bread, roasting meats, and forging unbreakable alliances over the fire. As tribal fire pits evolved through millennia into bustling city bazaars, the sacred ritual of the communal feast never died.\n\n"
            "Even in modern cyber enclaves, when midnight strikes and screens go dark, exhausted operatives leave their terminals behind to embark on a sacred culinary pilgrimage. Rumor has it that local developers and university hackers frequent a legendary roadside kitchen renowned for its fiery charcoal hearth, rich Mughlai feasts, and midnight tandoori delicacies.\n\n"
            "---\n\n"
            "**Attachment:** Download `evidence.png` below."
        ),
        "value": 100,
        "type": "standard",
        "state": "visible",
        "flags": [
            "flagfall{shahi_sigdi}",
            "flagfall{shahi}",
            "flagfall{Shahi_Sigdi}",
            "flag{shahi_sigdi}",
            "flagfall{shahi_sigdi_restaurant}"
        ],
        "tags": ["osint", "geolocation", "geoguessr", "food"],
        "hints": [
            {
                "content": "Examine the foreground and the vendor sign  on the far left.",
                "cost": 10
            },
            {
                "content": "This location is near PDEU / Raysan area.",
                "cost": 25
            }
        ],
        "file": os.path.join(SCRIPT_DIR, "challenges", "02-the-royal-hearth", "evidence.png")
    },
    {
        "name": "The Phantom Commit",
        "category": "OSINT",
        "description": (
            "Yash, a student developer, was working late into the night building a utility application for a campus project. "
            "After finalizing the features, he pushed a major code refactor to his public repository and announced that the tool was ready for deployment. "
            "On the surface, the repository appears clean, well-structured, and production-ready.\n\n"
            "However, in the world of version control, nothing is truly erased. "
            "Can you trace the developer's digital footprint across GitHub, investigate the project's commit history, and uncover the secret that was accidentally pushed?\n\n"
            "---\n\n"
            "**Developer Profile:** [https://github.com/Yashasvi1202](https://github.com/Yashasvi1202)"
        ),
        "value": 100,
        "type": "standard",
        "state": "visible",
        "flags": [
            "flagfall{F0UNd_THE_FL@G_GFhvfywdvGDyajnr}",
            "flag{F0UNd_THE_FL@G_GFhvfywdvGDyajnr}"
        ],
        "tags": ["osint", "git", "github", "reconnaissance"],
        "hints": [
            {
                "content": "Locate the target repository ('OSINT') under Yash's GitHub profile.",
                "cost": 10
            },
            {
                "content": "Check the commit history of the repository and view the diff of the early commits to spot the leaked flag.",
                "cost": 25
            }
        ]
    }
]

def setup_challenges():
    app = create_app()
    with app.app_context():
        uploads_base = os.path.join(app.root_path, "uploads")
        os.makedirs(uploads_base, exist_ok=True)

        for ch_data in CHALLENGES:
            print(f"[*] Processing: {ch_data['name']}")
            chal = Challenges.query.filter(Challenges.name.like(f"{ch_data['name']}%")).first()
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

            # Refresh Hints
            db.session.query(Hints).filter_by(challenge_id=chal.id).delete(synchronize_session=False)
            db.session.commit()
            for h in ch_data.get("hints", []):
                hint = Hints(
                    challenge_id=chal.id,
                    type="standard",
                    content=h["content"],
                    cost=h.get("cost", 0)
                )
                db.session.add(hint)
                print(f"    [+] Adding hint: {h['content'][:50]}... ({h.get('cost', 0)} pts)")
            db.session.commit()

            # Tags
            Tags.query.filter_by(challenge_id=chal.id).delete()
            for t in ch_data.get("tags", []):
                tag = Tags(
                    challenge_id=chal.id,
                    value=t
                )
                db.session.add(tag)
                print(f"    [+] Adding tag: {t}")
            db.session.commit()

            # File Attachment (always update if modified)
            if "file" in ch_data and os.path.exists(ch_data["file"]):
                fname = os.path.basename(ch_data["file"])
                with open(ch_data["file"], "rb") as fp:
                    content_bytes = fp.read()
                file_sha1 = hashlib.sha1(content_bytes).hexdigest()
                folder_hash = hashlib.md5(content_bytes).hexdigest()

                ChallengeFiles.query.filter_by(challenge_id=chal.id).delete()
                db.session.commit()

                target_dir = os.path.join(uploads_base, folder_hash)
                os.makedirs(target_dir, exist_ok=True)
                shutil.copyfile(ch_data["file"], os.path.join(target_dir, fname))
                db_loc = f"{folder_hash}/{fname}"
                cf = ChallengeFiles(
                    challenge_id=chal.id,
                    location=db_loc,
                    type="challenge",
                    sha1sum=file_sha1
                )
                db.session.add(cf)
                db.session.commit()
                print(f"    [+] Attached updated file: {fname} -> {db_loc}")

        print("\n[+] OSINT challenges successfully synchronized in CTFd!")

if __name__ == "__main__":
    setup_challenges()
