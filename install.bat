@echo off
echo =========================================
echo First Time Setup: Installing Dependencies
echo =========================================
echo.

echo [1/2] Installing Python Backend Dependencies...
cd backend
pip install -r requirements.txt
cd ..

echo.
echo [2/2] Installing Node.js Frontend Dependencies...
cd frontend
npm install
cd ..

echo.
echo =========================================
echo Setup Complete! You can now run start.bat
echo =========================================
pause
