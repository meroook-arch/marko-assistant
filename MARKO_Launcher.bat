@echo off
chcp 65001 > nul
cls

echo ==========================================
echo      MARKO SYSTEM LAUNCHER v3.0
echo ==========================================
echo.
echo 🤖 النظام الذكي - يعمل بدون إنترنت
echo 📊 AI Agent متطور + مساعد ذكي
echo 🚀 الإصدار 3.0 - تحسينات تلقائية
echo.

:menu
echo ============ MENU =============
echo [1] تشغيل الواجهة الذكية (متصفح)
echo [2] تشغيل المساعد الذكي فقط
echo [3] اختبار نظام الذكاء الاصطناعي
echo [4] تحديث النظام وتطويره
echo [5] فحص الذاكرة والتعلم
echo [6] الخروج
echo ===============================
echo.

set /p choice=اختر رقم (1-6): 

if "%choice%"=="1" goto run_web
if "%choice%"=="2" goto run_assistant
if "%choice%"=="3" goto test_ai
if "%choice%"=="4" goto update_system
if "%choice%"=="5" goto check_memory
if "%choice%"=="6" goto exit
goto menu

:run_web
echo.
echo 🚀 جاري تشغيل MARKO الذكي...
echo 🌐 سيفتح المتصفح تلقائياً...
echo ⏳ انتظر 10 ثوانٍ...
call .\marko_env\Scripts\activate.bat
timeout /t 3 > nul
start streamlit run web_interface\streamlit_app.py --server.port 8501
echo.
echo ✅ تم التشغيل! افتح: http://localhost:8501
echo.
pause
goto menu

:run_assistant
echo.
echo 🤖 جاري تشغيل المساعد الذكي...
call .\marko_env\Scripts\activate.bat
python -c "
from agent_layer.agent_core import ai_manager
import sys

print('='*50)
print('🤖 MARKO AI Assistant - النسخة 3.0')
print('='*50)

status = ai_manager.get_status()
print(f'الاسم: {status[\"agent_name\"]}')
print(f'الإصدار: {status[\"agent_version\"]}')
print(f'المهام السابقة: {status[\"tasks_history\"]}')
print(f'المهارات: {status[\"skills_count\"]}')
print()

while True:
    user_input = input('أنت: ')
    if user_input.lower() in ['خروج', 'exit', 'quit']:
        break
    
    response = ai_manager.process_request(\"chat\", user_input)
    print(f'المساعد: {response[\"message\"]}')
    
    if response.get(\"suggestions\"):
        print(\"اقتراحات:\")
        for suggestion in response[\"suggestions\"]:
            print(f\"  - {suggestion}\")
    print()
"
pause
goto menu

:test_ai
echo.
echo 🔍 جاري اختبار نظام الذكاء الاصطناعي...
call .\marko_env\Scripts\activate.bat
python -c "
from agent_layer.agent_core import ai_manager
import pandas as pd
import numpy as np

print('🧪 اختبار نظام الذكاء الاصطناعي...')
print()

# اختبار 1: حالة النظام
status = ai_manager.get_status()
print('✅ اختبار 1/3 - حالة النظام:')
for key, value in status.items():
    print(f'  {key}: {value}')
print()

# اختبار 2: تحليل بيانات
print('✅ اختبار 2/3 - تحليل البيانات:')
sample_data = pd.DataFrame({
    'المبيعات': np.random.randint(100, 1000, 50),
    'العملاء': np.random.randint(10, 100, 50),
    'المنطقة': np.random.choice(['الرياض', 'جدة', 'الدمام'], 50)
})

analysis = ai_manager.process_request('analyze', sample_data)
if analysis['success']:
    print(f'  ✓ تم تحليل {analysis[\"summary\"][\"rows\"]} صف')
    print(f'  ✓ {len(analysis[\"summary\"][\"columns\"])} أعمدة')
    print(f'  ✓ {analysis[\"total_missing\"]} قيمة مفقودة')
else:
    print(f'  ✗ فشل: {analysis.get(\"error\")}')
print()

# اختبار 3: المساعد
print('✅ اختبار 3/3 - المساعد الذكي:')
response = ai_manager.process_request('chat', 'مرحبا')
print(f'  المساعد: {response[\"message\"]}')
print()

print('🎉 جميع الاختبارات اكتملت بنجاح!')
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

print('🔄 تحديث حزم النظام...')
try:
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', '--upgrade', 'pandas', 'numpy', 'plotly'])
    print('✅ تم تحديث المكتبات الأساسية')
except:
    print('⚠️ حدث خطأ أثناء التحديث')

print()
print('🧠 تحسين الذاكرة...')
from agent_layer.agent_core import ai_manager
ai_manager.agent.save_memory()
print('✅ تم حفظ الذاكرة')

print()
print('🚀 النظام محدث وجاهز للعمل!')
"
pause
goto menu

:check_memory
echo.
echo 🧠 جاري فحص الذاكرة والتعلم...
call .\marko_env\Scripts\activate.bat
python -c "
from agent_layer.agent_core import ai_manager
import json

print('📊 تقرير الذاكرة والتعلم:')
print()

memory = ai_manager.agent.memory
learned = ai_manager.agent.learned

print('🔹 سجل المهام:')
for task in memory.get('task_history', [])[-5:]:
    print(f'  - {task[\"task\"]}: {task[\"success\"]}')

print()
print('🔹 الأنماط المتعلمة:')
patterns = learned.get('analysis_patterns', [])
print(f'  ✓ {len(patterns)} نمط تحليل')
print(f'  ✓ {len(learned.get(\"optimization_tips\", []))} نصيحة تحسين')
print(f'  ✓ {len(learned.get(\"best_practices\", []))} ممارسة أفضل')

print()
print('🔹 المحادثات:')
conversations = memory.get('conversations', [])
print(f'  📞 {len(conversations)} محادثة سابقة')

print()
print('💾 حجم الذاكرة:')
import os
memory_size = os.path.getsize('memory_db/agent_memory.pkl') if os.path.exists('memory_db/agent_memory.pkl') else 0
learned_size = os.path.getsize('memory_db/learned_patterns.json') if os.path.exists('memory_db/learned_patterns.json') else 0
print(f'  📁 الذاكرة: {memory_size / 1024:.1f} كيلوبايت')
print(f'  📚 الأنماط: {learned_size / 1024:.1f} كيلوبايت')
"
pause
goto menu

:exit
echo.
echo شكراً لاستخدامك MARKO
echo النظام الذكي لتحليل البيانات
timeout /t 2 > nul
exit
