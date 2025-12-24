# powerbi_exporter.py - Power BI Export
import pandas as pd
import os
from datetime import datetime

class PowerBIExporter:
    def export(self, data, filename="marko_data"):
        try:
            if isinstance(data, list):
                df = pd.DataFrame(data)
            else:
                df = data
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            export_dir = "C:\\MARKO\\exports\\powerbi"
            os.makedirs(export_dir, exist_ok=True)
            
            csv_file = f"{export_dir}\\{filename}_{timestamp}.csv"
            df.to_csv(csv_file, index=False, encoding='utf-8-sig')
            
            guide_file = f"{export_dir}\\POWERBI_GUIDE_{timestamp}.txt"
            guide = f"""Power BI Export Guide
File: {csv_file}
Date: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

Steps:
1. Open Power BI Desktop
2. Click "Get Data" -> "Text/CSV"
3. Select the CSV file
4. Click "Load"
"""
            
            with open(guide_file, 'w', encoding='utf-8') as f:
                f.write(guide)
            
            return {
                "status": "success",
                "files": {"csv": csv_file, "guide": guide_file},
                "rows": len(df),
                "columns": len(df.columns)
            }
        except Exception as e:
            return {"status": "error", "message": str(e)}