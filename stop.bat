@echo off
echo Stopping Notebook Designer servers...
echo.

taskkill /FI "WINDOWTITLE eq Backend API*" /T /F
taskkill /FI "WINDOWTITLE eq Frontend UI*" /T /F
taskkill /FI "WINDOWTITLE eq Select Backend API*" /T /F
taskkill /FI "WINDOWTITLE eq Select Frontend UI*" /T /F

echo.
echo Servers stopped.
pause