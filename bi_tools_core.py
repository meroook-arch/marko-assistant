"""
bi_tools_core.py - نواة أدوات BI البسيطة
مثال عملي يعمل مباشرة
"""

import os
import pandas as pd
from datetime import datetime

class MarkoBICore:
    def __init__(self):
        self.base_path = "C:\\MARKO"
        
    def system_check(self):
        """فحص النظام ببساطة"""
        results = {}
        
        # فحص المجلدات الأساسية
        key_folders = [
            "bi_tools",
            "exports",
            "exports\\powerbi", 
            "exports\\tableau",
            "exports\\sql"
        ]
        
        for folder in key_folders:
            full_path = os.path.join(self.base_path, folder)
            exists = os.path.exists(full_path)
            results[folder] = "موجود ✓" if exists else "مفقود ✗"
            
        return results
    
    def export_csv(self, data, export_type="powerbi", filename="data"):
        """تصدير CSV بسيط"""
        try:
            # تحويل البيانات إلى DataFrame
            if isinstance(data, list):
                df = pd.DataFrame(data)
            elif hasattr(data, 'to_dict'):
                df = pd.DataFrame(data.to_dict())
            else:
                df = pd.DataFrame([data])
            
            # تحديد مجلد التصدير
            export_folder = os.path.join(self.base_path, "exports", export_type)
            os.makedirs(export_folder, exist_ok=True)
            
            # إنشاء اسم الملف
            timestamp = datetime.now().strftime("%Y%m%d_%H%M")
            csv_filename = f"{filename}_{timestamp}.csv"
            csv_path = os.path.join(export_folder, csv_filename)
            
            # حفظ الملف
            df.to_csv(csv_path, index=False, encoding='utf-8')
            
            return {
                "success": True,
                "message": f"تم التصدير إلى {export_type}",
                "file_path": csv_path,
                "file_size": os.path.getsize(csv_path) if os.path.exists(csv_path) else 0,
                "rows": len(df)
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"خطأ: {str(e)}"
            }
    
    def quick_export(self, data):
        """تصدير سريع لجميع الأنواع"""
        results = {}
        
        types = ["powerbi", "tableau", "sql"]
        for export_type in types:
            result = self.export_csv(data, export_type, "marko_export")
            results[export_type] = result["success"]
            
        return results

# دالة مساعدة للاستخدام السريع
def get_marko_bi():
    return MarkoBICore()

# اختبار تلقائي إذا تم تشغيل الملف مباشرة
if __name__ == "__main__":
    print("=== اختبار نواة أدوات BI ===")
    print()
    
    bi = get_marko_bi()
    
    # 1. فحص النظام
    print("1. فحص المجلدات:")
    checks = bi.system_check()
    for folder, status in checks.items():
        print(f"   {folder}: {status}")
    
    print()
    
    # 2. اختبار تصدير
    print("2. اختبار تصدير:")
    test_data = [
        {"Name": "اختبار 1", "Value": 100, "Category": "A"},
        {"Name": "اختبار 2", "Value": 200, "Category": "B"},
        {"Name": "اختبار 3", "Value": 300, "Category": "A"}
    ]
    
    result = bi.export_csv(test_data, "powerbi", "test_data")
    
    if result["success"]:
        print(f"   ✓ تم بنجاح!")
        print(f"   📁 الملف: {result['file_path']}")
        print(f"   📊 الصفوف: {result['rows']}")
    else:
        print(f"   ✗ فشل: {result['message']}")
    
    print()
    print("✅ جاهز للاستخدام!")