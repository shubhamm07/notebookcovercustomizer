@echo off
echo Stopping Notebook Designer servers...
echo.

echo Stopping Backend (Port 8000)...
FOR /F "tokens=5" %%T IN ('netstat -a -n -o ^| findstr :8000') DO (
    taskkill /PID %%T /T /F >nul 2>&1
)

echo Stopping Frontend (Port 5173)...
FOR /F "tokens=5" %%T IN ('netstat -a -n -o ^| findstr :5173') DO (
    taskkill /PID %%T /T /F >nul 2>&1
)

:: Fallback to window titles just in case
taskkill /FI "WINDOWTITLE eq Backend API*" /T /F >nul 2>&1
taskkill /FI "WINDOWTITLE eq Frontend UI*" /T /F >nul 2>&1

echo.
echo Servers stopped successfully.
pause