#!/usr/bin/env bash
# ==============================================================================
#  FLAGFALL: CIVILIZATION — THE LOST EXPEDITION
#  1-Click Master Launcher: Runs CTFd + All 10 Target Challenge Services
# ==============================================================================

set -e

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT_DIR"

# Visual Theme Colors
BRONZE='\033[0;33m'
GREEN='\033[0;32m'
CYAN='\033[0;36m'
RED='\033[0;31m'
MUTED='\033[0;90m'
BOLD='\033[1m'
NC='\033[0m' # No Color

echo -e "${BRONZE}${BOLD}"
echo "  ╔═══════════════════════════════════════════════════════════════════════╗"
echo "  ║         FLAGFALL: CIVILIZATION // THE LOST EXPEDITION                 ║"
echo "  ║             1-Click Full Platform & Challenge Cluster                 ║"
echo "  ╚═══════════════════════════════════════════════════════════════════════╝"
echo -e "${NC}"

# 1. Determine Python Interpreter
PYTHON_BIN="python3"
if [ -f "$ROOT_DIR/.venv/bin/python" ]; then
    PYTHON_BIN="$ROOT_DIR/.venv/bin/python"
elif [ -f "$ROOT_DIR/CTFd/.venv/bin/python" ]; then
    PYTHON_BIN="$ROOT_DIR/CTFd/.venv/bin/python"
elif command -v python3.12 &>/dev/null; then
    PYTHON_BIN="python3.12"
elif command -v python3.11 &>/dev/null; then
    PYTHON_BIN="python3.11"
fi
echo -e "  ${MUTED}[*] Using Python: ${PYTHON_BIN}${NC}"

# 2. Check Node.js
if ! command -v node &>/dev/null; then
    echo -e "  ${RED}[!] Node.js not found. Please install Node.js (v18+) to run IDOR and PrivEsc challenges.${NC}"
fi

# 3. Synchronize Theme into CTFd Database
echo -e "  ${MUTED}[*] Synchronizing 'The Lost Expedition' theme into CTFd database...${NC}"
$PYTHON_BIN "$ROOT_DIR/CTFd/apply_theme.py" >/dev/null 2>&1 || true

# 4. Prepare BruteForcing .env
if [ ! -f "$ROOT_DIR/BruteForcing/.env" ] && [ -f "$ROOT_DIR/BruteForcing/.env.example" ]; then
    cp "$ROOT_DIR/BruteForcing/.env.example" "$ROOT_DIR/BruteForcing/.env"
fi

# 5. Check and install Node modules if missing
install_node_deps() {
    local target_dir="$1"
    if [ -d "$target_dir" ] && [ ! -d "$target_dir/node_modules" ]; then
        echo -e "  ${MUTED}[*] Installing Node dependencies in $(basename "$target_dir")...${NC}"
        (cd "$target_dir" && npm install --silent >/dev/null 2>&1 || true)
    fi
}
install_node_deps "$ROOT_DIR/IDOR/challenge1"
install_node_deps "$ROOT_DIR/IDOR/challenge2"
install_node_deps "$ROOT_DIR/IDOR/challenge3"
install_node_deps "$ROOT_DIR/Privilege_escalation/challenge1"
install_node_deps "$ROOT_DIR/Privilege_escalation/challenge2"

# 6. PID Tracker & Graceful Cleanup
CHILD_PIDS=()
cleanup() {
    echo ""
    echo -e "  ${RED}${BOLD}[!] Shutting down all FlagFall services...${NC}"
    for pid in "${CHILD_PIDS[@]}"; do
        if kill -0 "$pid" 2>/dev/null; then
            kill "$pid" 2>/dev/null || true
        fi
    done
    # Also release ports in case any child spawned sub-processes
    pkill -f "python.*serve.py.*8000" 2>/dev/null || true
    pkill -f "python.*server.py" 2>/dev/null || true
    pkill -f "python.*landing/app.py" 2>/dev/null || true
    pkill -f "python.*challenge[1-4]/app.py" 2>/dev/null || true
    pkill -f "node.*server" 2>/dev/null || true
    pkill -f "node.*privesc" 2>/dev/null || true
    echo -e "  ${GREEN}[✓] All 11 platform services cleanly terminated.${NC}"
    exit 0
}
trap cleanup SIGINT SIGTERM EXIT

echo ""
echo -e "  ${CYAN}[*] Starting all platform and challenge microservices...${NC}"

