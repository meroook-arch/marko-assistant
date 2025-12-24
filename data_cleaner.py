# MARKO Data Cleaner - تنظيف البيانات المتقدم
import pandas as pd
import numpy as np
import os
from datetime import datetime

def clean_data(file_path):
    """تنظيف البيانات الأساسي"""
    print(f"جاري تنظيف: {os.path.basename(file_path)}")
    
    try:
        # قراءة الملف
        if file_path.endswith('.csv'):
            df = pd.read_csv(file_path, encoding='utf-8')
        else:
            df = pd.read_excel(file_path)
        
        # إحصائيات قبل التنظيف
        before_rows = len(df)
        before_cols = len(df.columns)
        
        print(f"قبل التنظيف: {before_rows} صف، {before_cols} عمود")
        
        # 1. إزالة الصفوف الفارغة
        df = df.dropna(how='all')
        
        # 2. إزالة الأعمدة الفارغة
        df = df.dropna(axis=1, how='all')
        
        # 3. معالجة القيم المفقودة
        for col in df.columns:
            if df[col].dtype in ['int64', 'float64']:
                df[col].fillna(df[col].mean(), inplace=True)
            else:
                df[col].fillna('غير معروف', inplace=True)
        
        # 4. إزالة التكرارات
        df = df.drop_duplicates()
        
        # إحصائيات بعد التنظيف
        after_rows = len(df)
        after_cols = len(df.columns)
        
        print(f"بعد التنظيف: {after_rows} صف، {after_cols} عمود")
        print(f"تمت إزالة {before_rows - after_rows} صف فارغ")
        
        # حفظ الملف النظيف
        clean_dir = r"C:\MARKO\data\cleaned"
        os.makedirs(clean_dir, exist_ok=True)
        
        clean_file = os.path.join(clean_dir, f"cleaned_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv")
        df.to_csv(clean_file, index=False, encoding='utf-8')
        
        print(f"تم الحفظ في: {clean_file}")
        return clean_file
        
    except Exception as e:
        print(f"خطأ: {e}")
        return None

def get_data_files():
    """الحصول على قائمة الملفات"""
    data_dir = r"C:\MARKO\data"
    
    if not os.path.exists(data_dir):
        return []
    
    files = []
    for f in os.listdir(data_dir):
        if f.endswith(('.csv', '.xlsx', '.xls')):
            files.append(os.path.join(data_dir, f))
    
    return files

if __name__ == "__main__":
    print("أداة تنظيف البيانات جاهزة")
    files = get_data_files()
    
    if files:
        print(f"وجدت {len(files)} ملفات")
        for i, f in enumerate(files, 1):
            print(f"{i}. {os.path.basename(f)}")
    else:
        print("لا توجد ملفات بيانات")