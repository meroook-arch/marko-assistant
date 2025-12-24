import sys
import os
import pandas as pd
import numpy as np
from datetime import datetime
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtChart import *

class MarkoCompleteDashboard(QMainWindow):
    def __init__(self):
        super().__init__()
        self.current_data = None
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle("📊 MARKO Complete Dashboard")
        self.setGeometry(50, 50, 1100, 700)
        
        # Matrix Theme
        self.setStyleSheet("""
            QMainWindow {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #000000, stop:0.5 #001100, stop:1 #000000);
            }
            QLabel {
                color: #00FF00;
                font-family: 'Courier New';
                font-size: 13px;
            }
            QPushButton {
                background-color: #002200;
                color: #00FF00;
                border: 2px solid #00AA00;
                border-radius: 6px;
                padding: 12px;
                font-family: 'Courier New';
                font-weight: bold;
                font-size: 13px;
                margin: 4px;
            }
            QPushButton:hover {
                background-color: #004400;
                border: 2px solid #00FF00;
                box-shadow: 0 0 15px rgba(0, 255, 0, 0.5);
            }
            QTabWidget::pane {
                border: 2px solid #00AA00;
                border-radius: 5px;
                background-color: rgba(0, 10, 0, 0.9);
            }
            QTabBar::tab {
                background-color: rgba(0, 30, 0, 0.9);
                color: #00FF00;
                padding: 8px 15px;
                margin-right: 2px;
                border-top-left-radius: 4px;
                border-top-right-radius: 4px;
                font-family: 'Courier New';
            }
            QTabBar::tab:selected {
                background-color: rgba(0, 60, 0, 0.9);
                border-bottom: 2px solid #00FF00;
            }
            QTextEdit, QListWidget, QTableWidget {
                background-color: rgba(0, 20, 0, 0.8);
                color: #00FF00;
                border: 1px solid #00AA00;
                border-radius: 3px;
                font-family: 'Consolas';
                font-size: 11px;
            }
        """)
        
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        
        # Header
        header = QLabel("╔══════════════════════════════════════════════════════╗")
        header.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(header)
        
        title = QLabel("║     📊 MARKO COMPLETE DASHBOARD WITH CHARTS     ║")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 22px; font-weight: bold; color: #00FF00;")
        main_layout.addWidget(title)
        
        subtitle = QLabel("║     PyQtChart Installed | Matrix Theme | Live Data     ║")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet("font-size: 14px; color: #00AA00;")
        main_layout.addWidget(subtitle)
        
        footer = QLabel("╚══════════════════════════════════════════════════════╝")
        footer.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(footer)
        
        # Tabs
        self.tabs = QTabWidget()
        main_layout.addWidget(self.tabs)
        
        # Create Tabs
        self.create_dashboard_tab()
        self.create_charts_tab()
        self.create_data_tab()
        
        # Status Bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.update_status()
        
        # Update timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_status)
        self.timer.start(1000)
    
    def create_dashboard_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Metrics
        metrics_layout = QHBoxLayout()
        
        metrics = [
            ("📁 Files", "12", "Number of data files"),
            ("📊 Total Rows", "0", "Rows in current dataset"),
            ("📈 Memory Usage", "0 KB", "Dataset memory"),
            ("📋 Last Updated", datetime.now().strftime("%H:%M"), "Last refresh")
        ]
        
        for title, value, tooltip in metrics:
            frame = QFrame()
            frame.setStyleSheet("""
                QFrame {
                    background-color: #002200;
                    border: 2px solid #00AA00;
                    border-radius: 8px;
                    padding: 15px;
                }
            """)
            frame.setToolTip(tooltip)
            
            frame_layout = QVBoxLayout(frame)
            
            title_label = QLabel(title)
            title_label.setStyleSheet("font-weight: bold; font-size: 14px;")
            title_label.setAlignment(Qt.AlignCenter)
            frame_layout.addWidget(title_label)
            
            value_label = QLabel(value)
            value_label.setStyleSheet("font-size: 24px; font-weight: bold; color: #00FF00;")
            value_label.setAlignment(Qt.AlignCenter)
            frame_layout.addWidget(value_label)
            
            metrics_layout.addWidget(frame)
        
        layout.addLayout(metrics_layout)
        
        # Quick Actions
        actions_layout = QHBoxLayout()
        
        actions = [
            ("📁 Load CSV", self.load_csv),
            ("📊 Analyze", self.analyze_data),
            ("📈 View Chart", lambda: self.tabs.setCurrentIndex(1)),
            ("🔄 Refresh", self.refresh_dashboard)
        ]
        
        for text, handler in actions:
            btn = QPushButton(text)
            btn.clicked.connect(handler)
            actions_layout.addWidget(btn)
        
        layout.addLayout(actions_layout)
        
        # Activity Log
        self.log_text = QTextEdit()
        self.log_text.setMaximumHeight(150)
        self.log_text.setPlainText(f"Dashboard started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        layout.addWidget(QLabel("📝 Activity Log:"))
        layout.addWidget(self.log_text)
        
        self.tabs.addTab(tab, "🏠 Dashboard")
    
    def create_charts_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Chart Controls
        controls_layout = QHBoxLayout()
        
        self.chart_type = QComboBox()
        self.chart_type.addItems(["Bar Chart", "Line Chart", "Pie Chart", "Scatter Plot"])
        controls_layout.addWidget(QLabel("Chart Type:"))
        controls_layout.addWidget(self.chart_type)
        
        create_chart_btn = QPushButton("📊 Create Chart")
        create_chart_btn.clicked.connect(self.create_sample_chart)
        controls_layout.addWidget(create_chart_btn)
        
        layout.addLayout(controls_layout)
        
        # Chart Area
        self.chart_view = QChartView()
        self.chart_view.setRenderHint(QPainter.Antialiasing)
        self.chart_view.setMinimumHeight(400)
        
        # Set chart background to Matrix theme
        self.chart_view.setStyleSheet("""
            QChartView {
                background-color: #001100;
                border: 2px solid #00AA00;
                border-radius: 5px;
            }
        """)
        
        layout.addWidget(self.chart_view)
        
        # Chart Info
        chart_info = QTextEdit()
        chart_info.setMaximumHeight(100)
        chart_info.setPlainText("""
📈 Chart Features:
• Real-time data visualization
• Matrix-themed charts
• Interactive exploration
• Export capabilities
        """)
        layout.addWidget(chart_info)
        
        self.tabs.addTab(tab, "📈 Charts")
    
    def create_data_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # File Browser
        self.file_list = QListWidget()
        self.load_file_list()
        layout.addWidget(QLabel("📁 Files in C:\\MARKO:"))
        layout.addWidget(self.file_list)
        
        # File Info
        self.file_info = QTextEdit()
        self.file_info.setMaximumHeight(150)
        self.file_info.setPlainText("Select a file to view details")
        layout.addWidget(self.file_info)
        
        # Connect selection
        self.file_list.itemClicked.connect(self.show_file_info)
        
        self.tabs.addTab(tab, "💾 Data Browser")
    
    def load_file_list(self):
        self.file_list.clear()
        try:
            marko_path = "C:\\MARKO"
            files = [f for f in os.listdir(marko_path) 
                    if f.endswith(('.csv', '.xlsx', '.json', '.py')) and os.path.isfile(os.path.join(marko_path, f))]
            
            for file in files[:20]:  # Limit to 20 files
                size = os.path.getsize(os.path.join(marko_path, file))
                item_text = f"📄 {file} ({size:,} bytes)"
                self.file_list.addItem(item_text)
        except Exception as e:
            self.file_list.addItem(f"❌ Error: {str(e)}")
    
    def show_file_info(self, item):
        filename = item.text().split(' ')[1]
        filepath = f"C:\\MARKO\\{filename}"
        
        try:
            size = os.path.getsize(filepath)
            modified = datetime.fromtimestamp(os.path.getmtime(filepath))
            
            info = f"""
📋 File Information:
• Name: {filename}
• Size: {size:,} bytes
• Modified: {modified.strftime('%Y-%m-%d %H:%M:%S')}
• Path: {filepath}

📊 File Type: {'Python script' if filename.endswith('.py') else 'Data file'}
"""
            
            if filename.endswith(('.csv', '.txt')) and size < 50000:
                with open(filepath, 'r', encoding='utf-8') as f:
                    preview = f.read(1000)
                info += f"\n🔍 Preview (first 1000 chars):\n{preview}"
            
            self.file_info.setText(info)
            
        except Exception as e:
            self.file_info.setText(f"❌ Error reading file: {str(e)}")
    
    def load_csv(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Load CSV File",
            "C:\\MARKO",
            "CSV Files (*.csv);;All Files (*.*)"
        )
        
        if file_path:
            try:
                self.current_data = pd.read_csv(file_path)
                rows = len(self.current_data)
                cols = len(self.current_data.columns)
                
                self.log_text.append(f"\n✅ Loaded: {os.path.basename(file_path)}")
                self.log_text.append(f"   • Rows: {rows:,}")
                self.log_text.append(f"   • Columns: {cols}")
                self.log_text.append(f"   • Memory: {self.current_data.memory_usage().sum() / 1024:.1f} KB")
                
                self.status_bar.showMessage(f"📊 {os.path.basename(file_path)} loaded | {rows:,} rows")
                
            except Exception as e:
                self.log_text.append(f"\n❌ Error loading file: {str(e)}")
    
    def analyze_data(self):
        if self.current_data is not None:
            analysis = f"""
📊 Data Analysis Results:
• Dataset Shape: {self.current_data.shape[0]:,} rows × {self.current_data.shape[1]} columns
• Missing Values: {self.current_data.isnull().sum().sum():,}
• Data Types:"""
            
            for dtype, count in self.current_data.dtypes.value_counts().items():
                analysis += f"\n  - {str(dtype)}: {count} columns"
            
            # Show first 5 rows
            analysis += f"\n\n📋 Sample Data (first 5 rows):\n{self.current_data.head().to_string()}"
            
            self.log_text.append(analysis)
        else:
            self.log_text.append("\n❌ No data loaded for analysis")
    
    def create_sample_chart(self):
        # Create a sample chart
        chart = QChart()
        chart.setTitle("📈 Sample Chart - Matrix Theme")
        chart.setAnimationOptions(QChart.SeriesAnimations)
        
        # Set chart colors to Matrix theme
        chart.setTheme(QChart.ChartThemeDark)
        chart.setBackgroundBrush(QBrush(QColor(0, 17, 0)))  # Dark green
        chart.setTitleBrush(QBrush(QColor(0, 255, 0)))  # Bright green
        
        # Create series based on chart type
        chart_type = self.chart_type.currentText()
        
        if chart_type == "Bar Chart":
            series = QBarSeries()
            
            set0 = QBarSet("Data Set 1")
            set1 = QBarSet("Data Set 2")
            
            # Sample data
            set0 << 1 << 2 << 3 << 4 << 5 << 6
            set1 << 5 << 0 << 0 << 4 << 0 << 7
            
            series.append(set0)
            series.append(set1)
            
            chart.addSeries(series)
            
            # Create categories
            categories = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
            axis_x = QBarCategoryAxis()
            axis_x.append(categories)
            chart.addAxis(axis_x, Qt.AlignBottom)
            series.attachAxis(axis_x)
            
            axis_y = QValueAxis()
            axis_y.setRange(0, 10)
            chart.addAxis(axis_y, Qt.AlignLeft)
            series.attachAxis(axis_y)
            
        elif chart_type == "Line Chart":
            series = QLineSeries()
            
            # Add data points
            series.append(0, 6)
            series.append(2, 4)
            series.append(3, 8)
            series.append(7, 4)
            series.append(10, 5)
            
            series.setName("Sample Line")
            series.setColor(QColor(0, 255, 0))  # Green
            
            chart.addSeries(series)
            
            # Add axes
            axis_x = QValueAxis()
            axis_x.setRange(0, 10)
            axis_x.setTitleText("X Axis")
            
            axis_y = QValueAxis()
            axis_y.setRange(0, 10)
            axis_y.setTitleText("Y Axis")
            
            chart.addAxis(axis_x, Qt.AlignBottom)
            chart.addAxis(axis_y, Qt.AlignLeft)
            
            series.attachAxis(axis_x)
            series.attachAxis(axis_y)
        
        elif chart_type == "Pie Chart":
            series = QPieSeries()
            
            series.append("Category A", 30)
            series.append("Category B", 25)
            series.append("Category C", 20)
            series.append("Category D", 15)
            series.append("Category E", 10)
            
            # Set slice colors to green shades
            colors = [QColor(0, 100, 0), QColor(0, 150, 0), QColor(0, 200, 0), 
                     QColor(0, 255, 0), QColor(100, 255, 100)]
            
            for i, slice in enumerate(series.slices()):
                slice.setBrush(colors[i % len(colors)])
                slice.setLabelVisible(True)
            
            chart.addSeries(series)
        
        # Set the chart to the view
        self.chart_view.setChart(chart)
        
        self.log_text.append(f"\n✅ Created {chart_type} successfully")
    
    def refresh_dashboard(self):
        self.load_file_list()
        self.log_text.append(f"\n🔄 Dashboard refreshed at {datetime.now().strftime('%H:%M:%S')}")
    
    def update_status(self):
        current_time = datetime.now().strftime("%H:%M:%S")
        data_info = ""
        
        if self.current_data is not None:
            rows = len(self.current_data)
            data_info = f" | 📊 {rows:,} rows"
        
        self.status_bar.showMessage(f"🟢 System Active | 🕒 {current_time}{data_info} | 📁 C:\\MARKO")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Set font
    font = QFont("Courier New", 9)
    app.setFont(font)
    
    window = MarkoCompleteDashboard()
    window.show()
    
    sys.exit(app.exec_())
