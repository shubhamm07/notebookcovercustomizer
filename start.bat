@echo off
start "Backend" cmd /k "cd /d C:\path\to\backend && python main.py"
start "Frontend" cmd /k "cd /d C:\path\to\frontend && npm run dev"