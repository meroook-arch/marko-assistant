# sql_manager.py - SQL Manager
import pandas as pd
import sqlite3
import os
from datetime import datetime

class SQLManager:
    def export_to_sql(self, data, table_name="marko_data"):
        try:
            if isinstance(data, list):
                df = pd.DataFrame(data)
            else:
                df = data
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            export_dir = "C:\\MARKO\\exports\\sql"
            os.makedirs(export_dir, exist_ok=True)
            
            db_file = f"{export_dir}\\marko_data_{timestamp}.db"
            conn = sqlite3.connect(db_file)
            
            df.to_sql(table_name, conn, if_exists='replace', index=False)
            conn.close()
            
            return {
                "status": "success",
                "database_file": db_file,
                "table": table_name,
                "rows": len(df),
                "columns": len(df.columns)
            }
        except Exception as e:
            return {"status": "error", "message": str(e)}