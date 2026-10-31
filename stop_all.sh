#!/usr/bin/env bash
# ==============================================================================
#  FLAGFALL: CIVILIZATION // THE LOST EXPEDITION
#  Teardown Script: Stops All CTFd & Challenge Target Background Processes
# ==============================================================================

echo "[*] Stopping all FlagFall CTFd and challenge target processes..."

pkill -f "python.*serve.py.*8000" 2>/dev/null || true
pkill -f "python.*server.py" 2>/dev/null || true
pkill -f "python.*landing/app.py" 2>/dev/null || true
pkill -f "python.*challenge[1-4]/app.py" 2>/dev/null || true
pkill -f "node.*server" 2>/dev/null || true
pkill -f "node.*privesc" 2>/dev/null || true

# Kill any processes still holding target ports
PORTS=(8000 5003 5004 5005 5006 5007 5008 5009 5010 5011 5012 5013 5014)
for port in "${PORTS[@]}"; do
    PID=$(lsof -ti :$port 2>/dev/null || true)
    if [ -n "$PID" ]; then
        kill -9 $PID 2>/dev/null || true
    fi
done

echo "[✓] All FlagFall services stopped and ports released."

