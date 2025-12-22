# 📈 Tableau Integration for MARKO - تكامل مع Tableau
import os
import json
import pandas as pd
import subprocess
from datetime import datetime
import xml.etree.ElementTree as ET
import tempfile

class TableauIntegration:
    """نظام تكامل مع Tableau لإنشاء Dashboards"""
    
    def __init__(self):
        self.tableau_installed = self.check_tableau_installation()
        self.tableau_path = "tableau"
        
        # إنشاء مجلدات Tableau
        os.makedirs(os.path.join(self.tableau_path, "dashboards"), exist_ok=True)
        os.makedirs(os.path.join(self.tableau_path, "data_sources"), exist_ok=True)
        os.makedirs(os.path.join(self.tableau_path, "extracts"), exist_ok=True)
        os.makedirs(os.path.join(self.tableau_path, "templates"), exist_ok=True)
        
        # إنشاء قوالب Tableau أساسية
        self.create_tableau_templates()
        
        print(f"🤖 Tableau Integration initialized: {'✅ Ready' if self.tableau_installed else '⚠️ Tableau Desktop not found'}")
    
    def check_tableau_installation(self):
        """التحقق من تثبيت Tableau"""
        # التحقق من Tableau Desktop (Windows المسارات الشائعة)
        tableau_paths = [
            "C:\\Program Files\\Tableau\\Tableau 2024.1\\bin\\tableau.exe",
            "C:\\Program Files\\Tableau\\Tableau 2023.3\\bin\\tableau.exe",
            "C:\\Program Files\\Tableau\\Tableau 2023.2\\bin\\tableau.exe",
            "C:\\Program Files\\Tableau\\Tableau 2023.1\\bin\\tableau.exe",
            "C:\\Program Files\\Tableau\\Tableau 2022.4\\bin\\tableau.exe"
        ]
        
        for path in tableau_paths:
            if os.path.exists(path):
                print(f"✅ Found Tableau Desktop at: {path}")
                self.tableau_exe_path = path
                return True
        
        print("⚠️ Tableau Desktop not found. Will create TDS/TWB files only.")
        print("📥 Download Tableau Desktop from: https://www.tableau.com/products/desktop")
        return False
    
    def create_tableau_templates(self):
        """إنشاء قوالب Tableau أساسية"""
        
        # 1. قالب Dashboard أساسي
        dashboard_template = '''<?xml version='1.0' encoding='utf-8' ?>
<workbook source-platform='win' version='2024.1' xmlns:user='http://www.tableausoftware.com/xml/user'>
  <preferences>
    <preference name='ui.panes.sized.warning.suppress' value='true' />
  </preferences>
  
  <datasources>
    <datasource name='Data Source' inline='true'>
      <connection class='excel' dbname='{{DATA_FILE}}' />
      <metadata-records>
        <metadata-record class='column'>
          <remote-name>Column1</remote-name>
          <remote-type>1</remote-type>
          <local-name>[Column1]</local-name>
          <local-type>integer</local-type>
        </metadata-record>
      </metadata-records>
    </datasource>
  </datasources>
  
  <windows>
    <window class='main' name='Main'>
      <sheets>
        <sheet class='worksheet' name='Sheet 1'>
          <datasources>
            <datasource name='Data Source' />
          </datasources>
        </sheet>
        <sheet class='dashboard' name='Dashboard 1'>
          <size>
            <width>1000</width>
            <height>800</height>
          </size>
        </sheet>
      </sheets>
    </window>
  </windows>
</workbook>'''
        
        with open(os.path.join(self.tableau_path, "templates", "basic_dashboard.twb"), "w", encoding="utf-8") as f:
            f.write(dashboard_template)
        
        # 2. قالب Data Source (TDS)
        tds_template = '''<?xml version='1.0' encoding='utf-8' ?>
<datasource format='tds' version='2024.1'>
  <connection class='excel' dbname='{{DATA_FILE}}'>
    <relation name='Sheet1' table='[Sheet1$]' type='table' />
  </connection>
  
  <metadata-records>
    <metadata-record class='column'>
      <remote-name>Column1</remote-name>
      <remote-type>1</remote-type>
      <local-name>[Column1]</local-name>
      <local-type>integer</local-type>
    </metadata-record>
  </metadata-records>
</datasource>'''
        
        with open(os.path.join(self.tableau_path, "templates", "excel_data_source.tds"), "w", encoding="utf-8") as f:
            f.write(tds_template)
        
        print("✅ Created Tableau templates")
    
    def create_data_source(self, data_file, output_tds=None):
        """إنشاء ملف Tableau Data Source (TDS)"""
        if output_tds is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_tds = os.path.join(self.tableau_path, "data_sources", f"datasource_{timestamp}.tds")
        
        # قراءة الملف لتحديد الأعمدة
        try:
            if data_file.endswith('.csv'):
                df = pd.read_csv(data_file)
            elif data_file.endswith(('.xlsx', '.xls')):
                df = pd.read_excel(data_file)
            else:
                return {'status': 'error', 'message': 'Unsupported file format'}
            
            # إنشاء XML لـ TDS
            root = ET.Element("datasource", format="tds", version="2024.1")
            
            # Connection
            conn = ET.SubElement(root, "connection", 
                                class="excel" if data_file.endswith(('.xlsx', '.xls')) else "textscan",
                                dbname=data_file)
            
            relation = ET.SubElement(conn, "relation", 
                                   name="Data",
                                   table="[Data$]" if data_file.endswith(('.xlsx', '.xls')) else "[Data#csv]",
                                   type="table")
            
            # Metadata records للأعمدة
            metadata = ET.SubElement(root, "metadata-records")
            
            for i, col in enumerate(df.columns):
                col_type = self._get_tableau_type(df[col].dtype)
                
                metadata_record = ET.SubElement(metadata, "metadata-record", class="column")
                ET.SubElement(metadata_record, "remote-name").text = str(col)
                ET.SubElement(metadata_record, "remote-type").text = str(col_type)
                ET.SubElement(metadata_record, "local-name").text = f"[{col}]"
                ET.SubElement(metadata_record, "local-type").text = self._get_tableau_type_name(col_type)
            
            # حفظ الملف
            tree = ET.ElementTree(root)
            tree.write(output_tds, encoding="utf-8", xml_declaration=True)
            
            print(f"✅ Created Tableau Data Source: {output_tds}")
            return {
                'status': 'success',
                'tds_file': output_tds,
                'columns': list(df.columns),
                'rows': len(df)
            }
            
        except Exception as e:
            print(f"❌ Error creating TDS: {e}")
            return {'status': 'error', 'message': str(e)}
    
    def _get_tableau_type(self, pandas_type):
        """تحويل نوع بيانات pandas إلى Tableau"""
        if pd.api.types.is_numeric_dtype(pandas_type):
            return 1  # integer
        elif pd.api.types.is_string_dtype(pandas_type):
            return 2  # string
        elif pd.api.types.is_datetime64_any_dtype(pandas_type):
            return 3  # datetime
        elif pd.api.types.is_bool_dtype(pandas_type):
            return 4  # boolean
        else:
            return 2  # default to string
    
    def _get_tableau_type_name(self, tableau_type):
        """الحصول على اسم نوع Tableau"""
        type_map = {
            1: "integer",
            2: "string",
            3: "datetime",
            4: "boolean",
            5: "real"
        }
        return type_map.get(tableau_type, "string")
    
    def create_dashboard(self, data_file, dashboard_name=None, template_file=None):
        """إنشاء Tableau Dashboard"""
        if dashboard_name is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            dashboard_name = f"dashboard_{timestamp}"
        
        if template_file is None:
            template_file = os.path.join(self.tableau_path, "templates", "basic_dashboard.twb")
        
        output_twb = os.path.join(self.tableau_path, "dashboards", f"{dashboard_name}.twb")
        
        try:
            # قراءة القالب
            with open(template_file, 'r', encoding='utf-8') as f:
                template_content = f.read()
            
            # استبدال المتغيرات في القالب
            template_content = template_content.replace("{{DATA_FILE}}", data_file)
            template_content = template_content.replace("{{DASHBOARD_NAME}}", dashboard_name)
            
            # حفظ Dashboard الجديد
            with open(output_twb, 'w', encoding='utf-8') as f:
                f.write(template_content)
            
            # إنشاء Data Source
            tds_file = output_twb.replace('.twb', '.tds')
            self.create_data_source(data_file, tds_file)
            
            print(f"✅ Created Tableau Dashboard: {output_twb}")
            return {
                'status': 'success',
                'twb_file': output_twb,
                'tds_file': tds_file,
                'dashboard_name': dashboard_name
            }
            
        except Exception as e:
            print(f"❌ Error creating dashboard: {e}")
            return {'status': 'error', 'message': str(e)}
    
    def create_extract(self, data_file, extract_name=None):
        """إنشاء Tableau Data Extract (TDE)"""
        if extract_name is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            extract_name = f"extract_{timestamp}"
        
        output_tde = os.path.join(self.tableau_path, "extracts", f"{extract_name}.tde")
        
        try:
            # قراءة البيانات
            if data_file.endswith('.csv'):
                df = pd.read_csv(data_file)
            elif data_file.endswith(('.xlsx', '.xls')):
                df = pd.read_excel(data_file)
            
            # حفظ كـ CSV مؤقت لـ Tableau
            temp_csv = tempfile.NamedTemporaryFile(delete=False, suffix='.csv')
            df.to_csv(temp_csv.name, index=False, encoding='utf-8')
            
            # محاولة إنشاء TDE باستخدام tableauSDK إذا كان مثبتاً
            try:
                import tableausdk.Extract as tde
                
                # إنشاء ملف TDE
                extract = tde.Extract(output_tde)
                table_def = tde.TableDefinition()
                
                # تعريف الأعمدة
                for col in df.columns:
                    col_type = self._get_tableau_type(df[col].dtype)
                    if col_type == 1:  # integer
                        table_def.addColumn(col, tde.Type.INTEGER)
                    elif col_type == 5:  # real
                        table_def.addColumn(col, tde.Type.DOUBLE)
                    elif col_type == 2:  # string
                        table_def.addColumn(col, tde.Type.CHAR_STRING)
                    elif col_type == 3:  # datetime
                        table_def.addColumn(col, tde.Type.DATETIME)
                    elif col_type == 4:  # boolean
                        table_def.addColumn(col, tde.Type.BOOLEAN)
                    else:
                        table_def.addColumn(col, tde.Type.CHAR_STRING)
                
                # إنشاء الجدول وإضافة البيانات
                table = extract.addTable("Extract", table_def)
                new_row = tde.Row(table_def)
                
                for _, row in df.iterrows():
                    for i, col in enumerate(df.columns):
                        value = row[col]
                        if pd.isna(value):
                            new_row.setNull(i)
                        else:
                            col_type = self._get_tableau_type(df[col].dtype)
                            if col_type == 1:  # integer
                                new_row.setInteger(i, int(value))
                            elif col_type == 5:  # real
                                new_row.setDouble(i, float(value))
                            elif col_type == 2:  # string
                                new_row.setCharString(i, str(value))
                            elif col_type == 3:  # datetime
                                if isinstance(value, pd.Timestamp):
                                    new_row.setDateTime(i, value.year, value.month, value.day,
                                                      value.hour, value.minute, value.second, 0)
                            elif col_type == 4:  # boolean
                                new_row.setBoolean(i, bool(value))
                    
                    table.insert(new_row)
                
                extract.close()
                print(f"✅ Created Tableau Data Extract: {output_tde}")
                
            except ImportError:
                # إذا لم يكن tableauSDK مثبتاً، ننشئ Hyper extract باستخدام pantab
                try:
                    import pantab
                    pantab.frame_to_hyper(df, output_tde.replace('.tde', '.hyper'), table="Extract")
                    output_tde = output_tde.replace('.tde', '.hyper')
                    print(f"✅ Created Hyper Extract: {output_tde}")
                except ImportError:
                    # البديل: حفظ كـ CSV
                    df.to_csv(output_tde.replace('.tde', '.csv'), index=False, encoding='utf-8')
                    output_tde = output_tde.replace('.tde', '.csv')
                    print(f"⚠️ Created CSV instead of TDE: {output_tde}")
            
            # تنظيف الملف المؤقت
            os.unlink(temp_csv.name)
            
            return {
                'status': 'success',
                'extract_file': output_tde,
                'rows': len(df),
                'columns': len(df.columns)
            }
            
        except Exception as e:
            print(f"❌ Error creating extract: {e}")
            return {'status': 'error', 'message': str(e)}
    
    def open_in_tableau(self, file_path):
        """فتح ملف في Tableau Desktop"""
        if not self.tableau_installed:
            print("❌ Tableau Desktop not installed")
            return False
        
        try:
            subprocess.run([self.tableau_exe_path, file_path], shell=True)
            print(f"✅ Opened in Tableau: {file_path}")
            return True
        except Exception as e:
            print(f"❌ Error opening in Tableau: {e}")
            return False
    
    def generate_dashboard_from_template(self, data_file, template_type="sales"):
        """إنشاء Dashboard من قالب معين"""
        templates = {
            "sales": {
                "name": "Sales Analysis Dashboard",
                "charts": ["Sales Trend", "Top Products", "Regional Performance"],
                "filters": ["Date Range", "Product Category", "Region"]
            },
            "financial": {
                "name": "Financial Dashboard", 
                "charts": ["Income Statement", "Balance Sheet", "Cash Flow"],
                "filters": ["Period", "Department", "Account Type"]
            },
            "marketing": {
                "name": "Marketing Dashboard",
                "charts": ["Campaign Performance", "Conversion Funnel", "ROI Analysis"],
                "filters": ["Campaign", "Channel", "Time Period"]
            }
        }
        
        if template_type not in templates:
            print(f"❌ Unknown template type: {template_type}")
            return None
        
        template = templates[template_type]
        
        # إنشاء Dashboard مع القالب المناسب
        result = self.create_dashboard(
            data_file=data_file,
            dashboard_name=f"{template_type}_{datetime.now().strftime('%Y%m%d')}",
            template_file=os.path.join(self.tableau_path, "templates", "basic_dashboard.twb")
        )
        
        if result['status'] == 'success':
            # إضافة metadata للقالب
            result['template_info'] = template
            result['generated_at'] = datetime.now().isoformat()
            
            # حفظ معلومات القالب
            info_file = result['twb_file'].replace('.twb', '_info.json')
            with open(info_file, 'w', encoding='utf-8') as f:
                json.dump(template, f, indent=2, ensure_ascii=False)
        
        return result

