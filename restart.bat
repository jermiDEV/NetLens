@echo off
cd /d "%~dp0"

powershell -NoProfile -Command "Stop-Process -Name python,python3.12,pythonw -Force -ErrorAction SilentlyContinue"

timeout /t 2 /nobreak >nul

set "PATH=%PATH%;C:\Program Files (x86)\Nmap"
start "" "%~dp0venv\Scripts\python.exe" "%~dp0__main__.py"
exit /b 0
