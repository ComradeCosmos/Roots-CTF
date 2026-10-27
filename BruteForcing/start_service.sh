#!/bin/bash
cd /home/ubuntu/Roots-CTF/BruteForcing
if [ -f .env ]; then
    set -a
    source .env
    set +a
fi
/home/ubuntu/Roots-CTF/.venv/bin/python landing/app.py &
/home/ubuntu/Roots-CTF/.venv/bin/python challenge1/app.py &
/home/ubuntu/Roots-CTF/.venv/bin/python challenge2/app.py &
/home/ubuntu/Roots-CTF/.venv/bin/python challenge3/app.py &
/home/ubuntu/Roots-CTF/.venv/bin/python challenge4/app.py &
