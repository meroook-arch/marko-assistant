@echo off
chcp 65001 > nul
cls
echo ========================================
echo        MARKO PROFESSIONAL SYSTEM
echo ========================================
echo.
echo [1] Launch Full Web Interface (Matrix Design)
echo [2] Export to Tableau
echo [3] Export to Power BI
echo [4] Run Database Manager
echo [5] Multilingual Marketing System
echo [6] AI Assistant Terminal
echo [7] System Test
echo [8] Exit
echo.
set /p choice=Select (1-8): 

if "%choice%"=="1" goto web
if "%choice%"=="2" goto tableau
if "%choice%"=="3" goto powerbi
if "%choice%"=="4" goto database
if "%choice%"=="5" goto marketing
if "%choice%"=="6" goto assistant
if "%choice%"=="7" goto test
if "%choice%"=="8" goto exit

:web
echo Launching MARKO Professional...
call marko_env\Scripts\activate.bat
streamlit run web_interface\streamlit_app.py --server.port 8501 --theme.base dark --theme.primaryColor "#00FF00"
goto end

:tableau
echo Exporting to Tableau...
call marko_env\Scripts\activate.bat
python -c "
import sys
sys.path.append('.')
try:
    from tools_layer.tableau_connector import export_to_tableau
    export_to_tableau()
    print('Tableau export ready')
except Exception as e:
    print(f'Error: {e}')
"
pause
goto end

:powerbi
echo Exporting to Power BI...
call marko_env\Scripts\activate.bat
python -c "
import sys
sys.path.append('.')
try:
    from tools_layer.powerbi_connector import export_to_powerbi
    export_to_powerbi()
    print('Power BI export ready')
except Exception as e:
    print(f'Error: {e}')
"
pause
goto end

:database
echo Database Manager...
call marko_env\Scripts\activate.bat
python -c "
import sys
sys.path.append('.')
try:
    from tools_layer.real_databases import DatabaseManager
    db = DatabaseManager()
    print(f'Database: {db.get_status()}')
except Exception as e:
    print(f'Error: {e}')
"
pause
goto end

:marketing
echo Marketing System...
call marko_env\Scripts\activate.bat
python -c "
import sys
sys.path.append('.')
try:
    from tools_layer.multilingual_system import MarketingAgent
    agent = MarketingAgent()
    print(f'Marketing offers: {len(agent.get_offers())}')
except Exception as e:
    print(f'Error: {e}')
"
pause
goto end

:assistant
echo AI Assistant...
call marko_env\Scripts\activate.bat
python assistant_terminal.py
goto end

:test
echo System Test...
call marko_env\Scripts\activate.bat
python -c "
import sys
sys.path.append('.')
tests = []

try:
    import pandas as pd
    tests.append(' pandas')
except:
    tests.append(' pandas')

try:
    import streamlit as st
    tests.append('? streamlit')
except:
    tests.append('? streamlit')

try:
    from agent_layer.agent_core import ai_manager
    tests.append(f'? AI Agent v{ai_manager.agent.version}')
except Exception as e:
    tests.append(f'? AI Agent: {e}')

print('System Test Results:')
for test in tests:
    print(f'  {test}')
"
pause
goto end

:exit
echo Goodbye
timeout /t 2 > nul

:end
