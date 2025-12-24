# MARKO Integration System
import os
import sys
import subprocess
from datetime import datetime

class MARKOIntegration:
    def __init__(self):
        self.base_dir = r"C:\MARKO"
        self.modules = {
            "dashboard": "dashboard.py",
            "analyzer": "data_analyzer.py",
            "cleaner": "data_cleaner.py",
            "marketing": "marketing_analyzer.py",
            "ai": "ai_assistant.py",
            "reports": "reports_generator.py",
            "main_app": "app.py"
        }
        
        print("=== MARKO Integration System ===")
        print("System initialized at: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    
    def check_modules(self):
        print("\nChecking system modules...")
        
        all_ok = True
        for module_name, module_file in self.modules.items():
            module_path = os.path.join(self.base_dir, module_file)
            
            if os.path.exists(module_path):
                status = "OK"
            else:
                status = "MISSING"
                all_ok = False
            
            print("  " + module_name + ": " + status)
        
        return all_ok
    
    def run_module(self, module_name, args=""):
        if module_name not in self.modules:
            print("Module not found: " + module_name)
            return False
        
        module_file = self.modules[module_name]
        module_path = os.path.join(self.base_dir, module_file)
        
        if not os.path.exists(module_path):
            print("File not found: " + module_path)
            return False
        
        print("\nRunning " + module_name + "...")
        
        try:
            if module_name == "main_app":
                cmd = ["streamlit", "run", module_path]
            else:
                cmd = ["python", module_path]
            
            if args:
                cmd.append(args)
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                encoding="utf-8"
            )
            
            if result.returncode == 0:
                print(module_name + " completed successfully")
                if result.stdout:
                    print("Output: " + result.stdout[:200])
                return True
            else:
                print(module_name + " failed")
                if result.stderr:
                    print("Error: " + result.stderr[:200])
                return False
                
        except Exception as e:
            print("Error running " + module_name + ": " + str(e))
            return False
    
    def run_full_workflow(self, data_file):
        if not os.path.exists(data_file):
            print("Data file not found: " + data_file)
            return False
        
        print("\nStarting full workflow for: " + os.path.basename(data_file))
        
        steps = [
            ("cleaner", "Cleaning data"),
            ("analyzer", "Analyzing data"),
            ("marketing", "Marketing analysis"),
            ("reports", "Generating reports")
        ]
        
        results = []
        for module_name, step_name in steps:
            print("\nStep: " + step_name)
            
            success = self.run_module(module_name, data_file)
            results.append((step_name, success))
            
            if not success:
                print("Workflow stopped at: " + step_name)
                break
        
        print("\nWorkflow Results:")
        for step_name, success in results:
            status = "OK" if success else "FAILED"
            print("  " + step_name + ": " + status)
        
        return all(success for _, success in results)
    
    def show_menu(self):
        print("""
        ===== MARKO MAIN MENU =====
        
        1. Run Dashboard (Web Interface)
        2. Clean Data File
        3. Analyze Data File
        4. Marketing Analysis
        5. AI Assistant
        6. Generate Reports
        7. Full Workflow
        8. Check System Status
        9. List Data Files
        0. Exit
        
        ===========================
        """)
    
    def list_data_files(self):
        data_dir = r"C:\MARKO\data"
        
        if not os.path.exists(data_dir):
            print("Data directory not found")
            return []
        
        files = []
        for file in os.listdir(data_dir):
            if file.endswith((".csv", ".xlsx", ".xls")):
                file_path = os.path.join(data_dir, file)
                size_kb = os.path.getsize(file_path) / 1024
                files.append({
                    "name": file,
                    "path": file_path,
                    "size": str(round(size_kb, 1)) + " KB"
                })
        
        print("\nData Files (" + str(len(files)) + "):")
        for i, file_info in enumerate(files, 1):
            print("  " + str(i) + ". " + file_info["name"] + " (" + file_info["size"] + ")")
        
        return files
    
    def interactive_menu(self):
        print("Welcome to MARKO Integration System")
        
        while True:
            self.show_menu()
            
            try:
                choice = input("\nSelect option (0-9): ").strip()
                
                if choice == "0":
                    print("Goodbye!")
                    break
                
                elif choice == "1":
                    print("Starting Dashboard...")
                    self.run_module("main_app")
                
                elif choice == "2":
                    files = self.list_data_files()
                    if files:
                        file_choice = input("Select file number: ")
                        try:
                            idx = int(file_choice) - 1
                            if 0 <= idx < len(files):
                                self.run_module("cleaner", files[idx]["path"])
                            else:
                                print("Invalid file number")
                        except:
                            print("Invalid input")
                    else:
                        print("No data files found")
                
                elif choice == "3":
                    files = self.list_data_files()
                    if files:
                        file_choice = input("Select file number: ")
                        try:
                            idx = int(file_choice) - 1
                            if 0 <= idx < len(files):
                                self.run_module("analyzer", files[idx]["path"])
                            else:
                                print("Invalid file number")
                        except:
                            print("Invalid input")
                    else:
                        print("No data files found")
                
                elif choice == "4":
                    files = self.list_data_files()
                    if files:
                        file_choice = input("Select file number: ")
                        try:
                            idx = int(file_choice) - 1
                            if 0 <= idx < len(files):
                                self.run_module("marketing", files[idx]["path"])
                            else:
                                print("Invalid file number")
                        except:
                            print("Invalid input")
                    else:
                        print("No data files found")
                
                elif choice == "5":
                    print("Starting AI Assistant...")
                    self.run_module("ai")
                
                elif choice == "6":
                    files = self.list_data_files()
                    if files:
                        file_choice = input("Select file number: ")
                        try:
                            idx = int(file_choice) - 1
                            if 0 <= idx < len(files):
                                self.run_module("reports", files[idx]["path"])
                            else:
                                print("Invalid file number")
                        except:
                            print("Invalid input")
                    else:
                        print("No data files found")
                
                elif choice == "7":
                    files = self.list_data_files()
                    if files:
                        file_choice = input("Select file number: ")
                        try:
                            idx = int(file_choice) - 1
                            if 0 <= idx < len(files):
                                self.run_full_workflow(files[idx]["path"])
                            else:
                                print("Invalid file number")
                        except:
                            print("Invalid input")
                    else:
                        print("No data files found")
                
                elif choice == "8":
                    self.check_modules()
                
                elif choice == "9":
                    self.list_data_files()
                
                else:
                    print("Invalid choice")
            
            except KeyboardInterrupt:
                print("\n\nExiting...")
                break
            except Exception as e:
                print("Error: " + str(e))

