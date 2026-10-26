#!/usr/bin/env python3
"""
Solution script for The Emperor's Hidden Permissions
Technique: Clue deduction from royal archive evidence & role identification
"""
import os

def solve():
    print("[*] Role analysis from the imperial archive:")
    print("    - Archivist: Custodian of royal manuscripts who had direct access to the files")
    print("    - Guard: Physical security of the gate")
    print("    - Treasurer: Financial ledgers and vault")
    print("    - Administrator: System-wide royal permissions")
    print("[+] Evidence identifies the unauthorized access tied to the Archivist.")
    print("[+] Flag: flag{archivist}")
    return "flag{archivist}"

if __name__ == "__main__":
    solve()
