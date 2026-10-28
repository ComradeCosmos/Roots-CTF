#!/usr/bin/env python3
"""
Importer script for Steganography Challenges into CTFd
Uses CTFd models and application context to directly populate database and file attachments.
"""
import os
import sys
import hashlib
import shutil

# Ensure CTFd is on sys.path
CTFD_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "CTFd"))
if CTFD_DIR not in sys.path:
    sys.path.insert(0, CTFD_DIR)

from CTFd import create_app
from CTFd.models import db, Challenges, Flags, Hints, ChallengeFiles, Tags

STEG_CHALLENGES = [
    {
        "name": "Secrets of the Ancient Archive",
        "category": "Steganography",
        "value": 50,
        "type": "standard",
        "state": "visible",
        "description": (
            "<h3>Historical Story: The Royal Archive</h3>"
            "<p>An ancient civilization left behind mysterious marks, inscriptions, and manuscripts that may contain secrets from the past. Historians believe that an important message was concealed within the royal archive.</p>"
            "<p>A suspicious image has recently been discovered among the archived records. Although it appears to be an ordinary image, it may contain information that was never meant to be seen.</p>"
            "<p>Examine the image carefully, uncover the hidden message, and reveal the secret of the ancient archive.</p>"
            "<p><strong>Your objective:</strong> Find the hidden message and recover the flag.</p>"
            "<hr><strong>Attachment:</strong> Download <code>image_1.jpeg</code> below."
        ),
        "flags": ["flagfall{secrets_of_the_first_scribes}", "flag{secrets_of_the_first_scribes}"],
        "hints": [
            {"content": "Examine the file structure or search for printable strings near the end of the file.", "cost": 0},
            {"content": "In JPEG files, image data ends with the marker 0xFF 0xD9. Any bytes appended after this delimiter are preserved without altering visual appearance.", "cost": 10}
        ],
        "dir": "01-ancient-archive",
        "file": "image_1.jpeg"
    },
    {
        "name": "The Hidden Door",
        "category": "Steganography",
        "value": 100,
        "type": "standard",
        "state": "visible",
        "description": (
            "<h3>Historical Story: The Merchant's Secret</h3>"
            "<p>An ancient merchant once kept valuable records of imports, exports, debts, and royal transactions. Before mysteriously disappearing, the merchant concealed a secret within his archive.</p>"
            "<p>A mysterious image of an ancient stone door has been recovered. It is believed to contain hidden information protected by a password.</p>"
            "<p>The merchant left behind a cryptic clue:</p>"
            "<blockquote><em>“A door is often built into me. I stand between you and what lies within, guarding secrets behind my surface.”</em></blockquote>"
            "<p>Inspect the image, uncover the hidden password, and extract the secret message concealed within.</p>"
            "<p>Can you unlock the door and recover the flag?</p>"
            "<hr><strong>Attachment:</strong> Download <code>image_2.jpeg</code> below."
        ),
        "flags": ["flagfall{secrets_behind_the_wall}", "flag{secrets_behind_the_wall}"],
        "hints": [
            {"content": "Solve the merchant's riddle to deduce the passphrase: What architectural structure is a door built into?", "cost": 0},
            {"content": "The passphrase is 'wall'. Use steghide to extract the embedded file: steghide extract -sf image_2.jpeg -p wall", "cost": 15}
        ],
        "dir": "02-hidden-door",
        "file": "image_2.jpeg"
    },
    {
        "name": "The Emperor's Hidden Permissions",
        "category": "Steganography",
        "value": 150,
        "type": "standard",
        "state": "visible",
        "description": (
            "<h3>Historical Story: Royal Secrets and Betrayal</h3>"
            "<p>The Emperor entrusted four individuals with the kingdom's most confidential affairs: the <strong>Archivist</strong>, the <strong>Guard</strong>, the <strong>Treasurer</strong>, and the <strong>Administrator</strong>.</p>"
            "<p>Recently, three confidential royal files were accessed without authorization. Suspicious activity has raised concerns that one of the Emperor's trusted individuals may have misused their permissions.</p>"
            "<p>A suspicious image recovered from the royal archive may contain evidence that reveals what happened.</p>"
            "<p>Investigate the image, uncover the hidden message, and use the evidence to identify the individual responsible.</p>"
            "<p><strong>Your objective:</strong> Follow the clues, identify the traitor, and submit the flag.</p>"
            "<hr><strong>Attachment:</strong> Download <code>image_3.bmp</code> below."
        ),
        "flags": ["flagfall{archivist}", "flag{archivist}"],
        "hints": [
            {"content": "Examine the parchment, wax seals, and administrative signatures closely.", "cost": 0},
            {"content": "The four key roles are Archivist, Guard, Treasurer, Administrator. Identify which title matches the unauthorized access.", "cost": 15}
        ],
        "dir": "03-emperors-permissions",
        "file": "image_3.bmp"
    },
    {
        "name": "The Pharaoh's Code",
        "category": "Steganography",
        "value": 100,
        "type": "standard",
        "state": "visible",
        "description": (
            "<h3>Historical Story: The Scribe's Ancient Cipher</h3>"
            "<p>An ancient Egyptian scribe concealed a secret message to protect it from being lost to time. Centuries later, an image of an ancient artifact was discovered among the remains of a forgotten archive.</p>"
            "<p>At first glance, the image appears to be an ordinary historical artifact. However, its metadata contains a hidden hexadecimal code holding the key to the Pharaoh's secret.</p>"
            "<p>Examine the image's metadata, locate the hexadecimal code, and convert it into readable text to uncover the hidden message.</p>"
            "<p>Can you decipher the Pharaoh's code and recover the flag?</p>"
            "<hr><strong>Attachment:</strong> Download <code>image_4.jpeg</code> below."
        ),
        "flags": ["flagfall{secrets_of_the_pharaoh}", "flag{secrets_of_the_pharaoh}"],
        "hints": [
            {"content": "Use tools like exiftool, strings, or a Python script to inspect all headers and metadata of image_4.jpeg.", "cost": 0},
            {"content": "Look for a 64-character hexadecimal sequence: 666c616766... Decode from hex to ASCII to reveal the flag.", "cost": 15}
        ],
        "dir": "04-pharaohs-code",
        "file": "image_4.jpeg"
    }
]

