#!/bin/bash
# Start all 3 IDOR Challenge Services
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

echo "[*] Starting IDOR Challenges..."

PORT=5009 node "$DIR/challenge1/server.js" &
PORT=5010 node "$DIR/challenge2/servertwo.js" &
PORT=5011 node "$DIR/challenge3/serverthree.js" &

echo "[+] IDOR Challenges running on ports 5009, 5010, 5011"
wait
