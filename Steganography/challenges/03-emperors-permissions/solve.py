#!/usr/bin/env python3
"""
Solution script for The Emperor's Hidden Permissions
Technique: Clue deduction from royal archive evidence & role identification
"""
import os

def solve():
    print("[*] Role analysis from the imperial archive:")
    print("    - Archivist: Custodian of manuscripts")
    print("    - Guard: Physical security of the gate")
    print("    - Treasurer: Financial ledgers and vault")
    print("    - Administrator: System-wide royal permissions and overrides")
    print("[+] Evidence identifies the unauthorized access tied to administrative privilege.")
    print("[+] Accepted Flags:")
    print("    - flag{administrator}")
    print("    - flag{the_administrator}")
    return "flag{administrator}"

if __name__ == "__main__":
    solve()
