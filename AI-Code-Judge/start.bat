@echo off
REM Start the INSAREVIUW backend (Flask) on http://127.0.0.1:5000
cd /d "%~dp0"

if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" backend\app.py
) else (
  python backend\app.py
)

pause
