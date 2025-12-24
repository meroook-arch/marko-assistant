# 🗃️ MARKO Real Database Integration
import sqlite3
import pandas as pd
from typing import Dict, List, Any, Optional
import os
import json
from datetime import datetime

class RealDatabaseManager:
    """مدير قواعد البيانات الحقيقية (MySQL, PostgreSQL, SQLite)"""
    
    def __init__(self, config_file="database_config.json"):
        self.name = "MARKO Database Manager"
        self.version = "2.0.0"
        self.connections = {}
        self.config_file = config_file
        
        print(f"🗃️ {self.name} v{self.version} initialized")
        self.load_config()
    
    def load_config(self):
        """تحميل إعدادات قواعد البيانات"""
        default_config = {
            "sqlite": {
                "enabled": True,
                "path": "database/marko.db",
                "description": "قاعدة البيانات المحلية"
            },
            "mysql": {
                "enabled": False,
                "host": "localhost",
                "port": 3306,
                "user": "root",
                "password": "",
                "database": "marko_db",
                "description": "قاعدة بيانات MySQL"
            },
            "postgresql": {
                "enabled": False,
                "host": "localhost",
                "port": 5432,
                "user": "postgres",
                "password": "",
                "database": "marko_db",
                "description": "قاعدة بيانات PostgreSQL"
            }
        }
        
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r', encoding='utf-8') as f:
                self.config = json.load(f)
        else:
            self.config = default_config
            self.save_config()
    
    def save_config(self):
        """حفظ الإعدادات"""
        os.makedirs(os.path.dirname(self.config_file) or '.', exist_ok=True)
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=2, ensure_ascii=False)
    
    def connect_sqlite(self):
        """الاتصال بـ SQLite"""
        try:
            import sqlite3
            db_path = self.config["sqlite"]["path"]
            os.makedirs(os.path.dirname(db_path), exist_ok=True)
            
            conn = sqlite3.connect(db_path)
            self.connections["sqlite"] = conn
            print(f"✅ Connected to SQLite: {db_path}")
            return conn
        except Exception as e:
            print(f"❌ SQLite connection error: {e}")
            return None
    
    def connect_mysql(self):
        """الاتصال بـ MySQL (إذا كانت المكتبات مثبتة)"""
        try:
            import mysql.connector
            config = self.config["mysql"]
            
            if not config["enabled"]:
                print("⚠️ MySQL is disabled in config")
                return None
            
            conn = mysql.connector.connect(
                host=config["host"],
                port=config["port"],
                user=config["user"],
                password=config["password"],
                database=config["database"]
            )
            self.connections["mysql"] = conn
            print(f"✅ Connected to MySQL: {config['host']}/{config['database']}")
            return conn
        except ImportError:
            print("📦 Install MySQL connector: pip install mysql-connector-python")
            return None
        except Exception as e:
            print(f"❌ MySQL connection error: {e}")
            return None
    
    def connect_postgresql(self):
        """الاتصال بـ PostgreSQL (إذا كانت المكتبات مثبتة)"""
        try:
            import psycopg2
            config = self.config["postgresql"]
            
            if not config["enabled"]:
                print("⚠️ PostgreSQL is disabled in config")
                return None
            
            conn = psycopg2.connect(
                host=config["host"],
                port=config["port"],
                user=config["user"],
                password=config["password"],
                database=config["database"]
            )
            self.connections["postgresql"] = conn
            print(f"✅ Connected to PostgreSQL: {config['host']}/{config['database']}")
            return conn
        except ImportError:
            print("📦 Install PostgreSQL connector: pip install psycopg2-binary")
            return None
        except Exception as e:
            print(f"❌ PostgreSQL connection error: {e}")
            return None
    
    def get_connection(self, db_type="sqlite"):
        """الحصول على اتصال قاعدة بيانات"""
        if db_type in self.connections:
            return self.connections[db_type]
        
        if db_type == "sqlite":
            return self.connect_sqlite()
        elif db_type == "mysql":
            return self.connect_mysql()
        elif db_type == "postgresql":
            return self.connect_postgresql()
        else:
            print(f"❌ Unknown database type: {db_type}")
            return None
    
    def execute_query(self, query: str, db_type="sqlite", params=None):
        """تنفيذ استعلام على قاعدة البيانات"""
        conn = self.get_connection(db_type)
        if not conn:
            return None
        
        try:
            cursor = conn.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            
            # إذا كان استعلام SELECT، إرجاع النتائج
            if query.strip().lower().startswith("select"):
                columns = [desc[0] for desc in cursor.description]
                results = cursor.fetchall()
                return pd.DataFrame(results, columns=columns)
            else:
                conn.commit()
                return {"affected_rows": cursor.rowcount, "status": "success"}
        
        except Exception as e:
            print(f"❌ Query execution error: {e}")
            return {"error": str(e), "status": "failed"}
        finally:
            if conn:
                cursor.close()
    
    def migrate_data(self, source_type, target_type, table_name):
        """هجرة البيانات بين قواعد البيانات"""
        print(f"🔄 Migrating data from {source_type} to {target_type}...")
        
        # جلب البيانات من المصدر
        source_data = self.execute_query(f"SELECT * FROM {table_name}", source_type)
        
        if source_data is None or isinstance(source_data, dict):
            print("❌ Failed to fetch source data")
            return False
        
        # إنشاء الجدول في الهدف (إذا لم يكن موجوداً)
        create_table_query = self._generate_create_table(source_data, table_name, target_type)
        self.execute_query(create_table_query, target_type)
        
        # إدراج البيانات
        for _, row in source_data.iterrows():
            placeholders = ", ".join(["%s"] * len(row))
            columns = ", ".join(source_data.columns)
            insert_query = f"INSERT INTO {table_name} ({columns}) VALUES ({placeholders})"
            self.execute_query(insert_query, target_type, tuple(row))
        
        print(f"✅ Data migration completed: {len(source_data)} rows")
        return True
    
    def _generate_create_table(self, df, table_name, db_type):
        """توليد استعلام CREATE TABLE بناءً على DataFrame"""
        columns = []
        
        for col_name, col_type in df.dtypes.items():
            if db_type == "mysql":
                if "int" in str(col_type):
                    sql_type = "INT"
                elif "float" in str(col_type):
                    sql_type = "FLOAT"
                elif "datetime" in str(col_type):
                    sql_type = "DATETIME"
                else:
                    sql_type = "VARCHAR(255)"
            elif db_type == "postgresql":
                if "int" in str(col_type):
                    sql_type = "INTEGER"
                elif "float" in str(col_type):
                    sql_type = "REAL"
                elif "datetime" in str(col_type):
                    sql_type = "TIMESTAMP"
                else:
                    sql_type = "TEXT"
            else:  # sqlite
                sql_type = "TEXT"
            
            columns.append(f"{col_name} {sql_type}")
        
        columns_sql = ", ".join(columns)
        return f"CREATE TABLE IF NOT EXISTS {table_name} ({columns_sql})"
    
    def backup_database(self, db_type, backup_path=None):
        """إنشاء نسخة احتياطية من قاعدة البيانات"""
        if backup_path is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_path = f"backups/{db_type}_backup_{timestamp}.sql"
        
        os.makedirs(os.path.dirname(backup_path), exist_ok=True)
        
        if db_type == "sqlite":
            import shutil
            db_path = self.config["sqlite"]["path"]
            shutil.copy2(db_path, backup_path)
            print(f"💾 SQLite backup created: {backup_path}")
            return backup_path
        else:
            # لـ MySQL/PostgreSQL يمكن استخدام mysqldump/pg_dump
            print(f"⚠️ Manual backup required for {db_type}")
            print(f"   Use: mysqldump -u user -p database > {backup_path}" if db_type == "mysql" else f"   Use: pg_dump database > {backup_path}")
            return None
    
    def get_database_info(self):
        """الحصول على معلومات عن قواعد البيانات المتاحة"""
        info = {
            "available_databases": [],
            "connections": list(self.connections.keys()),
            "config": self.config
        }
        
        # التحقق من توفر المكتبات
        try:
            import mysql.connector
            info["available_databases"].append("mysql")
        except ImportError:
            pass
        
        try:
            import psycopg2
            info["available_databases"].append("postgresql")
        except ImportError:
            pass
        
        # SQLite دائماً متاح
        info["available_databases"].append("sqlite")
        
        return info

# اختبار النظام
if __name__ == "__main__":
    print("🧪 Testing Real Database Integration...")
    
    db_manager = RealDatabaseManager()
    
    # معلومات عن قواعد البيانات المتاحة
    info = db_manager.get_database_info()
    print(f"📊 Available databases: {info['available_databases']}")
    
    # الاتصال بـ SQLite (دائماً يعمل)
    conn = db_manager.connect_sqlite()
    
    if conn:
        # إنشاء جدول تجريبي
        db_manager.execute_query("""
            CREATE TABLE IF NOT EXISTS test_users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """, "sqlite")
        
        # إدراج بيانات تجريبية
        db_manager.execute_query("""
            INSERT OR IGNORE INTO test_users (name, email) 
            VALUES (?, ?)
        """, "sqlite", ("أحمد", "ahmed@example.com"))
        
        # قراءة البيانات
        result = db_manager.execute_query("SELECT * FROM test_users", "sqlite")
        print(f"📋 Test data: {len(result)} rows retrieved")
    
    print("✅ Real Database Integration test completed!")
