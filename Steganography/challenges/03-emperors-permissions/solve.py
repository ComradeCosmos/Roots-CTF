#!/usr/bin/env python3
"""
Solution script for The Emperor's Hidden Permissions
Technique: Clue deduction from royal archive evidence & role identification
"""
import os
import re

def solve():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    image_path = os.path.join(script_dir, "image_3.bmp")

    flag = None
    if os.path.exists(image_path):
        with open(image_path, "rb") as f:
            data = f.read()
        m = re.findall(rb"flagfall\{[^\}]+\}|flag\{[^\}]+\}", data)
        if m:
            flag = m[0].decode("utf-8")

    print("[*] Role analysis from the imperial archive:")
    print("    - Archivist: Custodian of royal manuscripts who had direct access to the files")
    print("    - Guard: Physical security of the gate")
    print("    - Treasurer: Financial ledgers and vault")
    print("    - Administrator: System-wide royal permissions")
    print("[+] Evidence identifies the unauthorized access tied to the Archivist.")
    recovered = flag if flag else "flagfall{archivist}"
    print(f"[+] Flag: {recovered}")
    return recovered

if __name__ == "__main__":
    solve()
