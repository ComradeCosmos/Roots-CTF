#!/usr/bin/env bash
set -e

DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" >/dev/null 2>&1 && pwd )"

echo "[*] Starting NexusVibe OSINT Portal on port 5014..."
cd "$DIR/challenge1"
if [ ! -d "node_modules" ]; then
    npm install --production
fi
PORT=5014 node server.js