def main():
    system = MARKOIntegration()
    
    if not system.check_modules():
        print("Some modules are missing. System may not work correctly.")
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "dashboard":
            system.run_module("main_app")
        elif command == "clean" and len(sys.argv) > 2:
            system.run_module("cleaner", sys.argv[2])
        elif command == "analyze" and len(sys.argv) > 2:
            system.run_module("analyzer", sys.argv[2])
        elif command == "workflow" and len(sys.argv) > 2:
            system.run_full_workflow(sys.argv[2])
        elif command == "menu":
            system.interactive_menu()
        else:
            print("Usage:")
            print("  python integration.py dashboard")
            print("  python integration.py clean [file_path]")
            print("  python integration.py analyze [file_path]")
            print("  python integration.py workflow [file_path]")
            print("  python integration.py menu")
    else:
        system.interactive_menu()

if __name__ == "__main__":
    main()

# ===== BI Tools Functions =====
def run_bi_tools(data):
    """تشغيل جميع أدوات BI على البيانات"""
    try:
        print("🚀 Starting BI Tools Analysis...")
        
        # استيراد bi_tools
        try:
            from bi_tools import get_bi_manager
        except ImportError:
            print("❌ bi_tools module not found")
            return {"status": "error", "message": "BI tools module not available"}
        
        # الحصول على مدير BI
        bi_manager = get_bi_manager()
        
        if not bi_manager:
            return {"status": "error", "message": "Failed to create BI Manager"}
        
        # عرض حالة الأدوات
        status = bi_manager.get_status()
        print("\n📊 BI Tools Status:")
        for tool, available in status.items():
            if tool != "Tools Directory":
                symbol = "✅" if available else "❌"
                print(f"   {symbol} {tool}")
        
        # إنشاء تقرير شامل
        print("\n📋 Generating comprehensive report...")
        report_result = bi_manager.generate_bi_report(data)
        
        if report_result["status"] == "success":
            print(f"✅ BI Report: {report_result['report_file']}")
            
            # تصدير إلى جميع الأدوات المتاحة
            print("\n📤 Exporting to all available tools...")
            export_results = bi_manager.export_to_all(data)
            
            print("\n🎯 Export Results:")
            for tool, result in export_results.items():
                status = result.get("status", "unknown")
                symbol = "✅" if status == "success" else "⚠️"
                print(f"   {symbol} {tool}: {status}")
            
            return {
                "status": "success",
                "report": report_result,
                "exports": export_results
            }
        else:
            return {"status": "error", "message": "Failed to generate BI report"}
            
    except Exception as e:
        return {"status": "error", "message": str(e)}

