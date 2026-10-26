#!/bin/bash
# ============================================================
#  CTF Directory Brute-Forcing — Run All Challenges
# ============================================================
#  Landing Page:    http://localhost:5003
#  Challenge 1:     http://localhost:5004  (The Obvious Door)
#  Challenge 2:     http://localhost:5005  (The Builder's Dictionary)
#  Challenge 3:     http://localhost:5006  (The Forgotten Backup)
#  Challenge 4:     http://localhost:5007  (The Lost Extension)
# ============================================================

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${GREEN}"
echo "  ╔═══════════════════════════════════════════════════╗"
echo "  ║     CTF: DIRECTORY BRUTE-FORCING CHALLENGES       ║"
echo "  ║            Era II: The Settlement                  ║"
echo "  ╚═══════════════════════════════════════════════════╝"
echo -e "${NC}"

# Load .env file if it exists
if [ -f .env ]; then
    echo -e "${GREEN}[✓] Loading flags from .env file${NC}"
    set -a
    source .env
    set +a
else
    echo -e "${RED}[!] No .env file found!${NC}"
    echo -e "${YELLOW}[*] Run: cp .env.example .env && nano .env${NC}"
    echo -e "${YELLOW}[*] Then set your flags and re-run this script.${NC}"
    exit 1
fi

# Check for Flask
if ! python3 -c "import flask" 2>/dev/null; then
    echo -e "${YELLOW}[*] Flask not found. Installing requirements...${NC}"
    pip3 install -r requirements.txt
fi

# Cleanup function
cleanup() {
    echo -e "\n${RED}[!] Shutting down all challenges...${NC}"
    kill $(jobs -p) 2>/dev/null
    wait 2>/dev/null
    echo -e "${GREEN}[✓] All servers stopped.${NC}"
    exit 0
}
trap cleanup SIGINT SIGTERM

echo -e "${CYAN}[*] Starting challenge servers...${NC}"
echo ""

# Start all servers in background
python3 landing/app.py &
echo -e "  ${GREEN}[✓]${NC} Landing Page        → ${CYAN}http://localhost:5003${NC}"

python3 challenge1/app.py &
echo -e "  ${GREEN}[✓]${NC} The Obvious Door    → ${CYAN}http://localhost:5004${NC}  (75 pts)"

python3 challenge2/app.py &
echo -e "  ${GREEN}[✓]${NC} Builder's Dictionary→ ${CYAN}http://localhost:5005${NC}  (150 pts)"

python3 challenge3/app.py &
echo -e "  ${GREEN}[✓]${NC} Forgotten Backup    → ${CYAN}http://localhost:5006${NC}  (150 pts)"

python3 challenge4/app.py &
echo -e "  ${GREEN}[✓]${NC} The Lost Extension  → ${CYAN}http://localhost:5007${NC}  (175 pts)"

echo ""
echo -e "${GREEN}[✓] All 5 servers are running!${NC}"
echo -e "${YELLOW}[*] Press Ctrl+C to stop all servers.${NC}"
echo ""

wait
