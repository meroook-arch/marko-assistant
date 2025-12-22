# MARKO Assistant - الإصدار المبسط
import os
import pandas as pd
from datetime import datetime

def main():
    print("🤖 MARKO Assistant - الإصدار المبسط")
    print("=" * 50)
    
    # إعداد المجلدات
    for folder in ['projects', 'exports', 'logs']:
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"📁 تم إنشاء: {folder}")
    
    # اختبار مباشر بدون input
    print("\n🔍 جاري اختبار التحليل التلقائي...")
    
    # تحليل ملف employees.csv تلقائياً
    test_file = "employees.csv"
    
    if os.path.exists(test_file):
        print(f"📊 جاري تحليل: {test_file}")
        
        try:
            # قراءة الملف
            df = pd.read_csv(test_file, encoding='utf-8')
            
            # معلومات الملف
            info = {
                'الملف': test_file,
                'عدد الصفوف': len(df),
                'عدد الأعمدة': len(df.columns),
                'أسماء الأعمدة': df.columns.tolist(),
                'القيم المفقودة': int(df.isnull().sum().sum())
            }
            
            # عرض المعلومات
            print("\n📋 نتائج التحليل:")
            print("-" * 30)
            for key, value in info.items():
                if key != 'أسماء الأعمدة':
                    print(f"{key}: {value}")
            
            print(f"\n📝 أسماء الأعمدة:")
            for col in info['أسماء الأعمدة']:
                print(f"  • {col}")
            
            # اقتراحات
            print("\n💡 الاقتراحات:")
            if info['القيم المفقودة'] > 0:
                print("  • تنظيف البيانات المفقودة")
            
            if len(df) > 0:
                print(f"  • عدد السجلات: {len(df)} سجل")
            
            # حفظ التقرير
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            report_file = f"exports/report_{timestamp}.txt"
            
            with open(report_file, 'w', encoding='utf-8') as f:
                f.write("تقرير MARKO Assistant\n")
                f.write("="*40 + "\n")
                for key, value in info.items():
                    if key != 'أسماء الأعمدة':
                        f.write(f"{key}: {value}\n")
            
            print(f"\n✅ تم حفظ التقرير في: {report_file}")
            
            # عرض عينة من البيانات
            print("\n📄 عينة من البيانات (أول 3 صفوف):")
            print(df.head(3).to_string())
            
        except Exception as e:
            print(f"❌ خطأ في التحليل: {e}")
    
    else:
        print(f"❌ ملف {test_file} غير موجود")
        print("📝 يتم إنشاؤه الآن...")
        
        # إنشاء ملف تجريبي
        data = '''اسم,العمر,الراتب,القسم,تاريخ_الانضمام
أحمد,30,50000,مبيعات,2023-01-15
سارة,25,45000,موارد بشرية,2023-03-20
محمد,35,60000,تسويق,2022-11-10'''
        
        with open(test_file, 'w', encoding='utf-8') as f:
            f.write(data)
        
        print(f"✅ تم إنشاء {test_file}")
        print("🔄 جاري إعادة التشغيل...")
        main()  # إعادة التشغيل
    
    print("\n" + "=" * 50)
    print("🎉 تم الانتهاء من اختبار MARKO Assistant!")
    print("🤖 النظام جاهز للاستخدام")

if __name__ == "__main__":
    main()
