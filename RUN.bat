@echo off
chcp 65001 > nul
cls
echo ===============================
echo      MARKO FINAL SYSTEM
echo ===============================
echo.
echo 1. Run Desktop App
echo 2. Run Web Interface  
echo 3. Open AI Assistant
echo 4. Test System
echo 5. Exit
echo.
set /p choice=Enter number: 

if "%choice%"=="1" goto desktop
if "%choice%"=="2" goto web
if "%choice%"=="3" goto assistant
if "%choice%"=="4" goto test
if "%choice%"=="5" goto exit

:desktop
echo Starting Desktop App...
call marko_env\Scripts\activate.bat
python fixed_desktop.py
goto end

:web
echo Starting Web Interface...
call marko_env\Scripts\activate.bat
streamlit run web_interface\streamlit_app.py --server.port 8501
goto end

:assistant
echo Starting AI Assistant...
call marko_env\Scripts\activate.bat
python -c "import sys; sys.path.append('.'); from agent_layer.agent_core import ai_manager; print('AI Assistant - Type exit to quit'); [exec('while True: msg=input(\"You: \"); exec(\"break\") if msg.lower() in [\"exit\",\"quit\"] else print(\"AI:\", ai_manager.process_request(\"chat\",msg)[\"message\"])')]"
pause
goto end

:test
echo Testing System...
call marko_env\Scripts\activate.bat
python -c "import pandas as pd; import streamlit as st; print('System OK')"
pause
goto end

:exit
echo Goodbye
timeout /t 2 > nul

:end
