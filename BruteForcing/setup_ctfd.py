#!/usr/bin/env python3
"""
Importer script for Directory Brute-Forcing Challenges into CTFd
Uses CTFd models and application context to directly populate database and file attachments.
"""
import os
import sys
import hashlib
import shutil

# Ensure CTFd is on sys.path
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# Check possible CTFd directories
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
from CTFd.models import db, Challenges, Flags, Hints, ChallengeFiles, Tags

BRUTE_CHALLENGES = [
    {
        "name": "The Obvious Door",
        "category": "Brute Forcing",
        "value": 75,
        "type": "standard",
        "state": "visible",
        "description": (
            "<h3>Era II: The Settlement — The Obvious Door</h3>"
            "<p>The first trust systems required administrators to manage records and ledgers. The settlement's leaders concealed their private ledger behind a door, but they relied on the most predictable administrative directory name possible.</p>"
            "<p>Your objective is to find the administration panel. No automated tools are required — consider common administrative directory conventions.</p>"
            "<hr>"
            "<p><strong>Target Service:</strong> <a href=\"http://flagfallctf.duckdns.org:5004\" target=\"_blank\"><code>http://flagfallctf.duckdns.org:5004</code></a></p>"
        ),
        "flags": ["flag{the_obvious_door_unlocked}"],
        "tags": ["web", "brute-force"],
        "hints": [
            {"content": "Think about what path an administrator would use to log into a web service.", "cost": 0},
            {"content": "Navigate directly to /admin in your browser to uncover the panel.", "cost": 15}
        ],
        "dir": "01-the-obvious-door",
        "file": None
    },
    {
        "name": "The Builder's Dictionary",
        "category": "Brute Forcing",
        "value": 150,
        "type": "standard",
        "state": "visible",
        "description": (
            "<h3>Era II: The Settlement — The Builder's Dictionary</h3>"
            "<p>As the settlement expanded, the master architect constructed a secure storage chamber. Unlike the leaders, the architect did not choose an obvious path like <code>/admin</code>, but selected a title recorded in the settlement's architectural wordlist.</p>"
            "<p>Download the provided wordlist and use directory brute-forcing tools (such as <code>gobuster</code>, <code>dirb</code>, or <code>ffuf</code>) to discover the architect's chamber.</p>"
            "<hr>"
            "<p><strong>Target Service:</strong> <a href=\"http://flagfallctf.duckdns.org:5005\" target=\"_blank\"><code>http://flagfallctf.duckdns.org:5005</code></a></p>"
            "<p><strong>Attachment:</strong> Download <code>wordlist.txt</code> below.</p>"
        ),
        "flags": ["flag{builders_vault_discovered}"],
        "tags": ["web", "brute-force"],
        "hints": [
            {"content": "Use gobuster with the attached wordlist: gobuster dir -u http://flagfallctf.duckdns.org:5005 -w wordlist.txt", "cost": 0},
            {"content": "The hidden route is /vault. Visit it in your browser to retrieve the flag.", "cost": 25}
        ],
        "dir": "02-the-builders-dictionary",
        "file": "wordlist.txt"
    },
    {
        "name": "The Forgotten Backup",
        "category": "Brute Forcing",
        "value": 150,
        "type": "standard",
        "state": "visible",
        "description": (
            "<h3>Era II: The Settlement — The Forgotten Backup</h3>"
            "<p>The settlement's trade guild maintained extensive ledgers of goods, grain, and copper transactions. Before decommissioning an old server, an administrator created an archive backup and forgot to remove it.</p>"
            "<p>Perform a directory brute-force scan using standard wordlists to identify the exposed backup directory and examine its contents to retrieve the flag.</p>"
            "<hr>"
            "<p><strong>Target Service:</strong> <a href=\"http://flagfallctf.duckdns.org:5006\" target=\"_blank\"><code>http://flagfallctf.duckdns.org:5006</code></a></p>"
            "<p><strong>Attachment:</strong> Download <code>common.txt</code> below.</p>"
        ),
        "flags": ["flag{forgotten_settlement_backup_recovered}"],
        "tags": ["web", "brute-force"],
        "hints": [
            {"content": "Common backup folder names include backup, backups, bak, or archive. Use the attached common.txt wordlist.", "cost": 0},
            {"content": "Navigate to /backup to view the open directory index and download the backup file.", "cost": 25}
        ],
        "dir": "03-the-forgotten-backup",
        "file": "common.txt"
    },
    {
        "name": "The Lost Extension",
        "category": "Brute Forcing",
        "value": 175,
        "type": "standard",
        "state": "visible",
        "description": (
            "<h3>Era II: The Settlement — The Lost Extension</h3>"
            "<p>When the settlement's treasury was audited, officials knew the critical record was stored in a file named <code>ledger</code>. To evade scrutiny, an archivist changed the file extension to an unusual or retired format.</p>"
            "<p>You know the resource is located at <code>/ledger.[ext]</code>. Fuzz the file extension using the provided <code>extensions.txt</code> dictionary to recover the original file and claim the flag.</p>"
            "<hr>"
            "<p><strong>Target Service:</strong> <a href=\"http://flagfallctf.duckdns.org:5007\" target=\"_blank\"><code>http://flagfallctf.duckdns.org:5007</code></a></p>"
            "<p><strong>Attachment:</strong> Download <code>extensions.txt</code> below.</p>"
        ),
        "flags": ["flag{lost_ledger_extension_uncovered}"],
        "tags": ["web", "brute-force"],
        "hints": [
            {"content": "Use ffuf or gobuster to fuzz the extension: ffuf -u http://flagfallctf.duckdns.org:5007/ledger.FUZZ -w extensions.txt", "cost": 0},
            {"content": "The valid extension is .old (http://flagfallctf.duckdns.org:5007/ledger.old).", "cost": 30}
        ],
        "dir": "04-the-lost-extension",
        "file": "extensions.txt"
    }
]

