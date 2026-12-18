@echo off
chcp 65001 >nul
title Spotify Mini Bar - Desktop Shortcut Creator
cd /d "%~dp0"

echo Creating desktop shortcut...
set APP_DIR=%~dp0
set TARGET_VBS=%APP_DIR%Baslat.vbs
set ICON_FILE=%APP_DIR%assets\spotify.ico

powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$ws = New-Object -ComObject WScript.Shell; " ^
  "$desktop = [Environment]::GetFolderPath('Desktop'); " ^
  "$s = $ws.CreateShortcut(\"$desktop\Spotify Mini Bar.lnk\"); " ^
  "$s.TargetPath = 'wscript.exe'; " ^
  "$s.Arguments = '\"%TARGET_VBS%\"'; " ^
  "$s.WorkingDirectory = '%APP_DIR%'; " ^
  "$s.IconLocation = '%ICON_FILE%'; " ^
  "$s.Description = 'Spotify Floating Mini Player Widget (Alt + N)'; " ^
  "$s.Save()"

if %errorlevel% equ 0 (
    echo [✓] 'Spotify Mini Bar' desktop shortcut created successfully!
) else (
    echo [!] An error occurred while creating the shortcut.
)
timeout /t 2 >nul
exit
