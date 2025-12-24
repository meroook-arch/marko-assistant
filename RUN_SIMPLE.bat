@echo off
chcp 65001 > nul
cls
echo ===============================
echo      MARKO SYSTEM
echo ===============================
echo.
echo 1. تشغيل الواجهة الأساسية
echo 2. اختبار النظام
echo 3. الخروج
echo.
set /p choice=ادخل رقم: 

if "%choice%"=="1" (
    echo جاري التشغيل...
    timeout /t 2 > nul
    call .\marko_env\Scripts\activate.bat
    streamlit run web_interface\streamlit_app.py --server.port 8501
)

if "%choice%"=="2" (
    echo جاري الاختبار...
    call .\marko_env\Scripts\activate.bat
    python test_simple.py
    pause
)

if "%choice%"=="3" (
    echo مع السلامة
    timeout /t 2 > nul
    exit
)
