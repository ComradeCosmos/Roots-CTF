#!/bin/bash
# Start all Privilege Escalation Challenge Services
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

echo "[*] Starting Privilege Escalation Challenges..."

PORT=5012 node "$DIR/challenge1/privesc_one.js" &
PORT=5013 node "$DIR/challenge2/privesc_stateless_json.js" &

echo "[+] Privilege Escalation Challenges running on ports 5012, 5013"
wait

