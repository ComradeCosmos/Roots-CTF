#!/bin/bash
# Stop all running CTF challenge servers
echo "[*] Stopping all CTF servers..."
pkill -f "python3.*challenge[1-4]/app.py" 2>/dev/null
pkill -f "python3.*landing/app.py" 2>/dev/null
echo "[✓] All servers stopped."