def setup_challenges():
    app = create_app()
    with app.app_context():
        base_dir = SCRIPT_DIR
        uploads_base = os.path.join(app.root_path, "uploads")
        os.makedirs(uploads_base, exist_ok=True)

        for data in BRUTE_CHALLENGES:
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

            # Flags (Single canonical verified flag)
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

            # File Attachment (if applicable)
            if data["file"]:
                src_file = os.path.join(base_dir, "challenges", data["dir"], data["file"])
                if not os.path.exists(src_file):
                    src_file = os.path.join(base_dir, data["file"])

                if os.path.exists(src_file):
                    with open(src_file, "rb") as fp:
                        content_bytes = fp.read()
                    file_sha1 = hashlib.sha1(content_bytes).hexdigest()

                    existing_cf = ChallengeFiles.query.filter_by(challenge_id=chall.id).first()
                    if existing_cf and not existing_cf.location.endswith("/" + data["file"]):
                        print(f"    [*] Removing old attachment: {existing_cf.location}")
                        db.session.delete(existing_cf)
                        db.session.commit()
                        existing_cf = None

                    if not existing_cf:
                        folder_hash = hashlib.md5(content_bytes).hexdigest()
                        target_dir = os.path.join(uploads_base, folder_hash)
                        os.makedirs(target_dir, exist_ok=True)
                        target_file = os.path.join(target_dir, data["file"])
                        shutil.copyfile(src_file, target_file)

                        db_location = f"{folder_hash}/{data['file']}"
                        cf = ChallengeFiles(
                            challenge_id=chall.id,
                            location=db_location,
                            type="challenge",
                            sha1sum=file_sha1
                        )
                        db.session.add(cf)
                        db.session.commit()
                        print(f"    [+] Attached file: {data['file']} -> {db_location}")
                    else:
                        print(f"    [*] File already attached: {existing_cf.location}")

        print("\n[+] All 4 Directory Brute-Forcing challenges successfully imported into CTFd!")

if __name__ == "__main__":
    setup_challenges()
