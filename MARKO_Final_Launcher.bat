@echo off
chcp 65001 > nul
title MARKO System Launcher
color 0A
cls

echo ==========================================
echo      MARKO SYSTEM LAUNCHER
echo ==========================================
echo.
echo IMPORTANT: Using Virtual Environment
echo.
echo Available Options:
echo [1] Run MARKO Web Interface (Streamlit)
echo [2] Test Streamlit Installation
echo [3] Open Tableau for Analysis
echo [4] Run Power BI Reports
echo [5] Full Hybrid System
echo [6] Exit Program
echo.

set /p choice=Enter choice number (1-6): 

if "%choice%"=="1" (
    echo Starting MARKO Web Interface...
    echo Activating virtual environment...
    call marko_env\Scripts\activate.bat
    timeout /t 2
    start http://localhost:8501
    if exist "web_interface\streamlit_app.py" (
        echo Running: streamlit run web_interface\streamlit_app.py
        streamlit run web_interface\streamlit_app.py
    ) else (
        echo Creating basic MARKO interface...
        streamlit hello
    )
    pause
    exit
)

if "%choice%"=="2" (
    echo Testing Streamlit Installation...
    call marko_env\Scripts\activate.bat
    streamlit hello
    pause
    exit
)

if "%choice%"=="3" (
    echo Opening Tableau...
    timeout /t 2
    if exist "tableau_exports\*.twb" (
        for /f "delims=" %%f in ('dir /b /od tableau_exports\*.twb') do set "lastTableau=%%f"
        echo Open file: tableau_exports\%lastTableau%
        start tableau_exports\%lastTableau%
    ) else (
        echo ERROR: No Tableau files found
    )
    pause
    exit
)

if "%choice%"=="4" (
    echo Preparing Power BI...
    timeout /t 2
    if exist "powerbi_exports\*.pbix" (
        for /f "delims=" %%f in ('dir /b /od powerbi_exports\*.pbix') do set "lastPowerBI=%%f"
        echo Open file: powerbi_exports\%lastPowerBI%
        start powerbi_exports\%lastPowerBI%
    ) else (
        echo ERROR: No Power BI files found
    )
    pause
    exit
)

if "%choice%"=="5" (
    echo Running Full Hybrid System...
    call marko_env\Scripts\activate.bat
    timeout /t 2
    if exist "main_hybrid.py" (
        python main_hybrid.py
    ) else (
        echo ERROR: main_hybrid.py not found
    )
    pause
    exit
)

if "%choice%"=="6" (
    echo Exiting program...
    timeout /t 1
    exit
)

echo ERROR: Invalid choice!
pause
exit