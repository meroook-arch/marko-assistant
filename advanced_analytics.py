# advanced_analytics.py - التحليل المتقدم الأساسي
import pandas as pd
import numpy as np
from datetime import datetime

class AdvancedAnalytics:
    def analyze(self, data, analysis_type="basic"):
        try:
            if isinstance(data, list):
                df = pd.DataFrame(data)
            else:
                df = data
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            
            results = {
                "timestamp": timestamp,
                "data_shape": df.shape,
                "analysis_type": analysis_type
            }
            
            # إحصائيات أساسية
            numeric_cols = df.select_dtypes(include=[np.number]).columns
            stats = {}
            
            for col in numeric_cols:
                stats[col] = {
                    "mean": float(df[col].mean()),
                    "median": float(df[col].median()),
                    "std": float(df[col].std()),
                    "min": float(df[col].min()),
                    "max": float(df[col].max())
                }
            
            results["statistics"] = stats
            
            # إنشاء تقرير
            report = f"""Advanced Analytics Report
Date: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
Data: {df.shape[0]} rows × {df.shape[1]} columns
Analysis: {analysis_type}

Statistics:
"""
            for col, col_stats in stats.items():
                report += f"\n{col}:"
                for stat_name, stat_value in col_stats.items():
                    report += f"\n  • {stat_name}: {stat_value:.2f}"
            
            export_dir = "C:\\MARKO\\exports\\advanced_analytics"
            os.makedirs(export_dir, exist_ok=True)
            report_file = f"{export_dir}\\report_{timestamp}.txt"
            
            with open(report_file, 'w', encoding='utf-8') as f:
                f.write(report)
            
            results["report_file"] = report_file
            
            return {
                "status": "success",
                **results
            }
            
        except Exception as e:
            return {"status": "error", "message": str(e)}

def analyze_data(data, analysis_type="basic"):
    analyzer = AdvancedAnalytics()
    return analyzer.analyze(data, analysis_type)

if __name__ == "__main__":
    sample_data = [
        {"Month": 1, "Sales": 100, "Customers": 50},
        {"Month": 2, "Sales": 120, "Customers": 60}
    ]
    
    result = analyze_data(sample_data)
    print("Result:", result)