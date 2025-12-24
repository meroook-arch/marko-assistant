import os
import pandas as pd
from datetime import datetime
import json

class MarkoBISimple:
    """إدارة BI مبسطة"""
    
    def __init__(self):
        self.base_dir = "C:\\MARKO"
        self.exports_dir = "C:\\MARKO\\exports"
        
    def check_system(self):
        """فحص حالة النظام"""
        results = {}
        
        # فحص المجلدات
        folders = ["bi_tools", "exports", "exports\\powerbi"]
        for folder in folders:
            path = os.path.join(self.base_dir, folder)
            results[folder] = os.path.exists(path)
        
        # فحص المكتبات
        try:
            import pandas
            results["pandas"] = True
        except:
            results["pandas"] = False
            
        return results
    
    def export_data(self, data, tool="powerbi", filename="marko_data"):
        """تصدير البيانات"""
        try:
            # تحويل البيانات
            if isinstance(data, list):
                df = pd.DataFrame(data)
            elif isinstance(data, dict):
                df = pd.DataFrame([data])
            else:
                df = data
            
            # إنشاء المجلد إذا لم يكن موجوداً
            export_path = os.path.join(self.exports_dir, tool)
            os.makedirs(export_path, exist_ok=True)
            
            # إنشاء اسم الملف
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            csv_file = os.path.join(export_path, f"{filename}_{timestamp}.csv")
            
            # حفظ الملف
            df.to_csv(csv_file, index=False, encoding='utf-8-sig')
            
            return {
                "success": True,
                "message": "تم التصدير بنجاح",
                "file": csv_file,
                "rows": len(df),
                "tool": tool
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"خطأ في التصدير: {str(e)}",
                "file": None
            }
    
    def analyze_data(self, data):
        """تحليل بسيط للبيانات"""
        try:
            if isinstance(data, list):
                df = pd.DataFrame(data)
            else:
                df = data
            
            analysis = {
                "total_rows": len(df),
                "total_columns": len(df.columns) if hasattr(df, 'columns') else 0,
                "columns": list(df.columns) if hasattr(df, 'columns') else [],
                "timestamp": datetime.now().isoformat()
            }
            
            return {
                "success": True,
                "analysis": analysis
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": str(e)
            }

def get_bi_manager():
    """الحصول على مدير BI"""
    return MarkoBISimple()

# اختبار مباشر إذا تم تشغيل الملف
if __name__ == "__main__":
    print("=== اختبار نظام MARKO BI البسيط ===")
    manager = get_bi_manager()
    
    # فحص النظام
    print("\n1. فحص النظام:")
    checks = manager.check_system()
    for item, status in checks.items():
        print(f"   {'✓' if status else '✗'} {item}")
    
    # اختبار بسيط
    print("\n2. اختبار بسيط:")
    test_data = [{"Test": "Successful", "Value": 100}]
    result = manager.export_data(test_data, "powerbi", "test")
    
    if result["success"]:
        print(f"   ✓ {result['message']}")
        print(f"   📁 {result['file']}")
    else:
        print(f"   ✗ {result['message']}")
    
    print("\n✅ جاهز للاستخدام")