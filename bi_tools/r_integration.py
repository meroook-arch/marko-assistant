# r_integration.py - R Integration
import pandas as pd
import os
from datetime import datetime

class RIntegration:
    def run_r_analysis(self, data, analysis_type="basic"):
        try:
            if isinstance(data, list):
                df = pd.DataFrame(data)
            else:
                df = data
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            export_dir = "C:\\MARKO\\exports\\r_analysis"
            os.makedirs(export_dir, exist_ok=True)
            
            csv_file = f"{export_dir}\\data_{timestamp}.csv"
            df.to_csv(csv_file, index=False)
            
            r_script_file = f"{export_dir}\\analysis_{timestamp}.R"
            r_script = f"""# MARKO R Analysis
# Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

data <- read.csv("{csv_file}")
print("=== MARKO R ANALYSIS ===")
print(paste("File:", basename("{csv_file}")))
print(paste("Rows:", nrow(data)))
print(paste("Columns:", ncol(data)))
print("\\nColumn Names:")
print(names(data))
print("\\nSummary Statistics:")
print(summary(data))
"""
            
            with open(r_script_file, 'w', encoding='utf-8') as f:
                f.write(r_script)
            
            guide_file = f"{export_dir}\\R_GUIDE_{timestamp}.txt"
            guide = f"""R Analysis Guide
Data: {csv_file}
R Script: {r_script_file}

To run:
1. Install R from https://cran.r-project.org
2. Open RStudio or R console
3. Run: source("{r_script_file}")
"""
            
            with open(guide_file, 'w', encoding='utf-8') as f:
                f.write(guide)
            
            return {
                "status": "success",
                "files": {
                    "csv": csv_file,
                    "r_script": r_script_file,
                    "guide": guide_file
                },
                "data_shape": df.shape
            }
        except Exception as e:
            return {"status": "error", "message": str(e)}