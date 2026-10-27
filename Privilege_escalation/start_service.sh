#!/bin/bash
# Start Privilege Escalation Challenge Service
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

echo "[*] Starting Privilege Escalation Challenge..."

PORT=5012 node "$DIR/challenge1/privesc_one.js" &

echo "[+] Privilege Escalation Challenge running on port 5012"
wait
