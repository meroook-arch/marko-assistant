import sys
import os
import pandas as pd
from datetime import datetime
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtChart import *

class MarkoFinal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.logo_path = os.path.join(os.path.expanduser("~"), "Desktop", "marko.png")
        self.current_data = None
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle("🚀 MARKO FINAL SYSTEM")
        self.setGeometry(50, 50, 1000, 650)
        
        # Matrix Theme Final
        self.setStyleSheet("""
            QMainWindow {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #000000, stop:0.3 #001000, stop:0.7 #000800, stop:1 #000000);
            }
            QLabel {
                color: #00FF00;
                font-family: 'Courier New';
            }
            QPushButton {
                background-color: #002200;
                color: #00FF00;
                border: 2px solid #00AA00;
                border-radius: 5px;
                padding: 12px;
                font-family: 'Courier New';
                font-weight: bold;
                margin: 5px;
            }
            QPushButton:hover {
                background-color: #004400;
                border: 2px solid #00FF00;
            }
            QTabWidget::pane {
                border: 2px solid #00AA00;
                background-color: #000000;
            }
            QTabBar::tab {
                background-color: #002200;
                color: #00FF00;
                padding: 10px;
                font-family: 'Courier New';
            }
            QTabBar::tab:selected {
                background-color: #004400;
            }
            QTextEdit, QListWidget {
                background-color: #001100;
                color: #00FF00;
                border: 1px solid #00AA00;
                font-family: 'Consolas';
            }
        """)
        
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        
        # Header with Logo
        header = QHBoxLayout()
        
        # Logo
        self.logo_label = QLabel()
        self.logo_label.setFixedSize(80, 80)
        self.load_logo()
        header.addWidget(self.logo_label)
        
        # Title
        title_box = QVBoxLayout()
        title = QLabel("MARKO FINAL SYSTEM")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #00FF00;")
        subtitle = QLabel("Desktop Application | Matrix Theme | PowerShell Controlled")
        subtitle.setStyleSheet("font-size: 12px; color: #00AA00;")
        title_box.addWidget(title)
        title_box.addWidget(subtitle)
        header.addLayout(title_box)
        
        # Status
        self.status_label = QLabel("🟢 ONLINE")
        self.status_label.setStyleSheet("font-weight: bold; color: #00FF00;")
        header.addWidget(self.status_label)
        
        main_layout.addLayout(header)
        main_layout.addWidget(QLabel("─" * 100))
        
        # Main Tabs
        self.tabs = QTabWidget()
        main_layout.addWidget(self.tabs)
        
        # Create Tabs
        self.create_home_tab()
        self.create_data_tab()
        self.create_charts_tab()
        
        # Footer
        footer = QLabel(f"📍 C:\\MARKO | 🐍 Python {sys.version.split()[0]} | 🕒 {datetime.now().strftime('%H:%M:%S')}")
        footer.setAlignment(Qt.AlignCenter)
        footer.setStyleSheet("background-color: #002200; padding: 8px; border-top: 2px solid #00AA00;")
        main_layout.addWidget(footer)
        
        # Update timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)
    
    def load_logo(self):
        if os.path.exists(self.logo_path):
            try:
                pixmap = QPixmap(self.logo_path)
                self.logo_label.setPixmap(pixmap.scaled(70, 70, Qt.KeepAspectRatio))
            except:
                self.set_default_logo()
        else:
            self.set_default_logo()
    
    def set_default_logo(self):
        self.logo_label.setText("M\nA\nR\nK\nO")
        self.logo_label.setAlignment(Qt.AlignCenter)
        self.logo_label.setStyleSheet("""
            font-size: 14px;
            font-weight: bold;
            border: 2px solid #00AA00;
            padding: 10px;
        """)
    
    def create_home_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Welcome
        welcome = QLabel("Welcome to MARKO Final System")
        welcome.setStyleSheet("font-size: 20px; font-weight: bold; margin: 20px;")
        welcome.setAlignment(Qt.AlignCenter)
        layout.addWidget(welcome)
        
        # Features Grid
        grid = QGridLayout()
        
        features = [
            ("📁 File Management", "Upload CSV/Excel/JSON files"),
            ("📊 Data Analysis", "Statistical analysis tools"),
            ("📈 Visualization", "Charts and graphs"),
            ("⚡ Fast Processing", "Optimized for speed"),
            ("🔒 Offline Mode", "No internet required"),
            ("🎨 Matrix Theme", "Black/Green interface")
        ]
        
        row, col = 0, 0
        for title, desc in features:
            frame = QFrame()
            frame.setStyleSheet("border: 1px solid #00AA00; border-radius: 5px; padding: 10px;")
            frame_layout = QVBoxLayout(frame)
            
            title_label = QLabel(title)
            title_label.setStyleSheet("font-weight: bold; color: #00FF00;")
            frame_layout.addWidget(title_label)
            
            desc_label = QLabel(desc)
            desc_label.setStyleSheet("font-size: 11px; color: #00AA00;")
            frame_layout.addWidget(desc_label)
            
            grid.addWidget(frame, row, col)
            col += 1
            if col > 1:
                col = 0
                row += 1
        
        layout.addLayout(grid)
        
        # Quick Actions
        actions = QHBoxLayout()
        
        for text, color in [("📁 Load Data", "#003300"), ("📊 Analyze", "#004400"), 
                           ("📈 Chart", "#005500"), ("⚙️ Settings", "#006600")]:
            btn = QPushButton(text)
            btn.setStyleSheet(f"background-color: {color};")
            btn.clicked.connect(lambda checked, t=text: self.show_message(t))
            actions.addWidget(btn)
        
        layout.addLayout(actions)
        self.tabs.addTab(tab, "🏠 Home")
    
    def create_data_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Upload
        upload_btn = QPushButton("📤 Upload Data File (CSV/XLSX/JSON)")
        upload_btn.clicked.connect(self.upload_file)
        layout.addWidget(upload_btn)
        
        # File List
        self.file_list = QListWidget()
        self.load_files()
        layout.addWidget(QLabel("📁 Files in C:\\MARKO:"))
        layout.addWidget(self.file_list)
        
        # Preview
        self.preview_text = QTextEdit()
        self.preview_text.setMaximumHeight(150)
        layout.addWidget(self.preview_text)
        
        self.tabs.addTab(tab, "💾 Data")
    
    def create_charts_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Chart Area
        chart_label = QLabel("📈 Chart Visualization Area")
        chart_label.setAlignment(Qt.AlignCenter)
        chart_label.setStyleSheet("""
            font-size: 18px;
            color: #00AA00;
            background-color: #001100;
            border: 3px dashed #00AA00;
            padding: 50px;
            margin: 20px;
        """)
        layout.addWidget(chart_label)
        
        # Chart Info
        info = QTextEdit()
        info.setPlainText("""
Chart Features Available:
• Bar Charts for comparisons
• Line Charts for trends
• Pie Charts for proportions
• Scatter Plots for correlations

To use charts:
1. Load data in Data tab
2. Select chart type
3. Generate visualization
        """)
        layout.addWidget(info)
        
        self.tabs.addTab(tab, "📊 Charts")
    
    def load_files(self):
        self.file_list.clear()
        try:
            files = [f for f in os.listdir("C:\\MARKO") if f.endswith(('.csv', '.xlsx', '.json', '.py'))][:10]
            for file in files:
                size = os.path.getsize(f"C:\\MARKO\\{file}")
                self.file_list.addItem(f"📄 {file} ({size:,} bytes)")
        except:
            self.file_list.addItem("No files found")
    
    def upload_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Upload File", "C:\\MARKO", 
            "Data Files (*.csv *.xlsx *.json);;All Files (*.*)"
        )
        
        if file_path:
            self.preview_text.setText(f"✅ Uploaded: {os.path.basename(file_path)}\nSize: {os.path.getsize(file_path):,} bytes")
            self.status_label.setText(f"📁 {os.path.basename(file_path)}")
    
    def show_message(self, text):
        QMessageBox.information(self, "Action", f"{text} clicked")
    
    def update_time(self):
        current_time = datetime.now().strftime("%H:%M:%S")
        footer_text = f"📍 C:\\MARKO | 🐍 Python {sys.version.split()[0]} | 🕒 {current_time}"
        
        # Update footer
        for i in range(self.tabs.count()):
            widget = self.tabs.widget(i)
            if widget:
                footer = widget.findChild(QLabel)
                if footer:
                    footer.setText(footer_text)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setFont(QFont("Courier New", 10))
    window = MarkoFinal()
    window.show()
    sys.exit(app.exec_())
