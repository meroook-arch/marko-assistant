@echo off
chcp 65001 > nul
title MARKO SYSTEM
color 0A
cls

echo.
echo ========================================
echo     MARKO INTELLIGENCE SYSTEM
echo     ??????? ??????? ??????
echo ========================================
echo.
echo ???? ???????...
echo.

cd /d C:\MARKO
start /max powershell.exe -ExecutionPolicy Bypass -NoProfile -File "RUN_MARKO_WORKING.ps1"

exit