# --- A. CTFd Master Scoring Engine (Port 8000) ---
cd "$ROOT_DIR/CTFd"
$PYTHON_BIN serve.py --port 8000 >/dev/null 2>&1 &
CHILD_PIDS+=($!)

# --- B. Brute-Forcing Cluster (Ports 5003-5007) ---
cd "$ROOT_DIR/BruteForcing"
if [ -f .env ]; then
    set -a
    source .env
    set +a
fi
$PYTHON_BIN landing/app.py >/dev/null 2>&1 &
CHILD_PIDS+=($!)
$PYTHON_BIN challenge1/app.py >/dev/null 2>&1 &
CHILD_PIDS+=($!)
$PYTHON_BIN challenge2/app.py >/dev/null 2>&1 &
CHILD_PIDS+=($!)
$PYTHON_BIN challenge3/app.py >/dev/null 2>&1 &
CHILD_PIDS+=($!)
$PYTHON_BIN challenge4/app.py >/dev/null 2>&1 &
CHILD_PIDS+=($!)

# --- C. SQL Injection CyberVault (Port 5008) ---
cd "$ROOT_DIR/sqSQLInjection"
PORT=5008 $PYTHON_BIN server.py >/dev/null 2>&1 &
CHILD_PIDS+=($!)

# --- D. IDOR Cluster (Ports 5009-5011) ---
if command -v node &>/dev/null; then
    PORT=5009 node "$ROOT_DIR/IDOR/challenge1/server.js" >/dev/null 2>&1 &
    CHILD_PIDS+=($!)
    PORT=5010 node "$ROOT_DIR/IDOR/challenge2/servertwo.js" >/dev/null 2>&1 &
    CHILD_PIDS+=($!)
    PORT=5011 node "$ROOT_DIR/IDOR/challenge3/serverthree.js" >/dev/null 2>&1 &
    CHILD_PIDS+=($!)

    # --- E. Privilege Escalation Cluster (Ports 5012-5013) ---
    PORT=5012 node "$ROOT_DIR/Privilege_escalation/challenge1/privesc_one.js" >/dev/null 2>&1 &
    CHILD_PIDS+=($!)
    PORT=5013 node "$ROOT_DIR/Privilege_escalation/challenge2/privesc_stateless_json.js" >/dev/null 2>&1 &
    CHILD_PIDS+=($!)
fi

# Short pause for sockets to bind
sleep 1.5

echo ""
echo -e "  ${GREEN}${BOLD}═══════════════════════════════════════════════════════════════════════${NC}"
echo -e "  ${GREEN}${BOLD}  [✓] ALL SERVICES ACTIVE & LISTENING LOCALLY                         ${NC}"
echo -e "  ${GREEN}${BOLD}═══════════════════════════════════════════════════════════════════════${NC}"
echo ""
echo -e "  ${BOLD}CORE PLATFORM:${NC}"
echo -e "    🏛️  ${CYAN}CTFd Expedition Platform${NC}  → ${BOLD}http://localhost:8000${NC}"
echo ""
echo -e "  ${BOLD}LIVE WEB TARGETS:${NC}"
echo -e "    🧭  ${BRONZE}Brute Force Portal${NC}        → http://localhost:5003"
echo -e "    🚪  The Obvious Door (BF 1)       → http://localhost:5004"
echo -e "    📜  Builder's Dictionary (BF 2)   → http://localhost:5005"
echo -e "    📦  The Forgotten Backup (BF 3)   → http://localhost:5006"
echo -e "    📄  The Lost Extension (BF 4)     → http://localhost:5007"
echo -e "    💾  ${CYAN}CyberVault (SQL Injection)${NC}    → http://localhost:5008"
echo -e "    🗺️  The Land Registry (IDOR 1)    → http://localhost:5009"
echo -e "    📁  The Lost Directives (IDOR 2)  → http://localhost:5010"
echo -e "    📐  The Blueprint Vault (IDOR 3)  → http://localhost:5011"
echo -e "    👑  High Council Sanctum (Priv 1) → http://localhost:5012"
echo -e "    🔐  Vault Auth Node (Priv 2 JWT)  → http://localhost:5013"
echo ""
echo -e "  ${MUTED}Press ${BOLD}Ctrl + C${NC}${MUTED} anytime to terminate all services cleanly.${NC}"
echo ""

# Keep running until user stops
wait

