@echo off
echo Stopping all FlagFall CTFd and challenge target processes...
taskkill /F /FI "WINDOWTITLE eq CTFd Platform*" /T 2>nul
taskkill /F /FI "WINDOWTITLE eq BF*" /T 2>nul
taskkill /F /FI "WINDOWTITLE eq SQLi*" /T 2>nul
taskkill /F /FI "WINDOWTITLE eq IDOR*" /T 2>nul
taskkill /F /FI "WINDOWTITLE eq PrivEsc*" /T 2>nul
echo All FlagFall services stopped.

