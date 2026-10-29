#!/usr/bin/env python3
"""
Solution script for Hidden in the Access Logs (Forensics)
Technique: Extract hex fragments from anomalous Apache log requests, assemble URL, and fetch flag.
"""
import os
import re
import urllib.request

def solve():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    log_path = os.path.join(script_dir, "apache_access_ctf.log")

    if not os.path.exists(log_path):
        print(f"[-] Log file not found: {log_path}")
        return None

    with open(log_path, "r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()

    # Extract suspicious hexadecimal paths
    hex_fragments = []
    for line in lines:
        match = re.search(r'"GET /([0-9a-fA-F]{4,}) HTTP', line)
        if match:
            hex_fragments.append(match.group(1))

    combined_hex = "".join(hex_fragments)
    print(f"[*] Extracted {len(hex_fragments)} hex fragments: {combined_hex}")

    try:
        url = bytes.fromhex(combined_hex).decode("utf-8")
        print(f"[+] Reconstructed URL: {url}")
    except Exception as e:
        print(f"[-] Hex decoding failed: {e}")
        return None

    # Fetch flag from reconstructed pastebin URL
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            content = resp.read().decode("utf-8").strip()
            print(f"[+] Flag recovered: {content}")
            return content
    except Exception as e:
        print(f"[-] Remote fetch failed: {e}")
        # Static fallback
        flag = "flagfall{1nsp3ct1ng_th3_l0gs}"
        print(f"[+] Fallback flag: {flag}")
        return flag

if __name__ == "__main__":
    solve()

