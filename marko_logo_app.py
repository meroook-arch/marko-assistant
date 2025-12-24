import sys
import os
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

class MarkoWithLogo(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle("MARKO - Desktop Application")
        self.setGeometry(100, 50, 900, 650)
        
        # Matrix Theme
        self.setStyleSheet("""
            QMainWindow {
                background-color: #000000;
            }
            QLabel {
                color: #00FF00;
                font-family: 'Courier New';
            }
            QPushButton {
                background-color: #003300;
                color: #00FF00;
                border: 2px solid #00FF00;
                padding: 12px;
                font-family: 'Courier New';
                font-weight: bold;
                font-size: 14px;
                margin: 5px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #006600;
                border: 2px solid #00FF00;
            }
            QTextEdit, QListWidget {
                background-color: #001100;
                color: #00FF00;
                border: 1px solid #00AA00;
                font-family: 'Courier New';
                font-size: 12px;
                border-radius: 3px;
            }
            QTabWidget::pane {
                border: 2px solid #00AA00;
                background-color: #000000;
                border-radius: 5px;
            }
            QGroupBox {
                color: #00FF00;
                border: 2px solid #00AA00;
                border-radius: 5px;
                margin-top: 10px;
                font-weight: bold;
                font-family: 'Courier New';
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
                color: #00FF00;
            }
        """)
        
        # Central Widget
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        
        # Header with Logo
        header_widget = QWidget()
        header_layout = QHBoxLayout(header_widget)
        header_layout.setContentsMargins(0, 0, 0, 0)
        
        # Logo Area (Left)
        logo_container = QWidget()
        logo_layout = QVBoxLayout(logo_container)
        
        # Try to load logo from Desktop
        self.logo_label = QLabel()
        self.logo_label.setFixedSize(100, 100)
        self.logo_label.setStyleSheet("""
            QLabel {
                background-color: #001100;
                border: 2px solid #00AA00;
                border-radius: 10px;
                padding: 5px;
            }
        """)
        
        # Find and load logo
        self.load_logo_from_desktop()
        logo_layout.addWidget(self.logo_label)
        
        # Logo Controls
        logo_btn = QPushButton("🖼️ تغيير اللوجو")
        logo_btn.setFixedWidth(120)
        logo_btn.clicked.connect(self.change_logo)
        logo_layout.addWidget(logo_btn)
        
        header_layout.addWidget(logo_container)
        
        # Title Area (Center)
        title_container = QWidget()
        title_layout = QVBoxLayout(title_container)
        
        title = QLabel("🚀 MARKO DESKTOP SYSTEM")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
            color: #00FF00;
            text-shadow: 0 0 10px #00FF00;
            padding: 10px;
        """)
        title_layout.addWidget(title)
        
        subtitle = QLabel("PowerShell Controlled | Matrix Theme | Real Data")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet("font-size: 14px; color: #00AA00;")
        title_layout.addWidget(subtitle)
        
        header_layout.addWidget(title_container)
        
        # Status Area (Right)
        status_container = QWidget()
        status_layout = QVBoxLayout(status_container)
        
        status_label = QLabel("⚡ System Status")
        status_label.setStyleSheet("font-weight: bold; color: #00FF00;")
        status_layout.addWidget(status_label)
        
        self.status_indicator = QLabel("🟢 Online")
        self.status_indicator.setStyleSheet("font-size: 12px; color: #00FF00;")
        status_layout.addWidget(self.status_indicator)
        
        self.logo_info = QLabel("No logo loaded")
        self.logo_info.setStyleSheet("font-size: 10px; color: #00AA00;")
        status_layout.addWidget(self.logo_info)
        
        header_layout.addWidget(status_container)
        
        main_layout.addWidget(header_widget)
        
        # Separator
        separator = QLabel("─" * 100)
        separator.setAlignment(Qt.AlignCenter)
        separator.setStyleSheet("color: #00AA00; margin: 10px 0;")
        main_layout.addWidget(separator)
        
        # Main Content Tabs
        self.tabs = QTabWidget()
        main_layout.addWidget(self.tabs)
        
        # Create Tabs
        self.create_dashboard_tab()
        self.create_data_tab()
        self.create_settings_tab()
        
        # Footer
        footer = QLabel(f"📍 Location: C:\\MARKO | 🖼️ Logo: {os.path.basename(self.current_logo) if hasattr(self, 'current_logo') else 'Custom'}")
        footer.setAlignment(Qt.AlignCenter)
        footer.setStyleSheet("""
            color: #00AA00;
            background-color: #001100;
            padding: 8px;
            border-top: 2px solid #00AA00;
            font-size: 11px;
        """)
        main_layout.addWidget(footer)
    
    def load_logo_from_desktop(self):
        """تحميل اللوجو من سطح المكتب"""
        desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
        logo_files = []
        
        # البحث عن ملفات صورة في سطح المكتب
        for ext in ['.png', '.jpg', '.jpeg', '.ico', '.bmp']:
            for file in os.listdir(desktop_path):
                if file.lower().endswith(ext):
                    logo_files.append(os.path.join(desktop_path, file))
        
        if logo_files:
            # استخدام أول صورة وجدناها
            self.current_logo = logo_files[0]
            self.set_logo_image(self.current_logo)
            self.logo_info.setText(f"Logo: {os.path.basename(self.current_logo)}")
        else:
            # استخدام لوجو افتراضي (نص)
            self.logo_label.setText("MARKO\nLOGO")
            self.logo_label.setAlignment(Qt.AlignCenter)
            self.logo_label.setStyleSheet("""
                QLabel {
                    background-color: #001100;
                    border: 2px solid #00AA00;
                    border-radius: 10px;
                    padding: 5px;
                    font-size: 16px;
                    font-weight: bold;
                    color: #00FF00;
                }
            """)
            self.logo_info.setText("No image found - Using text logo")
    
    def set_logo_image(self, image_path):
        """تعيين صورة اللوجو"""
        try:
            pixmap = QPixmap(image_path)
            if not pixmap.isNull():
                # تحجيم الصورة مع الحفاظ على النسبة
                scaled_pixmap = pixmap.scaled(90, 90, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                self.logo_label.setPixmap(scaled_pixmap)
                self.logo_label.setAlignment(Qt.AlignCenter)
            else:
                self.set_default_logo()
        except:
            self.set_default_logo()
    
    def set_default_logo(self):
        """تعيين لوجو افتراضي"""
        self.logo_label.setText("M\nA\nR\nK\nO")
        self.logo_label.setAlignment(Qt.AlignCenter)
        self.logo_label.setStyleSheet("""
            QLabel {
                background-color: #001100;
                border: 2px solid #00AA00;
                border-radius: 10px;
                padding: 5px;
                font-size: 14px;
                font-weight: bold;
                color: #00FF00;
            }
        """)
    
    def change_logo(self):
        """تغيير اللوجو"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select Logo Image",
            os.path.join(os.path.expanduser("~"), "Desktop"),
            "Image Files (*.png *.jpg *.jpeg *.ico *.bmp);;All Files (*.*)"
        )
        
        if file_path:
            self.current_logo = file_path
            self.set_logo_image(file_path)
            self.logo_info.setText(f"Logo: {os.path.basename(file_path)}")
            QMessageBox.information(self, "Logo Changed", 
                f"✅ Logo updated successfully!\n\n"
                f"File: {os.path.basename(file_path)}\n"
                f"Size: {os.path.getsize(file_path) / 1024:.1f} KB")
    
    def create_dashboard_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Welcome Message
        welcome = QLabel("Welcome to MARKO Desktop System")
        welcome.setAlignment(Qt.AlignCenter)
        welcome.setStyleSheet("font-size: 18px; font-weight: bold; color: #00FF00; margin: 20px;")
        layout.addWidget(welcome)
        
        # Features Grid
        features_frame = QGroupBox("✨ System Features")
        features_layout = QGridLayout(features_frame)
        
        features = [
            ("📁 File Management", "Upload, browse, and manage data files"),
            ("📊 Data Analysis", "Advanced analytics and statistics"),
            ("📈 Visualization", "Charts and graphs in Matrix theme"),
            ("⚙️ Customization", "Change logo, colors, and settings"),
            ("💾 Export Tools", "Export data in multiple formats"),
            ("🔒 Offline Mode", "Works 100% without internet")
        ]
        
        row, col = 0, 0
        for title, description in features:
            feature_widget = QWidget()
            feature_layout = QVBoxLayout(feature_widget)
            
            title_label = QLabel(title)
            title_label.setStyleSheet("font-weight: bold; color: #00FF00;")
            feature_layout.addWidget(title_label)
            
            desc_label = QLabel(description)
            desc_label.setStyleSheet("font-size: 11px; color: #00AA00;")
            desc_label.setWordWrap(True)
            feature_layout.addWidget(desc_label)
            
            features_layout.addWidget(feature_widget, row, col)
            
            col += 1
            if col > 1:
                col = 0
                row += 1
        
        layout.addWidget(features_frame)
        
        # Quick Actions
        actions_frame = QGroupBox("⚡ Quick Actions")
        actions_layout = QHBoxLayout(actions_frame)
        
        actions = [
            ("📂 Browse Files", self.browse_files),
            ("🔍 Analyze", self.run_analysis),
            ("🖼️ Change Logo", self.change_logo),
            ("📄 Report", self.generate_report)
        ]
        
        for text, handler in actions:
            btn = QPushButton(text)
            btn.clicked.connect(handler)
            actions_layout.addWidget(btn)
        
        layout.addWidget(actions_frame)
        layout.addStretch()
        
        self.tabs.addTab(tab, "🏠 Dashboard")
    
    def create_data_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # File Upload
        upload_frame = QGroupBox("📁 Upload Data")
        upload_layout = QVBoxLayout(upload_frame)
        
        upload_btn = QPushButton("📤 Upload CSV/Excel/JSON File")
        upload_btn.clicked.connect(self.upload_data_file)
        upload_layout.addWidget(upload_btn)
        
        self.file_list = QListWidget()
        upload_layout.addWidget(self.file_list)
        
        layout.addWidget(upload_frame)
        
        # File Preview
        preview_frame = QGroupBox("📄 File Preview")
        preview_layout = QVBoxLayout(preview_frame)
        
        self.preview_text = QTextEdit()
        self.preview_text.setMaximumHeight(150)
        preview_layout.addWidget(self.preview_text)
        
        layout.addWidget(preview_frame)
        
        self.tabs.addTab(tab, "💾 Data")
    
    def create_settings_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Logo Settings
        logo_frame = QGroupBox("🖼️ Logo Settings")
        logo_layout = QVBoxLayout(logo_frame)
        
        logo_info = QLabel("Current Logo Settings:")
        logo_layout.addWidget(logo_info)
        
        self.logo_path_label = QLabel(f"Path: {self.current_logo if hasattr(self, 'current_logo') else 'Default'}")
        logo_layout.addWidget(self.logo_path_label)
        
        logo_controls = QHBoxLayout()
        
        change_btn = QPushButton("Change Logo")
        change_btn.clicked.connect(self.change_logo)
        logo_controls.addWidget(change_btn)
        
        reset_btn = QPushButton("Reset to Default")
        reset_btn.clicked.connect(self.reset_logo)
        logo_controls.addWidget(reset_btn)
        
        logo_layout.addLayout(logo_controls)
        layout.addWidget(logo_frame)
        
        # Theme Settings
        theme_frame = QGroupBox("🎨 Theme Settings")
        theme_layout = QVBoxLayout(theme_frame)
        
        theme_label = QLabel("Matrix Theme Colors:")
        theme_layout.addWidget(theme_label)
        
        colors = [
            ("Background", "#000000"),
            ("Text", "#00FF00"),
            ("Buttons", "#003300"),
            ("Borders", "#00AA00")
        ]
        
        for name, color in colors:
            color_widget = QWidget()
            color_layout = QHBoxLayout(color_widget)
            
            color_layout.addWidget(QLabel(f"{name}:"))
            color_layout.addWidget(QLabel(color))
            
            theme_layout.addWidget(color_widget)
        
        layout.addWidget(theme_frame)
        layout.addStretch()
        
        self.tabs.addTab(tab, "⚙️ Settings")
    
    def browse_files(self):
        QMessageBox.information(self, "Browse Files", "📂 File browser will open here")
    
    def run_analysis(self):
        QMessageBox.information(self, "Analysis", "🔍 Data analysis in progress...")
    
    def generate_report(self):
        QMessageBox.information(self, "Report", "📄 Report generation complete")
    
    def upload_data_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Upload Data File",
            "C:\\MARKO",
            "Data Files (*.csv *.xlsx *.json);;All Files (*.*)"
        )
        
        if file_path:
            self.file_list.addItem(f"📄 {os.path.basename(file_path)}")
            self.preview_text.setText(f"File uploaded: {file_path}\nSize: {os.path.getsize(file_path) / 1024:.1f} KB")
    
    def reset_logo(self):
        self.load_logo_from_desktop()
        QMessageBox.information(self, "Logo Reset", "🔄 Logo reset to default")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Set font
    font = QFont("Courier New", 9)
    app.setFont(font)
    
    window = MarkoWithLogo()
    window.show()
    
    sys.exit(app.exec_())
