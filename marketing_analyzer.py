# MARKO Marketing Analysis Tool
import pandas as pd
import numpy as np
import os
from datetime import datetime
import json

def marketing_analysis(file_path):
    """تحليل تسويقي للبيانات"""
    print("بدء التحليل التسويقي")
    
    try:
        if file_path.endswith(".csv"):
            df = pd.read_csv(file_path, encoding="utf-8")
        else:
            df = pd.read_excel(file_path)
        
        results = {
            "file": os.path.basename(file_path),
            "analysis_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "recommendations": []
        }
        
        print("التحليل:")
        
        sales_cols = []
        for col in df.columns:
            col_lower = str(col).lower()
            if any(word in col_lower for word in ["sales", "revenue", "price"]):
                sales_cols.append(col)
        
        if sales_cols:
            print("تحليل المبيعات:")
            for col in sales_cols[:2]:
                if pd.api.types.is_numeric_dtype(df[col]):
                    total = df[col].sum()
                    print(f"{col}: إجمالي = {total:,.2f}")
        
        print("توصيات:")
        recommendations = [
            "ركز على المنتجات الأكثر مبيعاً",
            "حسن خدمة العملاء",
            "أطلق عروض موسمية"
        ]
        
        for i, rec in enumerate(recommendations, 1):
            print(f"{i}. {rec}")
            results["recommendations"].append(rec)
        
        export_dir = r"C:\MARKO\exports\marketing"
        os.makedirs(export_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_file = os.path.join(export_dir, f"marketing_analysis_{timestamp}.json")
        
        with open(report_file, "w", encoding="utf-8") as f:
            json.dump(results, f, ensure_ascii=False, indent=2)
        
        print(f"تم حفظ التقرير في: {report_file}")
        return results
        
    except Exception as e:
        print(f"خطأ: {str(e)}")
        return None

if __name__ == "__main__":
    print("أداة التحليل التسويقي جاهزة")
    data_dir = r"C:\MARKO\data"
    
    if os.path.exists(data_dir):
        files = os.listdir(data_dir)
        csv_files = [f for f in files if f.endswith((".csv", ".xlsx", ".xls"))]
        
        if csv_files:
            test_file = os.path.join(data_dir, csv_files[0])
            marketing_analysis(test_file)
        else:
            print("لا توجد ملفات بيانات")
    else:
        print("مجلد البيانات غير موجود")