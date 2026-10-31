@echo off
title FlagFall: Civilization - Master Launcher
echo =======================================================================
echo   FLAGFALL: CIVILIZATION // THE LOST EXPEDITION
echo   Master Launcher: CTFd (Port 8000) + All Challenge Targets
echo =======================================================================
echo.

cd /d "%~dp0"

echo [*] Synchronizing theme...
python CTFd\apply_theme.py

echo [*] Starting CTFd on port 8000...
start "CTFd Platform (Port 8000)" python CTFd\serve.py --port 8000

echo [*] Starting Brute-Forcing Cluster (Ports 5003-5007)...
cd /d "%~dp0\BruteForcing"
start "BF Landing (:5003)" python landing\app.py
start "BF 1 (:5004)" python challenge1\app.py
start "BF 2 (:5005)" python challenge2\app.py
start "BF 3 (:5006)" python challenge3\app.py
start "BF 4 (:5007)" python challenge4\app.py

echo [*] Starting CyberVault SQLi (Port 5008)...
cd /d "%~dp0\sqSQLInjection"
set PORT=5008
start "SQLi CyberVault (:5008)" python server.py

echo [*] Starting IDOR Challenges (Ports 5009-5011)...
cd /d "%~dp0\IDOR"
set PORT=5009
start "IDOR 1 (:5009)" node challenge1\server.js
set PORT=5010
start "IDOR 2 (:5010)" node challenge2\servertwo.js
set PORT=5011
start "IDOR 3 (:5011)" node challenge3\serverthree.js

echo [*] Starting Privilege Escalation Challenges (Ports 5012-5013)...
cd /d "%~dp0\Privilege_escalation"
set PORT=5012
start "PrivEsc 1 (:5012)" node challenge1\privesc_one.js
set PORT=5013
start "PrivEsc 2 (:5013)" node challenge2\privesc_stateless_json.js

cd /d "%~dp0"
echo.
echo =======================================================================
echo   [+] ALL SERVICES RUNNING LOCALLY!
echo   CTFd Platform: http://localhost:8000
echo =======================================================================
echo Run stop_all.bat to terminate all services.
pause

