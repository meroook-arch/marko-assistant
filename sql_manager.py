# 🗃️ SQL Manager for MARKO - النظام الكامل
import sqlite3
import pandas as pd
import json
from datetime import datetime
from sqlalchemy import create_engine, text
import pymysql
import psycopg2
from typing import Dict, List, Optional

class DatabaseManager:
    """مدير قواعد البيانات المتكامل"""
    
    def __init__(self):
        self.connections = {}
        self.setup_database()
    
    def setup_database(self):
        """إعداد قاعدة البيانات الأساسية"""
        # إنشاء مجلد database إذا لم يكن موجوداً
        import os
        if not os.path.exists('database'):
            os.makedirs('database')
        
        # إنشاء SQLite database
        self.db_path = 'database/marko_system.db'
        self.init_sqlite_db()
        print("✅ Database system initialized")
    
    def init_sqlite_db(self):
        """تهيئة قاعدة SQLite"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # جدول المشاريع
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_name TEXT NOT NULL,
            client_name TEXT,
            project_type TEXT,
            file_path TEXT,
            file_size_mb REAL,
            rows_count INTEGER,
            columns_count INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            status TEXT DEFAULT 'active',
            tags TEXT
        )
        ''')
        
        # جدول التحليلات
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER,
            analysis_type TEXT,
            parameters JSON,
            results JSON,
            execution_time_seconds REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES projects (id)
        )
        ''')
        
        # جدول التقارير
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER,
            report_type TEXT,
            report_format TEXT,
            file_path TEXT,
            generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            download_count INTEGER DEFAULT 0,
            FOREIGN KEY (project_id) REFERENCES projects (id)
        )
        ''')
        
        # جدول العملاء
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS clients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_name TEXT UNIQUE,
            email TEXT,
            phone TEXT,
            company TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        ''')
        
        # جدول إحصائيات الاستخدام
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS usage_stats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            action_type TEXT,
            file_type TEXT,
            duration_seconds REAL,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            user_ip TEXT
        )
        ''')
        
        conn.commit()
        conn.close()
    
    def save_project(self, project_data: Dict):
        """حفظ مشروع جديد"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
        INSERT INTO projects 
        (project_name, client_name, project_type, file_path, 
         file_size_mb, rows_count, columns_count, tags)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            project_data.get('project_name'),
            project_data.get('client_name'),
            project_data.get('project_type'),
            project_data.get('file_path'),
            project_data.get('file_size_mb'),
            project_data.get('rows_count'),
            project_data.get('columns_count'),
            json.dumps(project_data.get('tags', []))
        ))
        
        project_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        print(f"💾 Project saved: {project_data['project_name']} (ID: {project_id})")
        return project_id
    
    def save_analysis(self, project_id: int, analysis_data: Dict):
        """حفظ نتائج التحليل"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
        INSERT INTO analyses 
        (project_id, analysis_type, parameters, results, execution_time_seconds)
        VALUES (?, ?, ?, ?, ?)
        ''', (
            project_id,
            analysis_data.get('analysis_type'),
            json.dumps(analysis_data.get('parameters', {})),
            json.dumps(analysis_data.get('results', {})),
            analysis_data.get('execution_time_seconds', 0)
        ))
        
        analysis_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        print(f"📊 Analysis saved for project ID: {project_id}")
        return analysis_id
    
    def save_report(self, project_id: int, report_data: Dict):
        """حفظ التقرير"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
        INSERT INTO reports 
        (project_id, report_type, report_format, file_path)
        VALUES (?, ?, ?, ?)
        ''', (
            project_id,
            report_data.get('report_type'),
            report_data.get('report_format'),
            report_data.get('file_path')
        ))
        
        report_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        print(f"📄 Report saved: {report_data['report_type']}")
        return report_id
    
    def get_projects(self, limit: int = 100):
        """الحصول على قائمة المشاريع"""
        conn = sqlite3.connect(self.db_path)
        query = '''
        SELECT p.*, 
               COUNT(a.id) as analysis_count,
               COUNT(r.id) as report_count
        FROM projects p
        LEFT JOIN analyses a ON p.id = a.project_id
        LEFT JOIN reports r ON p.id = r.project_id
        GROUP BY p.id
        ORDER BY p.created_at DESC
        LIMIT ?
        '''
        
        df = pd.read_sql_query(query, conn, params=(limit,))
        conn.close()
        return df
    
    def get_project_analyses(self, project_id: int):
        """الحصول على تحليلات مشروع معين"""
        conn = sqlite3.connect(self.db_path)
        query = '''
        SELECT * FROM analyses 
        WHERE project_id = ?
        ORDER BY created_at DESC
        '''
        
        df = pd.read_sql_query(query, conn, params=(project_id,))
        conn.close()
        return df
    
    def execute_query(self, sql_query: str, params: tuple = None):
        """تنفيذ استعلام SQL مخصص"""
        conn = sqlite3.connect(self.db_path)
        
        if params:
            df = pd.read_sql_query(sql_query, conn, params=params)
        else:
            df = pd.read_sql_query(sql_query, conn)
        
        conn.close()
        return df
    
    def export_to_mysql(self, table_name: str, mysql_config: Dict):
        """تصدير البيانات إلى MySQL"""
        try:
            # قراءة البيانات من SQLite
            conn_sqlite = sqlite3.connect(self.db_path)
            df = pd.read_sql_query(f"SELECT * FROM {table_name}", conn_sqlite)
            conn_sqlite.close()
            
            # الاتصال بـ MySQL
            engine = create_engine(
                f"mysql+pymysql://{mysql_config['user']}:{mysql_config['password']}"
                f"@{mysql_config['host']}:{mysql_config['port']}/{mysql_config['database']}"
            )
            
            # تصدير البيانات
            df.to_sql(table_name, engine, if_exists='replace', index=False)
            print(f"✅ Exported {len(df)} rows to MySQL table: {table_name}")
            
        except Exception as e:
            print(f"❌ Error exporting to MySQL: {e}")
    
    def export_to_postgresql(self, table_name: str, pg_config: Dict):
        """تصدير البيانات إلى PostgreSQL"""
        try:
            # قراءة البيانات من SQLite
            conn_sqlite = sqlite3.connect(self.db_path)
            df = pd.read_sql_query(f"SELECT * FROM {table_name}", conn_sqlite)
            conn_sqlite.close()
            
            # الاتصال بـ PostgreSQL
            engine = create_engine(
                f"postgresql://{pg_config['user']}:{pg_config['password']}"
                f"@{pg_config['host']}:{pg_config['port']}/{pg_config['database']}"
            )
            
            # تصدير البيانات
            df.to_sql(table_name, engine, if_exists='replace', index=False)
            print(f"✅ Exported {len(df)} rows to PostgreSQL table: {table_name}")
            
        except Exception as e:
            print(f"❌ Error exporting to PostgreSQL: {e}")
    
    def backup_database(self, backup_path: str = None):
        """إنشاء نسخة احتياطية"""
        import shutil
        import os
        
        if backup_path is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_path = f"database/backups/marko_backup_{timestamp}.db"
        
        # إنشاء مجلد النسخ الاحتياطي
        os.makedirs(os.path.dirname(backup_path), exist_ok=True)
        
        # نسخ الملف
        shutil.copy2(self.db_path, backup_path)
        print(f"💾 Database backed up to: {backup_path}")
        return backup_path
    
    def get_database_stats(self):
        """الحصول على إحصائيات قاعدة البيانات"""
        conn = sqlite3.connect(self.db_path)
        
        stats = {
            'total_projects': pd.read_sql_query('SELECT COUNT(*) as count FROM projects', conn).iloc[0]['count'],
            'total_analyses': pd.read_sql_query('SELECT COUNT(*) as count FROM analyses', conn).iloc[0]['count'],
            'total_reports': pd.read_sql_query('SELECT COUNT(*) as count FROM reports', conn).iloc[0]['count'],
            'total_clients': pd.read_sql_query('SELECT COUNT(DISTINCT client_name) as count FROM projects', conn).iloc[0]['count'],
            'database_size_mb': os.path.getsize(self.db_path) / (1024 * 1024) if os.path.exists(self.db_path) else 0
        }
        
        conn.close()
        return stats

# اختبار النظام
if __name__ == "__main__":
    print("🧪 Testing SQL Database System...")
    
    db = DatabaseManager()
    
    # اختبار إضافة مشروع
    test_project = {
        'project_name': 'اختبار تحليل المبيعات',
        'client_name': 'شركة تجريبية',
        'project_type': 'sales_analysis',
        'file_path': 'data/sales_2024.csv',
        'file_size_mb': 2.5,
        'rows_count': 10000,
        'columns_count': 15,
        'tags': ['مبيعات', 'تحليل', 'تجريبي']
    }
    
    project_id = db.save_project(test_project)
    
    # اختبار إضافة تحليل
    test_analysis = {
        'analysis_type': 'statistical_summary',
        'parameters': {'method': 'descriptive'},
        'results': {'mean': 5000, 'median': 4500, 'std': 1500},
        'execution_time_seconds': 1.5
    }
    
    analysis_id = db.save_analysis(project_id, test_analysis)
    
    # اختبار إضافة تقرير
    test_report = {
        'report_type': 'sales_report',
        'report_format': 'pdf',
        'file_path': 'reports/sales_report_001.pdf'
    }
    
    report_id = db.save_report(project_id, test_report)
    
    # عرض المشاريع
    projects = db.get_projects()
    print(f"\n📋 Total projects: {len(projects)}")
    
    # إحصائيات قاعدة البيانات
    stats = db.get_database_stats()
    print(f"\n📊 Database Statistics:")
    for key, value in stats.items():
        print(f"  {key}: {value}")
    
    print("\n✅ SQL Database System test completed successfully!")
