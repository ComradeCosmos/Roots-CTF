#!/usr/bin/env python3
import os
import sys

# Ensure current directory is on sys.path
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from app import create_app

app = create_app()

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5008))
    print(f"[*] Starting CyberVault SQL Injection service on 0.0.0.0:{port}...")
    app.run(host='0.0.0.0', port=port, debug=False)

