import sys
import os
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

class MarkoLogoApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.logo_path = "C:\\Users\\%USERNAME%\\Desktop\\marko.png"
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle("MARKO - Logo App")
        self.setGeometry(100, 100, 600, 400)
        
        # Matrix Theme
        self.setStyleSheet("""
            QMainWindow { background: #000; }
            QLabel { color: #0F0; font-family: Courier; }
            QPushButton { 
                background: #003300; 
                color: #0F0; 
                border: 2px solid #0F0;
                padding: 10px;
                margin: 5px;
                font-family: Courier;
            }
            QTextEdit { 
                background: #001100; 
                color: #0F0; 
                border: 1px solid #0AA00;
                font-family: Consolas;
            }
        """)
        
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        
        # Header with Logo
        header = QHBoxLayout()
        
        # Logo from Desktop
        self.logo_label = QLabel()
        self.logo_label.setFixedSize(80, 80)
        self.load_logo()
        header.addWidget(self.logo_label)
        
        # Title
        title = QLabel("🚀 MARKO SYSTEM")
        title.setStyleSheet("font-size: 24px; font-weight: bold;")
        header.addWidget(title)
        
        layout.addLayout(header)
        
        # Separator
        layout.addWidget(QLabel("─" * 50))
        
        # Status
        self.status = QLabel("✅ System Ready")
        layout.addWidget(self.status)
        
        # Buttons
        buttons = ["📁 Upload", "📊 Analyze", "📈 Dashboard", "⚙️ Settings"]
        for btn_text in buttons:
            btn = QPushButton(btn_text)
            btn.clicked.connect(lambda checked, t=btn_text: self.button_click(t))
            layout.addWidget(btn)
        
        # Info
        info = QTextEdit()
        info.setPlainText(f"""MARKO Desktop Application
• Logo: {os.path.basename(self.logo_path) if os.path.exists(self.logo_path) else 'Default'}
• Location: C:\\MARKO
• Status: Active
• Theme: Matrix""")
        layout.addWidget(info)
    
    def load_logo(self):
        """تحميل صورة marko.png من سطح المكتب"""
        # توسيع مسار المستخدم
        expanded_path = os.path.expandvars(self.logo_path)
        
        if os.path.exists(expanded_path):
            pixmap = QPixmap(expanded_path)
            if not pixmap.isNull():
                self.logo_label.setPixmap(pixmap.scaled(70, 70, Qt.KeepAspectRatio))
                self.status.setText(f"✅ Logo: {os.path.basename(expanded_path)}")
                return
        
        # إذا لم توجد الصورة
        self.logo_label.setText("MARKO")
        self.logo_label.setAlignment(Qt.AlignCenter)
        self.logo_label.setStyleSheet("font-size: 16px; font-weight: bold;")
        self.status.setText("⚠️ Using default logo")
    
    def button_click(self, text):
        QMessageBox.information(self, "Action", f"Clicked: {text}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MarkoLogoApp()
    window.show()
    sys.exit(app.exec_())
