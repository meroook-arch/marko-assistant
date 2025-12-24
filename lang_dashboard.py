# -*- coding: utf-8 -*-
import sys
import json
import os

def load_language(lang_code="ar"):
    """تحميل نصوص اللغة"""
    lang_path = r"C:\MARKO\langs\{}.json".format(lang_code)
    
    # إعداد الترميز للنصوص العربية
    if sys.stdout.encoding != 'utf-8':
        sys.stdout.reconfigure(encoding='utf-8')
    
    try:
        with open(lang_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"❌ خطأ في تحميل اللغة: {e}")
        return {}

def display_dashboard(lang="ar"):
    """عرض لوحة التحكم باللغة المحددة"""
    texts = load_language(lang)
    
    print("\n" + "="*50)
    print(f"📊 {texts.get('app_title', 'MARCO System')}")
    print("="*50)
    print(f"🌐 {texts.get('language', 'اللغة')}: {'العربية' if lang == 'ar' else 'English'}")
    print(f"📁 {texts.get('upload', 'رفع ملف')}")
    print(f"🔍 {texts.get('analyze', 'تحليل البيانات')}")
    print(f"📈 {texts.get('reports', 'التقارير')}")
    print(f"⚙️ {texts.get('settings', 'الإعدادات')}")
    print("="*50)
    
    return texts

if __name__ == "__main__":
    # تحديد اللغة من الإعدادات
    config_path = r"C:\MARKO\config.json"
    current_lang = "ar"
    
    if os.path.exists(config_path):
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
                current_lang = config.get('language', 'ar')
        except:
            pass
    
    # عرض لوحة التحكم
    display_dashboard(current_lang)
