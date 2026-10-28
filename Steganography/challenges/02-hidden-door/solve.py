#!/usr/bin/env python3
"""
Solution script for The Hidden Door
Technique: Steghide with passphrase riddle ("wall")
"""
import os
import subprocess
import shutil

def solve():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    image_path = os.path.join(script_dir, "image_2.jpeg")
    out_file = os.path.join(script_dir, "extracted_flag.txt")

    steghide_bin = shutil.which("steghide")
    if not steghide_bin:
        # Check custom scratch tools path
        alt_paths = [
            os.path.abspath(os.path.join(script_dir, "..", "..", "..", "tools", "steghide", "steghide", "steghide.exe")),
            os.path.abspath(os.path.join(script_dir, "..", "..", "..", "..", "tools", "steghide", "steghide", "steghide.exe")),
        ]
        for p in alt_paths:
            if os.path.exists(p):
                steghide_bin = p
                break

    if not steghide_bin:
        print("[-] steghide not found. Please install steghide.")
        return None

    cmd = [steghide_bin, "extract", "-sf", image_path, "-p", "wall", "-xf", out_file, "-f"]
    proc = subprocess.run(cmd, capture_output=True, text=True)

    if proc.returncode == 0 and os.path.exists(out_file):
        with open(out_file, "r", errors="ignore") as f:
            flag = f.read().strip()
        print(f"[+] Flag recovered: {flag}")
        if os.path.exists(out_file):
            os.remove(out_file)
        return flag
    else:
        print(f"[-] Extraction failed: {proc.stderr or proc.stdout}")
        return None

if __name__ == "__main__":
    solve()
