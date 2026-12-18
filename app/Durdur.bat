@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo Stopping Spotify Mini Bar...
powershell -NoProfile -ExecutionPolicy Bypass -Command "Get-CimInstance Win32_Process -Filter \"Name LIKE 'python%%'\" | Where-Object { $_.CommandLine -like '*spotify_bar.py*' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }" 2>nul
echo [✓] Spotify Mini Bar stopped.
timeout /t 1 >nul
exit
