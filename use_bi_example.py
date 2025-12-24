"""
use_bi_example.py - مثال عملي لاستخدام أدوات BI
كيفية الاستخدام:
1. python هذا_الملف.py
2. أو استورده في برامجك
"""

import sys
sys.path.insert(0, 'C:\\MARKO')

from bi_tools_core import get_marko_bi

def main():
    print("مثال: استخدام أدوات MARKO BI")
    print("=" * 40)
    
    # 1. إنشاء كائن BI
    bi = get_marko_bi()
    
    # 2. فحص النظام
    print("\n1. فحص حالة النظام:")
    status = bi.system_check()
    for folder, state in status.items():
        print(f"   {folder}: {state}")
    
    # 3. بيانات مثال
    print("\n2. إنشاء بيانات مثال:")
    sample_data = [
        {"المنتج": "حاسوب محمول", "المبيعات": 50000, "الربح": 15000, "المنطقة": "الشمال"},
        {"المنتج": "هاتف ذكي", "المبيعات": 30000, "الربح": 8000, "المنطقة": "الجنوب"},
        {"المنتج": "طابعة", "المبيعات": 15000, "الربح": 4000, "المنطقة": "الشرق"},
        {"المنتج": "شاشة", "المبيعات": 25000, "الربح": 7000, "المنطقة": "الغرب"}
    ]
    
    print(f"   عدد السجلات: {len(sample_data)}")
    print(f"   الحقول: {list(sample_data[0].keys())}")
    
    # 4. تصدير البيانات
    print("\n3. تصدير البيانات:")
    
    # تصدير لـ Power BI
    result_pbi = bi.export_csv(sample_data, "powerbi", "مبيعات_منتجات")
    if result_pbi["success"]:
        print(f"   ✓ Power BI: {result_pbi['file_path']}")
    
    # تصدير لـ Tableau
    result_tab = bi.export_csv(sample_data, "tableau", "مبيعات_منتجات")
    if result_tab["success"]:
        print(f"   ✓ Tableau: {result_tab['file_path']}")
    
    # 5. النتيجة
    print("\n" + "=" * 40)
    print("✅ تم الانتهاء!")
    print("\nيمكنك الآن:")
    print("1. فتح ملفات CSV في Power BI/Tableau")
    print("2. العثور على الملفات في:")
    print("   C:\\MARKO\\exports\\powerbi\\")
    print("   C:\\MARKO\\exports\\tableau\\")

if __name__ == "__main__":
    main()