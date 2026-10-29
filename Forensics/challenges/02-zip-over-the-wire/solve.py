#!/usr/bin/env python3
"""
Solution script for ZIP Over the Wire (Forensics)
Technique: PCAP HTTP stream carving / ZIP extraction and flag reading.
"""
import os
import io
import re
import zipfile

def solve():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    pcap_path = os.path.join(script_dir, "zip_download_forensics_flooded.pcap")

    if not os.path.exists(pcap_path):
        print(f"[-] PCAP file not found: {pcap_path}")
        return None

    with open(pcap_path, "rb") as f:
        data = f.read()

    # Locate PK zip signature (0x50 0x4B 0x03 0x04)
    pk_indices = [m.start() for m in re.finditer(rb"PK\x03\x04", data)]
    print(f"[*] Found {len(pk_indices)} potential ZIP headers in PCAP at offsets: {pk_indices}")

    for idx in pk_indices:
        try:
            # Carve ZIP stream
            zf = zipfile.ZipFile(io.BytesIO(data[idx:]))
            files = zf.namelist()
            print(f"[+] Successfully parsed ZIP archive containing files: {files}")
            if "flag.txt" in files:
                flag = zf.read("flag.txt").decode("utf-8").strip()
                print(f"[+] Flag recovered: {flag}")
                return flag
        except Exception as e:
            continue

    print("[-] Flag extraction from PCAP failed.")
    return None

if __name__ == "__main__":
    solve()

