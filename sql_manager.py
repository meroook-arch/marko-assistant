# sql_manager.py - إدارة قواعد البيانات SQL
import pandas as pd
import sqlite3
import pyodbc
from datetime import datetime

class SQLManager:
    """مدير قواعد البيانات SQL"""
    
    def __init__(self, db_type="sqlite", connection_string=None):
        self.db_type = db_type
        self.connection_string = connection_string or "C:\\MARKO\\data\\marko_database.db"
        self.conn = None
        
    def connect(self):
        """الاتصال بقاعدة البيانات"""
        try:
            if self.db_type == "sqlite":
                self.conn = sqlite3.connect(self.connection_string)
                print("✅ تم الاتصال بقاعدة SQLite")
            elif self.db_type == "mssql":
                self.conn = pyodbc.connect(self.connection_string)
                print("✅ تم الاتصال بـ SQL Server")
            return True
        except Exception as e:
            print(f"❌ خطأ في الاتصال: {e}")
            return False
    
    def create_table(self, table_name, df):
        """إنشاء جدول من DataFrame"""
        try:
            df.to_sql(table_name, self.conn, if_exists='replace', index=False)
            print(f"✅ تم إنشاء الجدول: {table_name}")
            return True
        except Exception as e:
            print(f"❌ خطأ في إنشاء الجدول: {e}")
            return False
    
    def run_query(self, query):
        """تنفيذ استعلام SQL"""
        try:
            result = pd.read_sql_query(query, self.conn)
            print(f"✅ تم تنفيذ الاستعلام، النتائج: {len(result)} صف")
            return result
        except Exception as e:
            print(f"❌ خطأ في الاستعلام: {e}")
            return None
    
    def export_to_sql(self, data, table_name="marko_data"):
        """تصدير البيانات إلى SQL"""
        if not self.connect():
            return {"status": "error", "message": "فشل الاتصال"}
        
        try:
            if isinstance(data, list):
                df = pd.DataFrame(data)
            else:
                df = data
            
            self.create_table(table_name, df)
            
            # إنشاء تقرير SQL
            report = self._generate_sql_report(table_name, df)
            
            return {
                "status": "success",
                "table": table_name,
                "rows": len(df),
                "columns": list(df.columns),
                "report": report
            }
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    def _generate_sql_report(self, table_name, df):
        """إنشاء تقرير SQL"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        report = f"""=== SQL Database Report ===

📊 Table: {table_name}
📅 Created: {timestamp}

📈 Schema Information:
• Rows: {len(df)}
• Columns: {len(df.columns)}
• Column Types: {dict(df.dtypes)}

🔍 Sample Queries:

1. Select all data:
   SELECT * FROM {table_name};

2. Count rows:
   SELECT COUNT(*) FROM {table_name};

3. Basic statistics:
   SELECT 
       AVG({df.columns[1] if len(df.columns) > 1 else 'column_name'}) as average,
       MIN({df.columns[1] if len(df.columns) > 1 else 'column_name'}) as minimum,
       MAX({df.columns[1] if len(df.columns) > 1 else 'column_name'}) as maximum
   FROM {table_name};

4. Group by analysis:
   SELECT 
       {df.columns[0] if len(df.columns) > 0 else 'category'},
       COUNT(*) as count
   FROM {table_name}
   GROUP BY {df.columns[0] if len(df.columns) > 0 else 'category'};

📋 Database Connection:
• Type: {self.db_type}
• Connection: {self.connection_string}
• File: {self.connection_string if self.db_type == 'sqlite' else 'SQL Server'}

💡 Next Steps:
• Create views for complex queries
• Add indexes for performance
• Set up backup schedule
• Configure user permissions
"""
        return report

# دالة مساعدة للاستخدام
def sql_export(data, db_type="sqlite", table_name="marko_data"):
    """تصدير البيانات إلى SQL"""
    manager = SQLManager(db_type)
    return manager.export_to_sql(data, table_name)

if __name__ == "__main__":
    # مثال للاستخدام
    sample_data = [
        {"id": 1, "name": "Product A", "price": 100, "category": "Electronics"},
        {"id": 2, "name": "Product B", "price": 200, "category": "Home"},
        {"id": 3, "name": "Product C", "price": 150, "category": "Electronics"}
    ]
    
    result = sql_export(sample_data)
    print(result)