#!/usr/bin/env python3
"""
Solution script for The Silent Script
Technique: PowerShell script reversing / Base64 variable concatenation
"""
import os
import re
import base64

def solve():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    ps_file = os.path.join(script_dir, "silent_script.ps1")
    
    with open(ps_file, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Extract partA and partB
    match_a = re.search(r"\$partA\s*=\s*['\"]([^'\"]+)['\"]", content)
    match_b = re.search(r"\$partB\s*=\s*['\"]([^'\"]+)['\"]", content)
    
    if not (match_a and match_b):
        print("[-] Could not find $partA and $partB in the script.")
        return None
    
    part_a = match_a.group(1)
    part_b = match_b.group(1)
    
    # Combined string as reconstructed in script: $partA + $partB
    combined = part_a + part_b
    flag = base64.b64decode(combined).decode("utf-8")
    
    print(f"[+] Reassembled Base64: {combined}")
    print(f"[+] Flag found: {flag}")
    return flag

if __name__ == "__main__":
    solve()

