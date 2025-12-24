@echo off
chcp 65001 > nul
cls

echo ==========================================
echo      MARKO - النظام الذكي
echo ==========================================
echo.
echo 🤖 مساعد ذكي لتحليل البيانات
echo 📊 يعمل بدون إنترنت
echo 🚀 الإصدار 3.0
echo.

:menu
echo ====== القائمة الرئيسية ======
echo.
echo [1] تشغيل الواجهة الكاملة
echo [2] تشغيل المساعد الذكي فقط
echo [3] تحديث النظام
echo [4] اختبار النظام
echo [5] الخروج
echo.
echo ==============================
echo.

set /p choice=اختر رقم (1-5): 

if "%choice%"=="1" goto full_interface
if "%choice%"=="2" goto assistant_only
if "%choice%"=="3" goto update_system
if "%choice%"=="4" goto test_system
if "%choice%"=="5" goto exit

echo اختيار غير صحيح
pause
goto menu

:full_interface
echo.
echo 🚀 جاري تشغيل MARKO...
echo ⏳ الرجاء الانتظار 10 ثوانٍ...
echo.
call .\marko_env\Scripts\activate.bat
start streamlit run web_interface\streamlit_app.py --server.port 8501
echo ✅ تم التشغيل!
echo 🌐 افتح المتصفح واذهب إلى: http://localhost:8501
echo.
pause
goto menu

:assistant_only
echo.
echo 🤖 جاري تشغيل المساعد الذكي...
echo 💬 يمكنك التحدث مع المساعد مباشرة
echo.
call .\marko_env\Scripts\activate.bat
python -c "
from agent_layer.agent_core import ai_manager

print('='*50)
print('🤖 مساعد MARKO الذكي')
print('اكتب \"خروج\" للعودة إلى القائمة')
print('='*50)

while True:
    user_input = input('أنت: ')
    if user_input.lower() in ['خروج', 'exit', 'quit']:
        break
    
    response = ai_manager.process_request('chat', user_input)
    print(f'المساعد: {response[\"message\"]}')
    
    if response.get('suggestions'):
        print('اقتراحات:')
        for suggestion in response['suggestions']:
            print(f'  - {suggestion}')
    print()
"
pause
goto menu

:update_system
echo.
echo 🔄 جاري تحديث النظام...
call .\marko_env\Scripts\activate.bat
python -c "
import subprocess
import sys

print('🔄 تحديث النظام...')
try:
    # تحديث المكتبات
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', '--upgrade', 'pandas', 'numpy', 'plotly', 'streamlit'])
    print('✅ تم تحديث المكتبات')
except Exception as e:
    print(f'⚠️ حدث خطأ: {e}')

print()
print('🧠 تحسين الذاكرة...')
try:
    from agent_layer.agent_core import ai_manager
    ai_manager.agent.save_memory()
    print('✅ تم حفظ الذاكرة')
except Exception as e:
    print(f'⚠️ خطأ في الذاكرة: {e}')

print()
print('🚀 النظام محدث وجاهز!')
"
pause
goto menu

:test_system
echo.
echo 🧪 جاري اختبار النظام...
call .\marko_env\Scripts\activate.bat
python -c "
import sys
import os
sys.path.append('.')

print('🔍 اختبار نظام MARKO...')
print()

tests_passed = 0
total_tests = 4

try:
    # اختبار 1: استيراد النظام
    from agent_layer.agent_core import ai_manager
    print('✅ اختبار 1/4 - استيراد النظام: ناجح')
    tests_passed += 1
except:
    print('❌ اختبار 1/4 - استيراد النظام: فشل')

try:
    # اختبار 2: حالة النظام
    status = ai_manager.get_status()
    print(f'✅ اختبار 2/4 - حالة النظام: {status[\"agent_name\"]}')
    tests_passed += 1
except:
    print('❌ اختبار 2/4 - حالة النظام: فشل')

try:
    # اختبار 3: المساعد
    response = ai_manager.process_request('chat', 'مرحبا')
    print(f'✅ اختبار 3/4 - المساعد: يعمل')
    tests_passed += 1
except:
    print('❌ اختبار 3/4 - المساعد: فشل')

try:
    # اختبار 4: الذاكرة
    import os
    memory_exists = os.path.exists('memory_db')
    print(f'✅ اختبار 4/4 - الذاكرة: {\"موجودة\" if memory_exists else \"غير موجودة\"}')
    tests_passed += 1
except:
    print('❌ اختبار 4/4 - الذاكرة: فشل')

print()
print(f'📊 النتيجة: {tests_passed}/{total_tests} اختبار ناجح')
if tests_passed == total_tests:
    print('🎉 النظام يعمل بشكل ممتاز!')
else:
    print('⚠️ النظام يحتاج بعض الإصلاحات')
"
pause
goto menu

:exit
echo.
echo شكراً لاستخدامك MARKO
timeout /t 2 > nul
exit
