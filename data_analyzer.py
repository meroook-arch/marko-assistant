
# إصلاح ترميز النظام للعربية
import sys
import io

if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')


# -*- coding: utf-8 -*-
import pandas as pd
import numpy as np
import json
import os
from datetime import datetime

def comprehensive_analysis(file_path, lang="ar"):
    """تحليل شامل لكامل الملف"""
    
    print(f"\n🔍 بدء التحليل الشامل: {os.path.basename(file_path)}")
    
    try:
        # تحديد نوع الملف وتحميله
        if file_path.endswith('.csv'):
            df = pd.read_csv(file_path, encoding='utf-8')
        elif file_path.endswith(('.xlsx', '.xls')):
            df = pd.read_excel(file_path)
        else:
            print("❌ نوع ملف غير مدعوم")
            return None
        
        # معلومات أساسية
        total_rows = len(df)
        total_columns = len(df.columns)
        
        print(f"📊 حجم البيانات:")
        print(f"   • السطور الكلية: {total_rows:,}")
        print(f"   • الأعمدة الكلية: {total_columns}")
        print(f"   • الخلايا الكلية: {total_rows * total_columns:,}")
        
        # تحليل كل عمود
        print(f"\n📈 تحليل الأعمدة:")
        for i, col in enumerate(df.columns):
            col_data = df[col]
            
            # نوع البيانات
            dtype = str(col_data.dtype)
            
            # القيم الفريدة
            unique_count = col_data.nunique()
            
            # القيم الفارغة
            null_count = col_data.isnull().sum()
            null_percentage = (null_count / total_rows) * 100
            
            # إحصائيات رقمية
            if pd.api.types.is_numeric_dtype(col_data):
                stats_str = f"MIN:{col_data.min():.2f} MAX:{col_data.max():.2f} AVG:{col_data.mean():.2f}"
            else:
                stats_str = "نصي/فئوي"
            
            print(f"   {i+1}. {col}:")
            print(f"      النوع: {dtype} | الفريدة: {unique_count:,}")
            print(f"      الفارغة: {null_count:,} ({null_percentage:.1f}%)")
            print(f"      {stats_str}")
        
        # إحصائيات عامة
        print(f"\n📊 إحصائيات عامة:")
        print(f"   • استخدام الذاكرة: {df.memory_usage(deep=True).sum() / 1024 / 1024:.2f} MB")
        print(f"   • عدد الملفات المكررة: {df.duplicated().sum():,}")
        
        # حفظ التقرير
        report = {
            'file_name': os.path.basename(file_path),
            'analysis_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'total_rows': int(total_rows),
            'total_columns': int(total_columns),
            'columns': list(df.columns)
        }
        
        # حفظ التقرير كملف JSON
        report_path = f"C:\MARKO\exports\analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        os.makedirs(os.path.dirname(report_path), exist_ok=True)
        
        with open(report_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
        
        print(f"\n✅ تم حفظ التقرير في: {report_path}")
        return report_path
        
    except Exception as e:
        print(f"❌ خطأ في التحليل: {str(e)}")
        return None

def test_analysis():
    """اختبار التحليل"""
    test_file = "C:\MARKO\data\sample.csv"
    if os.path.exists(test_file):
        comprehensive_analysis(test_file)
    else:
        print("⚠️ لا توجد ملفات للتحليل")
        # إنشاء ملف تجريبي
        sample_data = {'Name': ['Ali', 'Omar', 'Lina'], 'Age': [25, 30, 22], 'Score': [85.5, 92.0, 78.5]}
        df = pd.DataFrame(sample_data)
        df.to_csv(test_file, index=False)
        print(f"✅ تم إنشاء ملف تجريبي: {test_file}")

if __name__ == "__main__":
    test_analysis()