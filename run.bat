@echo off
rem NetLens launcher for Windows
rem Double-click this file. It will ask for Administrator rights and start the GUI.

cd /d "%~dp0"

if /i "%~1"=="elev" goto :run

rem Relaunch ourselves elevated (triggers the UAC prompt)
powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -ArgumentList 'elev' -Verb RunAs"
exit /b

:run
set "PATH=%PATH%;C:\Program Files (x86)\Nmap"
"venv\Scripts\python.exe" "__main__.py"
echo.
echo NetLens exited with code %ERRORLEVEL%
pause
