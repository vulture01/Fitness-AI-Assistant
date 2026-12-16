@echo off
cd /d "%~dp0"

echo Starting Fitness AI Assistant...

start "Fitness AI Backend" cmd /k ".venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000"

timeout /t 3 /nobreak >nul

start "Fitness AI Tunnel" cmd /k "cloudflared tunnel --url http://127.0.0.1:8000"



exit