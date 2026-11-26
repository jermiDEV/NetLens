@echo off
cd /d "%~dp0"
set "PATH=%PATH%;C:\Program Files (x86)\Nmap"
"venv\Scripts\python.exe" "test_scan.py" > scan_out.txt 2> scan_err.txt
echo EXIT=%ERRORLEVEL% >> scan_err.txt