def run_import():
    app = create_app()
    base_dir = os.path.dirname(os.path.abspath(__file__))
    uploads_base = os.path.join(CTFD_DIR, "CTFd", "uploads")
    os.makedirs(uploads_base, exist_ok=True)

    with app.app_context():
        print("[+] Connecting to CTFd database...")
        for data in STEG_CHALLENGES:
            chall = Challenges.query.filter_by(name=data["name"]).first()
            if not chall:
                print(f"[+] Creating challenge: {data['name']}")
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
            else:
                print(f"[*] Updating challenge: {data['name']} (ID {chall.id})")
                chall.category = data["category"]
                chall.description = data["description"]
                chall.value = data["value"]
                chall.state = data["state"]
                chall.type = data["type"]
                db.session.commit()

            # Ensure no unwanted tags
            Tags.query.filter_by(challenge_id=chall.id).delete()

            # Flags
            Flags.query.filter_by(challenge_id=chall.id).delete()
            for f_text in data["flags"]:
                print(f"    [+] Setting flag: {f_text}")
                flag_obj = Flags(challenge_id=chall.id, content=f_text, type="static")
                db.session.add(flag_obj)
            db.session.commit()

            # Hints (replace to keep up to date)
            Hints.query.filter_by(challenge_id=chall.id).delete()
            for h_info in data["hints"]:
                print(f"    [+] Setting hint: {h_info['content'][:40]}... ({h_info['cost']} pts)")
                hint_obj = Hints(
                    challenge_id=chall.id,
                    content=h_info["content"],
                    cost=h_info["cost"],
                    type="standard"
                )
                db.session.add(hint_obj)
            db.session.commit()

            # File Attachment
            src_file = os.path.join(base_dir, "challenges", data["dir"], data["file"])
            if os.path.exists(src_file):
                with open(src_file, "rb") as fp:
                    content_bytes = fp.read()
                file_sha1 = hashlib.sha1(content_bytes).hexdigest()

                existing_cf = ChallengeFiles.query.filter_by(challenge_id=chall.id).first()
                if existing_cf and (existing_cf.sha1sum != file_sha1 or not existing_cf.location.endswith("/" + data["file"])):
                    print(f"    [*] Replacing outdated attachment: {existing_cf.location}")
                    old_path = os.path.join(uploads_base, existing_cf.location)
                    if os.path.exists(old_path):
                        try:
                            os.remove(old_path)
                        except Exception:
                            pass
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
                    print(f"    [+] Attached updated file: {data['file']} -> {db_location}")
                else:
                    print(f"    [*] File already up-to-date: {existing_cf.location}")

        print("\n[+] All Steganography challenges successfully imported into CTFd!")

if __name__ == "__main__":
    run_import()
