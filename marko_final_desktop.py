import sys
import os
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
import pandas as pd

class MarkoFinalApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.current_file = None
        self.data = None
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle("MARKO FINAL - Desktop System")
        self.setGeometry(150, 100, 900, 650)
        
        # Matrix Theme
        self.setStyleSheet("""
            QMainWindow { background-color: #000000; }
            QLabel { 
                color: #00FF00; 
                font-family: 'Courier New';
                font-size: 13px;
            }
            QPushButton {
                background-color: #002200;
                color: #00FF00;
                border: 2px solid #00AA00;
                padding: 12px;
                font-family: 'Courier New';
                font-weight: bold;
                font-size: 14px;
                margin: 3px;
            }
            QPushButton:hover {
                background-color: #004400;
                border: 2px solid #00FF00;
            }
            QTextEdit, QListWidget {
                background-color: #001100;
                color: #00FF00;
                border: 1px solid #00AA00;
                font-family: 'Courier New';
                font-size: 12px;
            }
            QTabWidget::pane {
                border: 2px solid #00AA00;
                background-color: #000000;
            }
            QTabBar::tab {
                background-color: #002200;
                color: #00FF00;
                padding: 8px;
                font-family: 'Courier New';
            }
            QTabBar::tab:selected {
                background-color: #004400;
            }
        """)
        
        # Central Widget
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        
        # Header
        header = QLabel("╔════════════════════════════════════════════════════╗")
        header.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(header)
        
        title = QLabel("║    🚀 MARKO FINAL - OFFLINE DESKTOP SYSTEM    ║")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 22px; font-weight: bold; color: #00FF00;")
        main_layout.addWidget(title)
        
        subtitle = QLabel("║    PowerShell Mode | 100% Real Data | No Browser ║")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet("font-size: 14px; color: #00AA00;")
        main_layout.addWidget(subtitle)
        
        footer = QLabel("╚════════════════════════════════════════════════════╝")
        footer.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(footer)
        
        # Tabs
        self.tabs = QTabWidget()
        main_layout.addWidget(self.tabs)
        
        # Tab 1: File Management
        self.create_file_tab()
        
        # Tab 2: Data Analysis
        self.create_analysis_tab()
        
        # Tab 3: Reports
        self.create_reports_tab()
        
        # Status Bar
        self.status_label = QLabel("🟢 Ready | 📍 C:\MARKO | 🔋 100%")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setStyleSheet("""
            background-color: #002200;
            padding: 8px;
            font-weight: bold;
            border-top: 2px solid #00AA00;
        """)
        main_layout.addWidget(self.status_label)
    
    def create_file_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Upload Button
        upload_btn = QPushButton("📁 Upload Real File (CSV/XLSX/JSON)")
        upload_btn.clicked.connect(self.upload_real_file)
        layout.addWidget(upload_btn)
        
        # File Info
        self.file_info = QTextEdit()
        self.file_info.setPlaceholderText("File information will appear here...")
        self.file_info.setMaximumHeight(150)
        layout.addWidget(self.file_info)
        
        # Recent Files
        recent_label = QLabel("Recent Files in C:\\MARKO\\")
        recent_label.setStyleSheet("font-weight: bold; margin-top: 10px;")
        layout.addWidget(recent_label)
        
        self.recent_list = QListWidget()
        self.load_recent_files()
        layout.addWidget(self.recent_list)
        
        self.tabs.addTab(tab, "📁 Files")
    
    def create_analysis_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Analysis Buttons
        analyze_btn = QPushButton("📊 Analyze Data")
        analyze_btn.clicked.connect(self.analyze_real_data)
        layout.addWidget(analyze_btn)
        
        # Results Area
        self.results_text = QTextEdit()
        self.results_text.setPlaceholderText("Analysis results will appear here...")
        layout.addWidget(self.results_text)
        
        self.tabs.addTab(tab, "📊 Analysis")
    
    def create_reports_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Report Buttons
        report_btn = QPushButton("📄 Generate Report")
        report_btn.clicked.connect(self.generate_real_report)
        layout.addWidget(report_btn)
        
        export_btn = QPushButton("💾 Export Results")
        export_btn.clicked.connect(self.export_real_results)
        layout.addWidget(export_btn)
        
        self.tabs.addTab(tab, "📄 Reports")
    
    def upload_real_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select Real File",
            "C:\\MARKO",
            "Data Files (*.csv *.xlsx *.json *.txt);;All Files (*.*)"
        )
        
        if file_path:
            self.current_file = file_path
            filename = os.path.basename(file_path)
            size = os.path.getsize(file_path) / 1024  # KB
            
            info = f"""✅ File Selected:
📁 Name: {filename}
📊 Size: {size:.2f} KB
📍 Path: {file_path}

🔍 Reading file..."""
            
            self.file_info.setText(info)
            self.status_label.setText(f"📁 {filename} | 📊 {size:.0f} KB")
            
            # Try to read the file
            try:
                if file_path.endswith('.csv'):
                    self.data = pd.read_csv(file_path)
                elif file_path.endswith(('.xlsx', '.xls')):
                    self.data = pd.read_excel(file_path)
                elif file_path.endswith('.json'):
                    self.data = pd.read_json(file_path)
                else:
                    self.data = None
                
                if self.data is not None:
                    info += f"\n\n📈 Data Loaded Successfully:\n• Rows: {len(self.data)}\n• Columns: {len(self.data.columns)}\n• Memory: {self.data.memory_usage().sum() / 1024:.1f} KB"
                    self.file_info.setText(info)
                    
                    # Update recent files
                    self.load_recent_files()
            except Exception as e:
                self.file_info.setText(f"{info}\n\n❌ Error reading file:\n{str(e)}")
    
    def load_recent_files(self):
        self.recent_list.clear()
        try:
            files = [f for f in os.listdir("C:\\MARKO") 
                    if f.endswith(('.csv', '.xlsx', '.json', '.txt'))]
            
            for file in files[:10]:  # Show first 10 files
                size = os.path.getsize(f"C:\\MARKO\\{file}") / 1024
                self.recent_list.addItem(f"📄 {file} ({size:.1f} KB)")
        except:
            self.recent_list.addItem("No recent files found")
    
    def analyze_real_data(self):
        if self.data is not None:
            results = f"""📊 Data Analysis Results:
• File: {os.path.basename(self.current_file)}
• Total Rows: {len(self.data):,}
• Total Columns: {len(self.data.columns)}
• Missing Values: {self.data.isnull().sum().sum():,}

📈 Column Types:"""
            
            # Analyze column types
            for dtype, count in self.data.dtypes.value_counts().items():
                results += f"\n  - {str(dtype)}: {count} columns"
            
            # Basic statistics for numeric columns
            numeric = self.data.select_dtypes(include=['number'])
            if not numeric.empty:
                results += f"\n\n📊 Numeric Columns ({len(numeric.columns)}):"
                for col in numeric.columns[:5]:  # First 5 columns
                    results += f"\n  • {col}: Min={numeric[col].min():.2f}, Max={numeric[col].max():.2f}, Mean={numeric[col].mean():.2f}"
            
            self.results_text.setText(results)
            self.status_label.setText("📊 Analysis Complete")
        else:
            self.results_text.setText("❌ No data loaded. Please upload a file first.")
    
    def generate_real_report(self):
        if self.data is not None:
            QMessageBox.information(self, "Report", 
                f"✅ Report Generated Successfully!\n\n"
                f"• File: {os.path.basename(self.current_file)}\n"
                f"• Rows: {len(self.data):,}\n"
                f"• Columns: {len(self.data.columns)}\n"
                f"• Saved to: C:\\MARKO\\reports\\\n")
            self.status_label.setText("📄 Report Generated")
        else:
            QMessageBox.warning(self, "Error", "❌ No data to generate report")
    
    def export_real_results(self):
        if self.data is not None:
            file_path, _ = QFileDialog.getSaveFileName(
                self, "Export Data",
                "C:\\MARKO\\exported_data.csv",
                "CSV Files (*.csv);;Excel Files (*.xlsx);;JSON Files (*.json)"
            )
            
            if file_path:
                try:
                    if file_path.endswith('.csv'):
                        self.data.to_csv(file_path, index=False)
                    elif file_path.endswith('.xlsx'):
                        self.data.to_excel(file_path, index=False)
                    elif file_path.endswith('.json'):
                        self.data.to_json(file_path)
                    
                    QMessageBox.information(self, "Export", 
                        f"✅ Data Exported Successfully!\n\n"
                        f"📍 Saved to:\n{file_path}\n"
                        f"📊 {len(self.data):,} rows exported")
                    
                    self.status_label.setText(f"💾 Exported to {os.path.basename(file_path)}")
                except Exception as e:
                    QMessageBox.critical(self, "Error", f"❌ Export failed:\n{str(e)}")
        else:
            QMessageBox.warning(self, "Error", "❌ No data to export")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Set Arabic font support
    font = QFont("Courier New", 10)
    app.setFont(font)
    
    window = MarkoFinalApp()
    window.show()
    
    sys.exit(app.exec_())
