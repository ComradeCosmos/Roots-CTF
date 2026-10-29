#!/usr/bin/env python3
"""
Solution script for The Phantom Commit (OSINT)
Technique: GitHub repository commit history reconnaissance
Target: https://github.com/Yashasvi1202/OSINT
"""
import urllib.request
import json
import re

TARGET_REPO = "Yashasvi1202/OSINT"
RAW_FILE_URL = "https://raw.githubusercontent.com/Yashasvi1202/OSINT/b77b43d804b6a4a399221388b74e4a39deacdda1/quadratic.c"
COMMITS_API = f"https://api.github.com/repos/{TARGET_REPO}/commits"

def solve():
    print(f"[*] Investigating GitHub repository: https://github.com/{TARGET_REPO}")
    
    # Try fetching the commit diff / file directly
    try:
        req = urllib.request.Request(RAW_FILE_URL, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            content = resp.read().decode("utf-8", errors="ignore")
            matches = re.findall(r"flagfall\{[^\}]+\}", content)
            if matches:
                flag = matches[0]
                print(f"[+] Flag recovered from early commit: {flag}")
                return flag
    except Exception as e:
        print(f"[-] Raw commit fetch failed: {e}")

    # Fallback to commits API
    try:
        req = urllib.request.Request(COMMITS_API, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            commits = json.loads(resp.read().decode())
            print(f"[*] Found {len(commits)} commits:")
            for c in commits:
                print(f"    - {c['sha'][:7]}: {c['commit']['message']}")
    except Exception as e:
        print(f"[-] API enumeration failed: {e}")

    return None

if __name__ == "__main__":
    solve()

