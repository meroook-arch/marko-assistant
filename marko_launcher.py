# ============================================
# 🚀 MARKO AUTO-LAUNCHER SYSTEM
# ============================================
# Launch from PowerShell only - No external files

import sys
import os
import subprocess
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

class MarkoLauncher(QMainWindow):
    def __init__(self):
        super().__init__()
        self.systems = {
            "Desktop App": "marko_final_desktop.py",
            "Data Analyzer": "complete_system.py",
            "Dashboard": "dashboard_system.py",
            "AI Assistant": "assistant_terminal.py"
        }
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle("MARKO Launcher - Matrix Control")
        self.setGeometry(100, 50, 700, 500)
        
        # Matrix Theme
        self.setStyleSheet("""
            QMainWindow {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #000000, stop:0.5 #001100, stop:1 #000000);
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
                padding: 15px;
                font-family: 'Courier New';
                font-weight: bold;
                font-size: 14px;
                margin: 5px;
            }
            QPushButton:hover {
                background-color: #004400;
                border: 2px solid #00FF00;
                box-shadow: 0 0 10px #00FF00;
            }
            QListWidget {
                background-color: rgba(0, 20, 0, 0.8);
                color: #00FF00;
                border: 1px solid #00AA00;
                font-family: 'Consolas';
                font-size: 12px;
            }
            QProgressBar {
                border: 2px solid #00AA00;
                border-radius: 5px;
                text-align: center;
                background-color: #001100;
            }
            QProgressBar::chunk {
                background-color: #00AA00;
                border-radius: 3px;
            }
        """)
        
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        
        # Matrix Header
        header = QLabel("╔══════════════════════════════════════════════╗")
        header.setAlignment(Qt.AlignCenter)
        layout.addWidget(header)
        
        title = QLabel("║     ⚡ MARKO AUTO-LAUNCHER SYSTEM     ║")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 22px; font-weight: bold; color: #00FF00; text-shadow: 0 0 5px #00FF00;")
        layout.addWidget(title)
        
        subtitle = QLabel("║     PowerShell Controlled | Matrix Theme     ║")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet("font-size: 14px; color: #00AA00;")
        layout.addWidget(subtitle)
        
        footer = QLabel("╚══════════════════════════════════════════════╝")
        footer.setAlignment(Qt.AlignCenter)
        layout.addWidget(footer)
        
        layout.addSpacing(20)
        
        # System Status
        status_layout = QHBoxLayout()
        
        self.status_indicator = QLabel("●")
        self.status_indicator.setStyleSheet("font-size: 24px; color: #00FF00;")
        status_layout.addWidget(self.status_indicator)
        
        self.status_label = QLabel("🟢 Systems Ready | Python 3.11.0 | PyQt5 Active")
        self.status_label.setStyleSheet("font-size: 12px;")
        status_layout.addWidget(self.status_label)
        
        layout.addLayout(status_layout)
        
        # Launch Buttons Grid
        grid_layout = QGridLayout()
        
        row, col = 0, 0
        for name, file in self.systems.items():
            btn = QPushButton(f"🚀 {name}")
            btn.setMinimumHeight(60)
            btn.clicked.connect(lambda checked, f=file: self.launch_system(f))
            grid_layout.addWidget(btn, row, col)
            
            col += 1
            if col > 1:
                col = 0
                row += 1
        
        layout.addLayout(grid_layout)
        layout.addSpacing(20)
        
        # Progress Bar
        self.progress = QProgressBar()
        self.progress.setRange(0, 100)
        self.progress.setValue(0)
        layout.addWidget(self.progress)
        
        # System Monitor
        monitor_label = QLabel("📊 System Monitor:")
        monitor_label.setStyleSheet("font-weight: bold; margin-top: 10px;")
        layout.addWidget(monitor_label)
        
        self.monitor_text = QTextEdit()
        self.monitor_text.setMaximumHeight(100)
        self.monitor_text.setPlainText(self.get_system_info())
        layout.addWidget(self.monitor_text)
        
        # Update timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_monitor)
        self.timer.start(5000)  # Update every 5 seconds
    
    def launch_system(self, filename):
        filepath = f"C:\\MARKO\\{filename}"
        
        if os.path.exists(filepath):
            self.status_label.setText(f"🚀 Launching {filename}...")
            self.progress.setValue(30)
            
            # Simulate launch process
            for i in range(30, 101, 10):
                QApplication.processEvents()
                QThread.msleep(50)
                self.progress.setValue(i)
            
            # Launch the system
            try:
                subprocess.Popen([sys.executable, filepath])
                self.monitor_text.append(f"✅ Launched: {filename}")
                self.status_label.setText(f"✅ {filename} Running")
            except Exception as e:
                self.monitor_text.append(f"❌ Error: {str(e)}")
            
            self.progress.setValue(0)
        else:
            self.monitor_text.append(f"❌ File not found: {filename}")
    
    def get_system_info(self):
        info = []
        info.append("System Status Report:")
        info.append(f"• Python: {sys.version.split()[0]}")
        info.append(f"• Directory: C:\\MARKO")
        
        # Check for files
        for name, file in self.systems.items():
            status = "✅" if os.path.exists(f"C:\\MARKO\\{file}") else "❌"
            info.append(f"• {name}: {status}")
        
        info.append(f"• Total Systems: {len(self.systems)}")
        return "\n".join(info)
    
    def update_monitor(self):
        self.monitor_text.setPlainText(self.get_system_info())
        
        # Update status indicator
        files_exist = sum(1 for f in self.systems.values() 
                         if os.path.exists(f"C:\\MARKO\\{f}"))
        
        if files_exist == len(self.systems):
            self.status_indicator.setStyleSheet("font-size: 24px; color: #00FF00;")
        elif files_exist > 0:
            self.status_indicator.setStyleSheet("font-size: 24px; color: #FFFF00;")
        else:
            self.status_indicator.setStyleSheet("font-size: 24px; color: #FF0000;")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Matrix style cursor
    app.setOverrideCursor(Qt.BlankCursor)
    
    window = MarkoLauncher()
    window.show()
    
    sys.exit(app.exec_())