def run_powerbi_export(data, filename="marko_data"):
    """تصدير إلى Power BI"""
    try:
        from bi_tools import get_bi_manager
        
        bi_manager = get_bi_manager()
        if not bi_manager:
            return {"status": "error", "message": "BI Manager not available"}
        
        result = bi_manager.export_to_powerbi(data, filename)
        
        if result["status"] == "success":
            print(f"✅ Power BI Export completed!")
            print(f"📁 File: {result.get('file', 'N/A')}")
        else:
            print(f"❌ Power BI Export failed: {result.get('message', 'Unknown error')}")
        
        return result
        
    except Exception as e:
        return {"status": "error", "message": str(e)}

def run_tableau_export(data, filename="marko_data"):
    """تصدير إلى Tableau"""
    try:
        from bi_tools import get_bi_manager
        
        bi_manager = get_bi_manager()
        if not bi_manager:
            return {"status": "error", "message": "BI Manager not available"}
        
        result = bi_manager.export_to_tableau(data, filename)
        
        if result["status"] == "success":
            print(f"✅ Tableau Export completed!")
            print(f"📁 Files: {result.get('files', {})}")
        else:
            print(f"❌ Tableau Export failed: {result.get('message', 'Unknown error')}")
        
        return result
        
    except Exception as e:
        return {"status": "error", "message": str(e)}

def run_sql_analysis(data, filename="marko_data"):
    """تصدير إلى SQL"""
    try:
        from bi_tools import get_bi_manager
        
        bi_manager = get_bi_manager()
        if not bi_manager:
            return {"status": "error", "message": "BI Manager not available"}
        
        result = bi_manager.export_to_sql(data, filename)
        
        if result["status"] == "success":
            print(f"✅ SQL Export completed!")
            print(f"📊 Table: {result.get('table', 'N/A')}")
        else:
            print(f"❌ SQL Export failed: {result.get('message', 'Unknown error')}")
        
        return result
        
    except Exception as e:
        return {"status": "error", "message": str(e)}

def run_r_analysis(data, analysis_type="basic"):
    """تشغيل تحليل R"""
    try:
        from bi_tools import get_bi_manager
        
        bi_manager = get_bi_manager()
        if not bi_manager:
            return {"status": "error", "message": "BI Manager not available"}
        
        result = bi_manager.run_r_analysis(data, analysis_type)
        
        if result["status"] == "success":
            print(f"✅ R Analysis completed!")
            print(f"📁 Output files: {result.get('output_files', [])}")
        else:
            print(f"❌ R Analysis failed: {result.get('message', 'Unknown error')}")
        
        return result
        
    except Exception as e:
        return {"status": "error", "message": str(e)}

def run_advanced_analytics(data, analysis_type="comprehensive"):
    """تشغيل التحليل المتقدم"""
    try:
        from advanced_analytics import analyze_data
        
        result = analyze_data(data, analysis_type)
        
        if result["status"] == "success":
            print(f"✅ Advanced Analytics completed!")
            print(f"📊 Report: {result.get('report_file', 'N/A')}")
        else:
            print(f"❌ Advanced Analytics failed: {result.get('message', 'Unknown error')}")
        
        return result
        
    except Exception as e:
        return {"status": "error", "message": str(e)}

def run_predictive_models(data, target_column=None, model_type="basic"):
    """تشغيل النماذج التنبؤية"""
    try:
        from predictive_models import create_model
        
        result = create_model(data, target_column, model_type)
        
        if result["status"] == "success":
            print(f"✅ Predictive Model created!")
            print(f"📊 Model Type: {result.get('model_type', 'N/A')}")
            print(f"📁 Report: {result.get('report_file', 'N/A')}")
        else:
            print(f"❌ Predictive Model failed: {result.get('message', 'Unknown error')}")
        
        return result
        
    except Exception as e:
        return {"status": "error", "message": str(e)}