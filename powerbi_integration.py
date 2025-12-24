# powerbi_integration.py - Power BI/Tableau Integration
import pandas as pd
import os
import json
from datetime import datetime

class PowerBIExporter:
    """تصدير البيانات لـ Power BI و Tableau"""
    
    def __init__(self):
        self.export_path = "C:\\MARKO\\exports\\powerbi"
        os.makedirs(self.export_path, exist_ok=True)
    
    def export_to_powerbi(self, data, filename="marko_data"):
        """تصدير البيانات لـ Power BI"""
        try:
            # تحويل البيانات إلى DataFrame
            if isinstance(data, list):
                df = pd.DataFrame(data)
            else:
                df = data
            
            # إنشاء ملف CSV لـ Power BI
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            csv_file = f"{self.export_path}\\{filename}_{timestamp}.csv"
            df.to_csv(csv_file, index=False, encoding='utf-8-sig')
            
            # إنشاء ملف تعريف Power BI
            pbix_template = self._create_pbix_template(df, filename)
            pbix_file = f"{self.export_path}\\{filename}_{timestamp}.txt"
            
            with open(pbix_file, 'w', encoding='utf-8') as f:
                f.write(pbix_template)
            
            return {
                "status": "success",
                "csv_file": csv_file,
                "pbix_guide": pbix_file,
                "row_count": len(df),
                "column_count": len(df.columns)
            }
            
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    def _create_pbix_template(self, df, filename):
        """إنشاء قالب Power BI"""
        columns_info = []
        for col in df.columns:
            dtype = str(df[col].dtype)
            if 'int' in dtype or 'float' in dtype:
                col_type = "Decimal Number"
            elif 'datetime' in dtype:
                col_type = "Date/Time"
            else:
                col_type = "Text"
            
            columns_info.append(f"  • {col}: {col_type}")
        
        return f"""=== Power BI Template for {filename} ===

📊 Data Source Configuration:
1. Open Power BI Desktop
2. Click "Get Data" → "Text/CSV"
3. Select file: {filename}_*.csv
4. Click "Load"

🔧 Data Types:
{chr(10).join(columns_info)}

📈 Recommended Visualizations:
• Bar Chart: Categorical vs Numerical
• Line Chart: Time Series Data  
• Pie Chart: Percentage Distribution
• Table: Detailed Data View

💡 Tips:
• Use "Manage Relationships" for multiple tables
• Apply filters in Report view
• Create measures with DAX for calculations
• Publish to Power BI Service for sharing

🔄 Refresh Schedule:
• DirectQuery for real-time data
• Scheduled refresh for daily updates

📋 Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
"""

class TableauExporter(PowerBIExporter):
    """تصدير البيانات لـ Tableau"""
    
    def export_to_tableau(self, data, filename="marko_data"):
        """تصدير البيانات لـ Tableau"""
        try:
            result = self.export_to_powerbi(data, filename)
            
            if result["status"] == "success":
                # إنشاء ملف TDS لـ Tableau
                tds_template = self._create_tds_template(data, filename)
                tds_file = f"{self.export_path}\\{filename}_tableau_guide.txt"
                
                with open(tds_file, 'w', encoding='utf-8') as f:
                    f.write(tds_template)
                
                result["tableau_guide"] = tds_file
            
            return result
            
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    def _create_tds_template(self, df, filename):
        """إنشاء قالب Tableau"""
        return f"""=== Tableau Data Source Guide ===

📊 Connecting to Data:
1. Open Tableau Desktop
2. Click "Connect" → "Text file"
3. Select: {filename}_*.csv
4. Drag sheet to canvas

🔧 Field Types:
• Dimensions: Categorical fields (blue pills)
• Measures: Numerical fields (green pills)

📈 Visualization Recommendations:
1. Show Me → Bar Chart for comparisons
2. Show Me → Line Chart for trends
3. Show Me → Map for geographical data
4. Show Me → Scatter Plot for correlations

🎯 Advanced Features:
• Calculated Fields for custom metrics
• Parameters for interactive filters
• Dashboard actions for interactivity
• Story points for presentations

📤 Publishing:
• Tableau Server for team collaboration
• Tableau Public for free sharing
• Tableau Mobile for on-the-go access

🔗 Data Refresh:
• Extract for performance (TDE)
• Live connection for real-time
• Schedule extract refreshes

📋 Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
"""

# دالة مساعدة للاستخدام المباشر
def export_for_bi(data, format="both"):
    """تصدير البيانات لـ BI tools"""
    if format in ["powerbi", "both"]:
        pbi_exporter = PowerBIExporter()
        pbi_result = pbi_exporter.export_to_powerbi(data)
        print(f"Power BI Export: {pbi_result['status']}")
    
    if format in ["tableau", "both"]:
        tab_exporter = TableauExporter()
        tab_result = tab_exporter.export_to_tableau(data)
        print(f"Tableau Export: {tab_result['status']}")
    
    return {"powerbi": pbi_result, "tableau": tab_result}

if __name__ == "__main__":
    # مثال للاستخدام
    sample_data = [
        {"Product": "Laptop", "Sales": 15000, "Region": "North"},
        {"Product": "Phone", "Sales": 20000, "Region": "South"},
        {"Product": "Tablet", "Sales": 8000, "Region": "East"}
    ]
    
    result = export_for_bi(sample_data)
    print("Export completed!")