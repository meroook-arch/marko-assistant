import pandas as pd
import os

def generate_business_report(file_path=r'C:\MARKO\data\final_data_mldc.csv'):
    df = pd.read_csv(file_path)
    
    # 1. تحليل الديون (Due Analysis)
    debtors = df[df['Due'] > 1000][['Patient Name', 'Due', 'Payment Method']]
    
    # 2. تحليل أداء الأطباء (Doctor Performance)
    doc_perf = df.groupby('Consulted By')['Profit'].sum().sort_values(ascending=False)
    
    # 3. تحليل الربحية حسب نوع العلاج
    treatment_profit = df.groupby('Treatment')['Profit'].mean().sort_values(ascending=False)

    # حفظ النتائج في ملف تقرير
    with open('MARKO_Executive_Report.txt', 'w', encoding='utf-8') as f:
        f.write("=== MARKO EXECUTIVE BUSINESS REPORT ===\n\n")
        f.write(f"Total Revenue: {df['Total Paid'].sum():,.2f}\n")
        f.write(f"Total Profit: {df['Profit'].sum():,.2f}\n")
        f.write(f"Total Outstanding Debt: {df['Due'].sum():,.2f}\n")
        f.write("\n--- TOP DEBTORS ---\n")
        f.write(debtors.to_string())
        f.write("\n\n--- DOCTOR PROFITABILITY ---\n")
        f.write(doc_perf.to_string())
        
    print("✅ Executive Report Generated: MARKO_Executive_Report.txt")

if __name__ == '__main__':
    generate_business_report()
