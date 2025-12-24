# MARKO Reports Generator
import pandas as pd
import os
from datetime import datetime
import json

class ReportGenerator:
    def __init__(self):
        self.reports_dir = r"C:\MARKO\exports"
        os.makedirs(self.reports_dir, exist_ok=True)
    
    def create_excel_report(self, data_file):
        print("Creating Excel report...")
        
        try:
            if data_file.endswith(".csv"):
                df = pd.read_csv(data_file, encoding="utf-8")
            else:
                df = pd.read_excel(data_file)
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            report_name = "report_excel_{}.xlsx".format(timestamp)
            report_path = os.path.join(self.reports_dir, report_name)
            
            with pd.ExcelWriter(report_path, engine="openpyxl") as writer:
                df.to_excel(writer, sheet_name="Data", index=False)
                
                stats = pd.DataFrame({
                    "Metric": ["Rows", "Columns", "Missing", "Duplicates"],
                    "Value": [
                        len(df),
                        len(df.columns),
                        df.isnull().sum().sum(),
                        df.duplicated().sum()
                    ]
                })
                stats.to_excel(writer, sheet_name="Statistics", index=False)
            
            print("Excel report saved: {}".format(report_path))
            return report_path
            
        except Exception as e:
            print("Error: {}".format(e))
            return None
    
    def create_text_report(self, data_file):
        print("Creating text report...")
        
        try:
            if data_file.endswith(".csv"):
                df = pd.read_csv(data_file, encoding="utf-8")
            else:
                df = pd.read_excel(data_file)
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            report_name = "report_text_{}.txt".format(timestamp)
            report_path = os.path.join(self.reports_dir, report_name)
            
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            with open(report_path, "w", encoding="utf-8") as f:
                f.write("DATA ANALYSIS REPORT\n")
                f.write("File: {}\n".format(os.path.basename(data_file)))
                f.write("Date: {}\n".format(current_time))
                f.write("Rows: {}\n".format(len(df)))
                f.write("Columns: {}\n".format(len(df.columns)))
                f.write("Missing values: {}\n".format(df.isnull().sum().sum()))
                f.write("Duplicates: {}\n".format(df.duplicated().sum()))
            
            print("Text report saved: {}".format(report_path))
            return report_path
            
        except Exception as e:
            print("Error: {}".format(e))
            return None
    
    def create_json_report(self, data_file):
        print("Creating JSON report...")
        
        try:
            if data_file.endswith(".csv"):
                df = pd.read_csv(data_file, encoding="utf-8")
            else:
                df = pd.read_excel(data_file)
            
            report_data = {
                "file": os.path.basename(data_file),
                "timestamp": datetime.now().isoformat(),
                "rows": len(df),
                "columns": len(df.columns),
                "columns_list": list(df.columns),
                "sample_data": df.head(3).to_dict("records")
            }
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            report_name = "report_json_{}.json".format(timestamp)
            report_path = os.path.join(self.reports_dir, report_name)
            
            with open(report_path, "w", encoding="utf-8") as f:
                json.dump(report_data, f, indent=2, ensure_ascii=False)
            
            print("JSON report saved: {}".format(report_path))
            return report_path
            
        except Exception as e:
            print("Error: {}".format(e))
            return None
    
    def create_all_reports(self, data_file):
        print("Creating all reports...")
        
        reports = {}
        
        excel_report = self.create_excel_report(data_file)
        if excel_report:
            reports["excel"] = excel_report
        
        text_report = self.create_text_report(data_file)
        if text_report:
            reports["text"] = text_report
        
        json_report = self.create_json_report(data_file)
        if json_report:
            reports["json"] = json_report
        
        print("Created {} reports".format(len(reports)))
        return reports

def main():
    print("MARKO Reports Generator")
    print("Commands: excel, text, json, all, exit")
    
    generator = ReportGenerator()
    
    while True:
        cmd = input("> ").strip().lower()
        
        if cmd.startswith("excel "):
            file_path = cmd[6:]
            if os.path.exists(file_path):
                generator.create_excel_report(file_path)
            else:
                print("File not found")
        
        elif cmd.startswith("text "):
            file_path = cmd[5:]
            if os.path.exists(file_path):
                generator.create_text_report(file_path)
            else:
                print("File not found")
        
        elif cmd.startswith("json "):
            file_path = cmd[5:]
            if os.path.exists(file_path):
                generator.create_json_report(file_path)
            else:
                print("File not found")
        
        elif cmd.startswith("all "):
            file_path = cmd[4:]
            if os.path.exists(file_path):
                generator.create_all_reports(file_path)
            else:
                print("File not found")
        
        elif cmd == "exit":
            print("Goodbye!")
            break
        
        else:
            print("Unknown command")

if __name__ == "__main__":
    main()
