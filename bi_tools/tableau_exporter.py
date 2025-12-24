# tableau_exporter.py - Tableau Export
import pandas as pd
import os
from datetime import datetime

class TableauExporter:
    def export(self, data, filename="marko_data"):
        try:
            if isinstance(data, list):
                df = pd.DataFrame(data)
            else:
                df = data
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            export_dir = "C:\\MARKO\\exports\\tableau"
            os.makedirs(export_dir, exist_ok=True)
            
            csv_file = f"{export_dir}\\{filename}_{timestamp}.csv"
            df.to_csv(csv_file, index=False, encoding='utf-8-sig')
            
            guide_file = f"{export_dir}\\TABLEAU_GUIDE_{timestamp}.txt"
            guide = f"""Tableau Export Guide
File: {csv_file}
Date: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

Steps:
1. Open Tableau Desktop
2. Click "Connect" -> "Text file"
3. Select the CSV file
4. Drag sheet to canvas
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