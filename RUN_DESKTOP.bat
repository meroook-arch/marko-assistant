@echo off
chcp 65001 > nul
cls
echo ===============================
echo    MARKO Desktop Application
echo ===============================
echo.
echo ???? ????? ????? ??? ??????...
echo.
call marko_env\Scripts\activate.bat
python desktop_app.py
