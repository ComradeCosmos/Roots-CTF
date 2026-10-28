#!/usr/bin/env python3
"""
Solution script for Secrets of the Ancient Archive
Technique: Appended text after JPEG EOF (FF D9)
"""
import os
import re

def solve():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    image_path = os.path.join(script_dir, "image_1.jpeg")
    
    with open(image_path, "rb") as f:
        data = f.read()

    # Search for flag pattern
    flags = re.findall(rb"flagfall\{[^\}]+\}|flag\{[^\}]+\}", data)
    if flags:
        print(f"[+] Flag found: {flags[0].decode()}")
        return flags[0].decode()
    
    # Or search specifically after JPEG EOF
    eof_idx = data.rfind(b"\xff\xd9")
    if eof_idx != -1 and eof_idx + 2 < len(data):
        appended = data[eof_idx + 2:].decode("utf-8", errors="ignore")
        print(f"[+] Appended data after EOF: {appended.strip()}")
        return appended.strip()

    print("[-] Flag not found.")
    return None

if __name__ == "__main__":
    solve()
