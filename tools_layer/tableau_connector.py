# 📊 Tableau Real Integration - تكامل Tableau الحقيقي
import pandas as pd
import json
import os
from datetime import datetime
from typing import Dict, List, Any
import xml.etree.ElementTree as ET

class TableauConnector:
    """موصل Tableau لإنشاء ملفات Tableau تلقائياً"""
    
    def __init__(self):
        self.version = "1.0.0"
        self.supported_formats = ['.twb', '.tds', '.hyper']
        print(f"📊 Tableau Connector v{self.version} initialized")
    
    def create_tableau_workbook(self, data: pd.DataFrame, title: str, output_path: str):
        """إنشاء ملف Tableau Workbook (.twb)"""
        print(f"🛠️ Creating Tableau Workbook: {title}")
        
        # إنشاء هيكل XML الأساسي لملف Tableau
        workbook = ET.Element('workbook')
        workbook.set('version', '2021.3')
        
        # معلومات المشروع
        repository = ET.SubElement(workbook, 'repository-location')
        repository.set('id', 'local')
        
        # البيانات المصدر
        datasources = ET.SubElement(workbook, 'datasources')
        datasource = ET.SubElement(datasources, 'datasource')
        datasource.set('name', f'{title}_data')
        datasource.set('inline', 'true')
        
        # إنشاء الأعمدة
        connection = ET.SubElement(datasource, 'connection')
        connection.set('class', 'excel')
        
        columns = ET.SubElement(datasource, 'columns')
        for col in data.columns:
            column = ET.SubElement(columns, 'column')
            column.set('name', str(col))
            column.set('datatype', self._map_dtype_to_tableau(str(data[col].dtype)))
        
        # البيانات
        rows = ET.SubElement(datasource, 'rows')
        for _, row in data.iterrows():
            row_elem = ET.SubElement(rows, 'row')
            for value in row:
                cell = ET.SubElement(row_elem, 'cell')
                cell.text = str(value) if pd.notna(value) else ''
        
        # حفظ الملف
        tree = ET.ElementTree(workbook)
        tree.write(output_path, encoding='utf-8', xml_declaration=True)
        
        print(f"✅ Tableau Workbook created: {output_path}")
        return output_path
    
    def create_tableau_data_source(self, data: pd.DataFrame, title: str, output_path: str):
        """إنشاء ملف Tableau Data Source (.tds)"""
        print(f"🛠️ Creating Tableau Data Source: {title}")
        
        tds_structure = {
            "datasource": {
                "name": title,
                "version": "2021.3",
                "connection": {
                    "class": "excel",
                    "dbname": f"{title}.xlsx",
                    "schema": "public"
                },
                "columns": [],
                "metadata-records": []
            }
        }
        
        # إضافة الأعمدة
        for col in data.columns:
            column_info = {
                "name": str(col),
                "datatype": self._map_dtype_to_tableau(str(data[col].dtype)),
                "hidden": "false",
                "caption": str(col)
            }
            tds_structure["datasource"]["columns"].append(column_info)
        
        # حفظ كملف JSON (مؤقت - Tableau يستخدم XML خاص)
        json_path = output_path.replace('.tds', '_structure.json')
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(tds_structure, f, indent=2, ensure_ascii=False)
        
        print(f"⚠️ Tableau TDS structure saved (JSON): {json_path}")
        print(f"📝 Note: Real .tds files require Tableau Desktop installed")
        return json_path
    
    def export_to_hyper(self, data: pd.DataFrame, table_name: str, output_path: str):
        """تصدير البيانات إلى Tableau Hyper format"""
        print(f"🛠️ Exporting to Hyper format: {table_name}")
        
        try:
            # محاولة استيراد tableauhyperapi إذا كان مثبتاً
            import tableauhyperapi as hyper
            from tableauhyperapi import HyperProcess, Connection, TableDefinition, SqlType
            
            # إنشاء ملف .hyper
            with HyperProcess(telemetry=hyper.Telemetry.SEND_USAGE_DATA_TO_TABLEAU) as hyperprocess:
                with Connection(
                    endpoint=hyperprocess.endpoint,
                    database=output_path,
                    create_mode=hyper.CreateMode.CREATE_AND_REPLACE
                ) as connection:
                    
                    # تعريف الجدول
                    columns = []
                    for col_name, dtype in data.dtypes.items():
                        sql_type = self._map_dtype_to_hyper(str(dtype))
                        columns.append(TableDefinition.Column(col_name, sql_type))
                    
                    table_def = TableDefinition(
                        table_name=table_name,
                        columns=columns
                    )
                    
                    # إنشاء الجدول
                    connection.catalog.create_table(table_def)
                    
                    # إدراج البيانات
                    with connection.open_inserter(table_def) as inserter:
                        for _, row in data.iterrows():
                            inserter.add_row(row.tolist())
                    
                    print(f"✅ Hyper file created: {output_path}")
                    return output_path
                    
        except ImportError:
            print("📦 Install Tableau Hyper API: pip install tableauhyperapi")
            print("🔗 Download from: https://help.tableau.com/current/api/hyper_api/en-us/index.html")
            
            # بديل: حفظ كـ CSV يمكن Tableau قراءته
            csv_path = output_path.replace('.hyper', '_for_tableau.csv')
            data.to_csv(csv_path, index=False, encoding='utf-8')
            print(f"✅ Data exported for Tableau (CSV): {csv_path}")
            return csv_path
    
    def _map_dtype_to_tableau(self, pandas_dtype: str) -> str:
        """تحويل أنواع بيانات pandas إلى Tableau"""
        dtype_map = {
            'int64': 'integer',
            'int32': 'integer',
            'float64': 'real',
            'float32': 'real',
            'object': 'string',
            'bool': 'boolean',
            'datetime64[ns]': 'datetime',
            'category': 'string'
        }
        return dtype_map.get(pandas_dtype, 'string')
    
    def _map_dtype_to_hyper(self, pandas_dtype: str):
        """تحويل أنواع بيانات pandas إلى Hyper SQL types"""
        try:
            from tableauhyperapi import SqlType
            
            dtype_map = {
                'int64': SqlType.big_int(),
                'int32': SqlType.int(),
                'float64': SqlType.double(),
                'float32': SqlType.double(),
                'object': SqlType.text(),
                'bool': SqlType.bool(),
                'datetime64[ns]': SqlType.timestamp(),
                'category': SqlType.text()
            }
            return dtype_map.get(pandas_dtype, SqlType.text())
        except ImportError:
            return "TEXT"
    
    def generate_dashboard_xml(self, data_source: str, charts: List[Dict]) -> str:
        """توليد XML لـ Dashboard"""
        dashboard = ET.Element('dashboard')
        dashboard.set('name', 'MARKO_Auto_Dashboard')
        
        # إضافة مصدر البيانات
        datasource_elem = ET.SubElement(dashboard, 'datasource')
        datasource_elem.set('name', data_source)
        
        # إضافة المخططات
        for i, chart in enumerate(charts):
            worksheet = ET.SubElement(dashboard, 'worksheet')
            worksheet.set('name', f'Chart_{i+1}')
            
            # نوع المخطط
            chart_type = ET.SubElement(worksheet, 'chart-type')
            chart_type.text = chart.get('type', 'bar')
            
            # الأبعاد والمقاييس
            if 'dimensions' in chart:
                dims = ET.SubElement(worksheet, 'dimensions')
                for dim in chart['dimensions']:
                    dim_elem = ET.SubElement(dims, 'dimension')
                    dim_elem.text = dim
            
            if 'measures' in chart:
                measures = ET.SubElement(worksheet, 'measures')
                for measure in chart['measures']:
                    measure_elem = ET.SubElement(measures, 'measure')
                    measure_elem.text = measure
        
        return ET.tostring(dashboard, encoding='unicode')
    
    def create_complete_package(self, data: pd.DataFrame, project_name: str, output_dir: str):
        """إنشاء حزمة Tableau كاملة"""
        os.makedirs(output_dir, exist_ok=True)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        package_info = {
            "project": project_name,
            "created": datetime.now().isoformat(),
            "files": [],
            "instructions": "Open in Tableau Desktop"
        }
        
        # 1. إنشاء ملف بيانات
        data_file = os.path.join(output_dir, f'{project_name}_data.csv')
        data.to_csv(data_file, index=False, encoding='utf-8')
        package_info["files"].append({"type": "data", "file": data_file})
        
        # 2. إنشاء Tableau Workbook
        twb_file = os.path.join(output_dir, f'{project_name}_{timestamp}.twb')
        self.create_tableau_workbook(data, project_name, twb_file)
        package_info["files"].append({"type": "workbook", "file": twb_file})
        
        # 3. إنشاء Tableau Data Source
        tds_file = os.path.join(output_dir, f'{project_name}_{timestamp}.tds')
        self.create_tableau_data_source(data, project_name, tds_file)
        package_info["files"].append({"type": "datasource", "file": tds_file})
        
        # 4. محاولة إنشاء ملف Hyper
        hyper_file = os.path.join(output_dir, f'{project_name}_{timestamp}.hyper')
        self.export_to_hyper(data, project_name, hyper_file)
        package_info["files"].append({"type": "hyper", "file": hyper_file})
        
        # 5. حفظ معلومات الحزمة
        info_file = os.path.join(output_dir, f'{project_name}_package.json')
        with open(info_file, 'w', encoding='utf-8') as f:
            json.dump(package_info, f, indent=2, ensure_ascii=False)
        
        print(f"📦 Tableau package created in: {output_dir}")
        print(f"📋 Package info: {info_file}")
        
        return package_info

# اختبار النظام
if __name__ == "__main__":
    print("🧪 Testing Tableau Integration...")
    
    # بيانات تجريبية
    sample_data = pd.DataFrame({
        'Date': pd.date_range('2024-01-01', periods=10, freq='D'),
        'Sales': [1000, 1200, 800, 1500, 1300, 1700, 1400, 1600, 1800, 2000],
        'Profit': [200, 250, 150, 300, 280, 350, 290, 320, 370, 420],
        'Region': ['North', 'South', 'East', 'West', 'North', 'South', 'East', 'West', 'North', 'South'],
        'Product': ['A', 'B', 'A', 'C', 'B', 'C', 'A', 'B', 'C', 'A']
    })
    
    connector = TableauConnector()
    
    # إنشاء حزمة Tableau كاملة
    package = connector.create_complete_package(
        data=sample_data,
        project_name="MARKO_Sales_Analysis",
        output_dir="tableau_exports"
    )
    
    print(f"✅ Tableau Integration test completed!")
    print(f"📁 Files created: {len(package['files'])}")
