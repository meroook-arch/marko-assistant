# bi_tools.py - أدوات Business Intelligence الموحدة
import os
import sys
import pandas as pd
import numpy as np
from datetime import datetime

class BI_Manager:
    """مدير أدوات Business Intelligence الموحد"""
    
    def __init__(self):
        self.tools_dir = "C:\\MARKO\\bi_tools"
        self.exports_dir = "C:\\MARKO\\exports"
        self._ensure_directories()
        self._load_modules()
    
    def _ensure_directories(self):
        """إنشاء المجلدات المطلوبة"""
        directories = [
            self.tools_dir,
            f"{self.exports_dir}\\powerbi",
            f"{self.exports_dir}\\tableau", 
            f"{self.exports_dir}\\sql",
            f"{self.exports_dir}\\r_analysis",
            f"{self.exports_dir}\\visualizations",
            f"{self.exports_dir}\\advanced_analytics",
            f"{self.exports_dir}\\predictive_models",
            f"{self.exports_dir}\\reports"
        ]
        
        for directory in directories:
            os.makedirs(directory, exist_ok=True)
    
    def _load_modules(self):
        """تحميل وحدات BI"""
        sys.path.insert(0, "C:\\MARKO")
        
        self.modules_status = {
            "Power BI": False,
            "Tableau": False,
            "SQL": False,
            "R": False,
            "Visualization": False,
            "Advanced Analytics": False,
            "Predictive Models": False
        }
        
        # Power BI
        try:
            from powerbi_exporter import PowerBIExporter
            self.powerbi_exporter = PowerBIExporter()
            self.modules_status["Power BI"] = True
        except:
            pass
        
        # Tableau
        try:
            from tableau_exporter import TableauExporter
            self.tableau_exporter = TableauExporter()
            self.modules_status["Tableau"] = True
        except:
            pass
        
        # SQL
        try:
            from sql_manager import SQLManager
            self.sql_manager = SQLManager()
            self.modules_status["SQL"] = True
        except:
            pass
        
        # R Integration
        try:
            from r_integration import RIntegration
            self.r_integration = RIntegration()
            self.modules_status["R"] = True
        except:
            pass
        
        # Visualization
        try:
            from visualization import AdvancedVisualizer
            self.visualizer = AdvancedVisualizer()
            self.modules_status["Visualization"] = True
        except:
            pass
        
        # Advanced Analytics
        try:
            from advanced_analytics import AdvancedAnalytics
            self.advanced_analytics = AdvancedAnalytics()
            self.modules_status["Advanced Analytics"] = True
        except:
            pass
        
        # Predictive Models
        try:
            from predictive_models import PredictiveModels
            self.predictive_models = PredictiveModels()
            self.modules_status["Predictive Models"] = True
        except:
            pass
    
    def get_status(self):
        """الحصول على حالة أدوات BI"""
        return self.modules_status
    
    def export_to_all(self, data, filename="marko_data"):
        """تصدير البيانات إلى جميع أدوات BI المتاحة"""
        results = {}
        
        if self.modules_status["Power BI"]:
            results["Power BI"] = self.export_to_powerbi(data, filename)
        
        if self.modules_status["Tableau"]:
            results["Tableau"] = self.export_to_tableau(data, filename)
        
        if self.modules_status["SQL"]:
            results["SQL"] = self.export_to_sql(data, filename)
        
        if self.modules_status["R"]:
            results["R Analysis"] = self.run_r_analysis(data)
        
        if self.modules_status["Visualization"]:
            results["Visualization"] = self.create_visualizations(data, filename)
        
        if self.modules_status["Advanced Analytics"]:
            results["Advanced Analytics"] = self.run_advanced_analytics(data)
        
        if self.modules_status["Predictive Models"]:
            results["Predictive Models"] = self.run_predictive_models(data)
        
        return results
    
    def export_to_powerbi(self, data, filename="marko_data"):
        """تصدير إلى Power BI"""
        try:
            return self.powerbi_exporter.export(data, filename)
        except:
            return {"status": "error", "message": "Power BI export failed"}
    
    def export_to_tableau(self, data, filename="marko_data"):
        """تصدير إلى Tableau"""
        try:
            return self.tableau_exporter.export(data, filename)
        except:
            return {"status": "error", "message": "Tableau export failed"}
    
    def export_to_sql(self, data, filename="marko_data"):
        """تصدير إلى SQL"""
        try:
            return self.sql_manager.export_to_sql(data, filename)
        except:
            return {"status": "error", "message": "SQL export failed"}
    
    def run_r_analysis(self, data, analysis_type="basic"):
        """تشغيل تحليل R"""
        try:
            return self.r_integration.run_r_analysis(data, analysis_type)
        except:
            return {"status": "error", "message": "R analysis failed"}
    
    def create_visualizations(self, data, title="MARKO Dashboard"):
        """إنشاء تصورات"""
        try:
            return self.visualizer.create_dashboard(data, title)
        except:
            return {"status": "error", "message": "Visualization failed"}
    
    def run_advanced_analytics(self, data, analysis_type="comprehensive"):
        """تشغيل التحليل المتقدم"""
        try:
            return self.advanced_analytics.analyze(data, analysis_type)
        except:
            return {"status": "error", "message": "Advanced analytics failed"}
    
    def run_predictive_models(self, data, target_column=None, model_type="basic"):
        """تشغيل النماذج التنبؤية"""
        try:
            return self.predictive_models.create_model(data, target_column, model_type)
        except:
            return {"status": "error", "message": "Predictive models failed"}
    
    def generate_bi_report(self, data, filename="marko_report"):
        """إنشاء تقرير BI شامل"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_file = f"{self.exports_dir}\\reports\\{filename}_{timestamp}.txt"
        
        try:
            if isinstance(data, list):
                df = pd.DataFrame(data)
            else:
                df = data
        except:
            df = pd.DataFrame()
        
        report_content = f"""=== MARKO BUSINESS INTELLIGENCE REPORT ===

📊 Report Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
📁 Report File: {report_file}

📈 DATA SUMMARY:
• Rows: {len(df) if hasattr(df, '__len__') else 'N/A'}
• Columns: {len(df.columns) if hasattr(df, 'columns') else 'N/A'}

🔧 BI TOOLS STATUS:
"""
        
        for tool, available in self.modules_status.items():
            status = "✅ Available" if available else "❌ Not Available"
            report_content += f"• {tool}: {status}\n"
        
        report_content += """
🚀 RECOMMENDED WORKFLOW:
1. Clean and prepare data using MARKO Data Cleaner
2. Analyze with advanced analytics for insights
3. Visualize with interactive charts
4. Export to Power BI/Tableau for dashboards
5. Store in SQL for persistent storage

📋 NEXT STEPS:
• Run predictive models for forecasting
• Schedule automated reports
• Share insights with stakeholders
"""

        try:
            with open(report_file, 'w', encoding='utf-8') as f:
                f.write(report_content)
        except:
            os.makedirs(os.path.dirname(report_file), exist_ok=True)
            with open(report_file, 'w', encoding='utf-8') as f:
                f.write(report_content)
        
        return {
            "status": "success",
            "report_file": report_file,
            "data_shape": df.shape if hasattr(df, 'shape') else (0, 0),
            "tools_status": self.modules_status
        }

def get_bi_manager():
    """الحصول على مدير BI"""
    return BI_Manager()

if __name__ == "__main__":
    print("Testing BI Tools Manager...")
    manager = get_bi_manager()
    status = manager.get_status()
    print("BI Tools Status:")
    for tool, available in status.items():
        print(f"  {tool}: {'✅' if available else '❌'}")