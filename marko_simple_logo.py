import sys
import os
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

class SimpleMarkoApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.current_logo = None
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle("MARKO - Simple Logo App")
        self.setGeometry(100, 100, 800, 500)
        
        # Matrix Theme
        self.setStyleSheet("""
            QMainWindow { background: #000; }
            QLabel { color: #0F0; font-family: Courier; }
            QPushButton { 
                background: #003300; 
                color: #0F0; 
                border: 2px solid #0F0;
                padding: 10px;
                font-family: Courier;
                margin: 5px;
            }
        """)
        
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        
        # Header with Logo
        header = QHBoxLayout()
        
        # Logo Area
        self.logo_label = QLabel()
        self.logo_label.setFixedSize(80, 80)
        self.logo_label.setStyleSheet("border: 2px solid #0F0; padding: 5px;")
        
        # Load logo
        self.load_logo()
        header.addWidget(self.logo_label)
        
        # Title
        title = QLabel("🚀 MARKO APP")
        title.setStyleSheet("font-size: 24px; font-weight: bold;")
        header.addWidget(title)
        
        layout.addLayout(header)
        
        # Separator
        layout.addWidget(QLabel("─" * 50))
        
        # Buttons
        btn1 = QPushButton("📁 Upload File")
        btn1.clicked.connect(lambda: QMessageBox.information(self, "Info", "Upload file"))
        layout.addWidget(btn1)
        
        btn2 = QPushButton("📊 Analyze Data")
        btn2.clicked.connect(lambda: QMessageBox.information(self, "Info", "Analyze data"))
        layout.addWidget(btn2)
        
        btn3 = QPushButton("🖼️ Change Logo")
        btn3.clicked.connect(self.change_logo)
        layout.addWidget(btn3)
        
        # Status
        self.status_label = QLabel("✅ Ready | Logo: " + 
            (os.path.basename(self.current_logo) if self.current_logo else "Default"))
        layout.addWidget(self.status_label)
    
    def load_logo(self):
        """تحميل صورة من سطح المكتب"""
        desktop = os.path.join(os.path.expanduser("~"), "Desktop")
        
        # البحث عن صور
        for ext in ['.png', '.jpg', '.jpeg', '.ico']:
            for file in os.listdir(desktop):
                if file.lower().endswith(ext):
                    img_path = os.path.join(desktop, file)
                    self.set_logo(img_path)
                    return
        
        # إذا لم توجد صور
        self.logo_label.setText("LOGO")
        self.logo_label.setAlignment(Qt.AlignCenter)
    
    def set_logo(self, img_path):
        """تعيين صورة اللوجو"""
        try:
            pixmap = QPixmap(img_path)
            if not pixmap.isNull():
                self.logo_label.setPixmap(pixmap.scaled(70, 70, Qt.KeepAspectRatio))
                self.current_logo = img_path
                if hasattr(self, 'status_label'):
                    self.status_label.setText(f"✅ Ready | Logo: {os.path.basename(img_path)}")
        except:
            self.logo_label.setText("LOGO")
            self.logo_label.setAlignment(Qt.AlignCenter)
    
    def change_logo(self):
        """تغيير اللوجو"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select Logo",
            os.path.join(os.path.expanduser("~"), "Desktop"),
            "Images (*.png *.jpg *.jpeg *.ico);;All Files (*.*)"
        )
        
        if file_path:
            self.set_logo(file_path)
            QMessageBox.information(self, "Success", f"Logo changed to:\n{os.path.basename(file_path)}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SimpleMarkoApp()
    window.show()
    sys.exit(app.exec_())
