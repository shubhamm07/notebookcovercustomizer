@echo off
echo Starting Notebook Designer...
echo.

echo [1/4] Installing Python Backend Dependencies...
cd backend
pip install -r requirements.txt
cd ..

echo [2/4] Installing Node.js Frontend Dependencies...
cd frontend
npm install
cd ..

echo [3/4] Starting Backend Server...
start "Backend API" cmd /k "cd backend && python main.py"

echo [4/4] Starting Frontend Server...
start "Frontend UI" cmd /k "cd frontend && npm run dev"

echo.
echo Both servers are starting in new windows!
echo Once they are ready, open http://localhost:5173 in your browser.
pause