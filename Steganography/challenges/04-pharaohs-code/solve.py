#!/usr/bin/env python3
"""
Solution script for The Pharaoh's Code
Technique: Hexadecimal string decoding from JPEG metadata
"""
import os
import re

def solve():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    image_path = os.path.join(script_dir, "image_4.jpeg")

    with open(image_path, "rb") as f:
        data = f.read()

    # Look for hex encoded flag string
    hex_pattern = re.compile(rb"[0-9a-fA-F]{20,}")
    for match in hex_pattern.finditer(data):
        try:
            decoded = bytes.fromhex(match.group().decode("ascii")).decode("utf-8")
            if "flagfall{" in decoded or "flag{" in decoded:
                print(f"[+] Found Hex: {match.group().decode('ascii')}")
                print(f"[+] Decoded Flag: {decoded}")
                return decoded
        except Exception:
            continue

    print("[-] Hex flag not found.")
    return None

if __name__ == "__main__":
    solve()
