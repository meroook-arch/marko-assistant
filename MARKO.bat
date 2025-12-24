@echo off
chcp 65001 > nul
title MARKO Analytics v3.0
color 0A
cls

echo.
echo ========================================
echo     MARKO ANALYTICS SYSTEM v3.0
echo     ???? ????? ???????? ?????
echo ========================================
echo.
echo ???? ???????...
echo.

powershell.exe -ExecutionPolicy Bypass -NoProfile -File "Start-MARKO.ps1"

echo.
echo ========================================
echo     ?? ????? ??????
echo ========================================
echo.
pause