# اختبار النظام
if __name__ == "__main__":
    print("🧪 Testing Tableau Integration...")
    
    tableau = TableauIntegration()
    
    # اختبار مع ملف تجريبي إذا كان موجوداً
    test_file = "employees.csv"
    if os.path.exists(test_file):
        print(f"\n📊 Testing with file: {test_file}")
        
        # 1. إنشاء Data Source
        print("\n1. Creating Tableau Data Source...")
        tds_result = tableau.create_data_source(test_file)
        print(f"   Result: {tds_result['status']}")
        
        # 2. إنشاء Dashboard
        print("\n2. Creating Tableau Dashboard...")
        dashboard_result = tableau.create_dashboard(test_file, "Test_Dashboard")
        print(f"   Result: {dashboard_result['status']}")
        
        # 3. إنشاء Extract
        print("\n3. Creating Tableau Extract...")
        extract_result = tableau.create_extract(test_file)
        print(f"   Result: {extract_result['status']}")
        
        print("\n✅ Tableau Integration test completed!")
        print("\n📁 Generated files:")
        print(f"   • Data Source: {tds_result.get('tds_file', 'N/A')}")
        print(f"   • Dashboard: {dashboard_result.get('twb_file', 'N/A')}")
        print(f"   • Extract: {extract_result.get('extract_file', 'N/A')}")
        
    else:
        print(f"⚠️ Test file not found: {test_file}")
        print("📝 Create a test CSV file first")
        
    print("\n🤖 Tableau Integration System Ready!")
    print("Available functions:")
    print("  • create_data_source(data_file, output_tds)")
    print("  • create_dashboard(data_file, dashboard_name, template_file)")
    print("  • create_extract(data_file, extract_name)")
    print("  • open_in_tableau(file_path)")
    print("  • generate_dashboard_from_template(data_file, template_type)")
