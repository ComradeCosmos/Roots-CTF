#!/bin/bash
cd /home/ubuntu/Roots-CTF/sqSQLInjection
if [ -f .env ]; then
    set -a
    source .env
    set +a
fi
PORT=5008 /home/ubuntu/Roots-CTF/.venv/bin/python server.py

