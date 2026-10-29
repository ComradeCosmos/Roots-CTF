#!/usr/bin/env python3
"""
Importer script for Forensics Challenges into CTFd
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

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

FORENSICS_CHALLENGES = [
    {
        "name": "Hidden in the Access Logs",
        "category": "Forensics",
        "value": 100,
        "type": "standard",
        "state": "visible",
        "description": (
            "<p>A suspicious pattern was discovered in an Apache HTTP server access log during a routine security investigation across the kingdom's central archives. At first glance, the log appears to contain ordinary web traffic, including routine page requests, API calls, and failed HTTP requests.</p>"
            "<p>However, some requests contain more than meets the eye. Hidden within anomalous request paths are fragmented hexadecimal clues left behind by an intruder.</p>"
            "<p>Analyze the provided access log, isolate the suspicious requests, reconstruct the encoded sequence, and uncover the hidden destination to retrieve the flag.</p>"
            "<hr><strong>Attachment:</strong> Download <code>apache_access_ctf.log</code> below."
        ),
        "flags": [
            "flagfall{1nsp3ct1ng_th3_l0gs}"
        ],
        "tags": ["forensics", "log-analysis", "apache", "hex"],
        "hints": [
            {"content": "Look for requests that appear unusual compared to ordinary website routes.", "cost": 10},
            {"content": "Some URL paths contain hexadecimal characters. Pay attention to their timestamps and request order.", "cost": 15},
            {"content": "Combine the hexadecimal fragments in chronological order and decode the resulting bytes as ASCII to reveal a link.", "cost": 25}
        ],
        "dir": "01-hidden-in-the-access-logs",
        "file": "apache_access_ctf.log"
    },
    {
        "name": "ZIP Over the Wire",
        "category": "Forensics",
        "value": 150,
        "type": "standard",
        "state": "visible",
        "description": (
            "<p>A routine network capture was collected from an enclave workstation. The capture contains a large amount of ordinary network traffic, background services, multiple HTTP transactions, and noise.</p>"
            "<p>Somewhere within the captured packet stream, an operative downloaded a compressed archive containing critical evidence before severing the link.</p>"
            "<p>Inspect the network traffic, locate the suspicious transaction, reconstruct or extract the downloaded archive, and recover the flag inside.</p>"
            "<hr><strong>Attachment:</strong> Download <code>zip_download_forensics_flooded.pcap</code> below."
        ),
        "flags": [
            "flagfall{z1p_ov3r_n3tw0rk_c@ptur3}"
        ],
        "tags": ["forensics", "pcap", "wireshark", "network"],
        "hints": [
            {"content": "The capture is noisy by design. Filter for HTTP traffic to eliminate background network chatter.", "cost": 10},
            {"content": "Look for an HTTP request whose URI ends with 'backup.zip'.", "cost": 15},
            {"content": "Extract or export the downloaded ZIP file from the server's HTTP response stream and inspect flag.txt.", "cost": 25}
        ],
        "dir": "02-zip-over-the-wire",
        "file": "zip_download_forensics_flooded.pcap"
    },
    {
        "name": "The Silent Script",
        "category": "Forensics",
        "value": 100,
        "type": "standard",
        "state": "visible",
        "description": (
            "<p>An analyst recovered a PowerShell diagnostic script from a compromised workstation. While the script executes and prints a routine status message, its source code contains suspicious encoded strings assembled across multiple internal variables.</p>"
            "<p>Inspect the script logic, understand the reconstruction routine, and extract the hidden flag.</p>"
            "<hr><strong>Attachment:</strong> Download <code>silent_script.ps1</code> below."
        ),
        "flags": [
            "flagfall{decode_the_script}"
        ],
        "tags": ["forensics", "powershell", "reverse-engineering", "script-analysis"],
        "hints": [
            {"content": "Look for a string assembled from multiple variables, then identify the PowerShell/.NET method used to convert it into readable text.", "cost": 10},
            {"content": "$partA and $partB are combined into a single Base64 string. The other flagfall-like strings ($oldMarker, $backupNote) are decoys.", "cost": 15},
            {"content": "Concatenate $partA and $partB in the order used by the script, then decode from Base64.", "cost": 25}
        ],
        "dir": "03-ps-script-reverse",
        "file": "silent_script.ps1"
    }
]

def run_import():
    app = create_app()
    base_dir = SCRIPT_DIR
    uploads_base = os.path.join(app.root_path, "uploads")
    os.makedirs(uploads_base, exist_ok=True)

    with app.app_context():
        print("[+] Connecting to CTFd database...")
        for data in FORENSICS_CHALLENGES:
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

            # Ensure tags
            Tags.query.filter_by(challenge_id=chall.id).delete()
            for t in data.get("tags", []):
                db.session.add(Tags(challenge_id=chall.id, value=t))
            db.session.commit()

            # Flags
            Flags.query.filter_by(challenge_id=chall.id).delete()
            for f_text in data["flags"]:
                print(f"    [+] Setting flag: {f_text}")
                flag_obj = Flags(challenge_id=chall.id, content=f_text, type="static", data="case_insensitive")
                db.session.add(flag_obj)
            db.session.commit()

            # Hints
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

        print("\n[+] All Forensics challenges successfully imported into CTFd!")

if __name__ == "__main__":
    run_import()

