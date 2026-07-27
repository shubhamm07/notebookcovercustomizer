@echo off
echo Starting Notebook Designer...
echo.

echo Starting Backend Server...
start "Backend API" cmd /k "title Backend API && cd backend && python main.py"

echo Starting Frontend Server...
start "Frontend UI" cmd /k "title Frontend UI && cd frontend && npm run dev"

echo.
echo Both servers are starting in new windows!
echo Once they are ready, open http://localhost:5173 in your browser.
echo.
echo To stop the servers, run stop.bat
pause