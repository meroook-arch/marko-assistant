@echo off
chcp 65001 > nul
cls
echo ===============================
echo      MARKO FINAL SYSTEM
echo ===============================
echo.
echo 1. ????? ????? ??? ??????
echo 2. ????? ????? ?????
echo 3. ??? ??????? ?????
echo 4. ?????? ??????
echo 5. ??????
echo.
set /p choice=???? ???: 

if "%choice%"=="1" goto desktop
if "%choice%"=="2" goto web
if "%choice%"=="3" goto assistant
if "%choice%"=="4" goto test
if "%choice%"=="5" goto exit

:desktop
echo ???? ????? ????? ??? ??????...
call marko_env\Scripts\activate.bat
python fixed_desktop.py
goto end

:web
echo ???? ????? ????? ?????...
call marko_env\Scripts\activate.bat
streamlit run web_interface\streamlit_app.py --server.port 8501
goto end

:assistant
echo ???? ??? ??????? ?????...
call marko_env\Scripts\activate.bat
python -c "
import sys
sys.path.append('.')
try:
    from agent_layer.agent_core import ai_manager
    print(' MARKO AI Assistant')
    print('???? exit ??????')
    while True:
        msg = input('You: ')
        if msg.lower() in ['exit', 'quit', '????']:
            break
        response = ai_manager.process_request('chat', msg)
        print('AI:', response['message'])
except Exception as e:
    print('Error:', e)
"
pause
goto end

:test
echo ???? ?????? ??????...
call marko_env\Scripts\activate.bat
python -c "
import sys
sys.path.append('.')
print('=== System Test ===')

# Test 1: Basic imports
try:
    import pandas as pd
    print(' pandas: OK')
except:
    print(' pandas: Failed')

# Test 2: AI System
try:
    from agent_layer.agent_core import ai_manager
    print(' AI Agent: OK')
    print(f'   Version: {ai_manager.agent.version}')
except Exception as e:
    print(f' AI Agent: {e}')

# Test 3: Desktop App
try:
    import tkinter
    print(' tkinter: OK')
except:
    print(' tkinter: Failed')

print()
print(' System Ready')
"
pause
goto end

:exit
echo ?? ???????
timeout /t 2 > nul

:end
