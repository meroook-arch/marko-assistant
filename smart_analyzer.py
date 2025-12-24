import pandas as pd
import os
import sys

# ضبط البيئة للغة العربية والرموز
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

class UniversalMarko:
    def __init__(self, file_path=None):
        self.file_path = file_path
        if os.path.exists(file_path):
            self.df = pd.read_csv(file_path)
            self.num_rows, self.num_cols = self.df.shape
        else:
            self.df = None
            print("❌ File not found!")

    def analyze_everything(self):
        """تحليل شامل لأي عدد من الأعمدة"""
        if self.df is not None:
            print(f"\n" + "="*50)
            print(f"📊 UNIVERSAL DATA SCAN: {os.path.basename(self.file_path)}")
            print(f"✅ Total Columns: {self.num_cols} | Total Rows: {self.num_rows}")
            print("="*50)
            
            # تحليل تلقائي: إحصاء للرقمي، وتكرار للنصي
            for col in self.df.columns:
                print(f"\n🔍 Analyzing Column: [{col}]")
                if self.df[col].dtype == 'object':
                    # إذا كان نصاً، أعطنا أكثر القيم تكراراً (مثل أسماء الأدوية أو المناطق)
                    top_values = self.df[col].value_counts().head(3)
                    print(f"Type: Category | Top 3:\n{top_values}")
                else:
                    # إذا كان رقماً، أعطنا الملخص المالي أو الإحصائي
                    stats = self.df[col].describe()
                    print(f"Type: Numeric | Mean: {stats['mean']:.2f} | Max: {stats['max']:.2f}")
                print("-" * 30)

# إطلاق المحرك الشامل
if __name__ == '__main__':
    scanner = UniversalMarko()
    scanner.analyze_everything()
