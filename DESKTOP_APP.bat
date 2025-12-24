@echo off
chcp 65001 > nul
cls
echo ========================================
echo      MARKO DESKTOP APPLICATION
echo ========================================
echo.
echo Professional Data Analysis Desktop App
echo Works 100%% Offline - No Browser Needed
echo.
echo Starting application...
call marko_env\Scripts\activate.bat
python marko_desktop_pro.py
