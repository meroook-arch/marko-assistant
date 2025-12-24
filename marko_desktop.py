import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import sqlite3
import os
from datetime import datetime

class MARKODesktopApp:
    def __init__(self, root):
        self.root = root
        self.root.title("MARKO - الذكاء الاصطناعي للتحليل")
        self.root.geometry("800x600")
        self.root.configure(bg='black')
        
        # ألوان Matrix
        self.bg_color = '#000000'
        self.fg_color = '#00FF00'
        self.accent_color = '#00CC00'
        
        self.setup_ui()
        self.connect_database()
        
    def setup_ui(self):
        # إطار العنوان
        title_frame = tk.Frame(self.root, bg=self.bg_color)
        title_frame.pack(fill='x', padx=10, pady=10)
        
        title_label = tk.Label(
            title_frame, 
            text="🎯 MARKO - نظام الذكاء الاصطناعي المتكامل",
            font=('Arial', 20, 'bold'),
            fg=self.fg_color,
            bg=self.bg_color
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            title_frame,
            text="تحليل البيانات | الذكاء الاصطناعي | Business Intelligence",
            font=('Arial', 12),
            fg=self.accent_color,
            bg=self.bg_color
        )
        subtitle_label.pack()
        
        # إطار التحكم
        control_frame = tk.Frame(self.root, bg=self.bg_color)
        control_frame.pack(fill='x', padx=20, pady=10)
        
        # زر رفع الملف
        upload_btn = tk.Button(
            control_frame,
            text="📁 رفع ملف بيانات (Excel/CSV)",
            command=self.upload_file,
            bg=self.bg_color,
            fg=self.fg_color,
            font=('Arial', 12),
            relief='raised',
            borderwidth=2
        )
        upload_btn.pack(pady=5)
        
        # زر التحليل
        analyze_btn = tk.Button(
            control_frame,
            text="📊 تحليل البيانات",
            command=self.analyze_data,
            bg=self.bg_color,
            fg=self.fg_color,
            font=('Arial', 12),
            relief='raised',
            borderwidth=2
        )
        analyze_btn.pack(pady=5)
        
        # زر AI Assistant
        ai_btn = tk.Button(
            control_frame,
            text="🤖 مساعد الذكاء الاصطناعي",
            command=self.open_ai_assistant,
            bg=self.bg_color,
            fg=self.fg_color,
            font=('Arial', 12),
            relief='raised',
            borderwidth=2
        )
        ai_btn.pack(pady=5)
        
        # إطار النتائج
        self.result_frame = tk.Frame(self.root, bg=self.bg_color)
        self.result_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        self.result_text = tk.Text(
            self.result_frame,
            height=15,
            width=70,
            bg='#111111',
            fg=self.fg_color,
            font=('Courier', 10)
        )
        self.result_text.pack(fill='both', expand=True)
        
        # شريط الحالة
        self.status_label = tk.Label(
            self.root,
            text="✅ النظام جاهز - تطبيق أوفلاين 100%",
            bg=self.bg_color,
            fg=self.accent_color,
            font=('Arial', 10)
        )
        self.status_label.pack(side='bottom', fill='x')
        
    def connect_database(self):
        try:
            self.conn = sqlite3.connect('C:\\MARKO\\database\\marko.db')
            self.cursor = self.conn.cursor()
            self.log_message("✅ تم الاتصال بقاعدة البيانات")
        except Exception as e:
            self.log_message(f"❌ خطأ في الاتصال بقاعدة البيانات: {e}")
            
    def upload_file(self):
        file_path = filedialog.askopenfilename(
            title="اختر ملف البيانات",
            filetypes=[
                ("Excel files", "*.xlsx *.xls"),
                ("CSV files", "*.csv"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            try:
                if file_path.endswith(('.xlsx', '.xls')):
                    df = pd.read_excel(file_path)
                else:
                    df = pd.read_csv(file_path, encoding='utf-8-sig')
                
                self.current_data = df
                self.log_message(f"✅ تم رفع الملف: {os.path.basename(file_path)}")
                self.log_message(f"📊 عدد الصفوف: {len(df)}, عدد الأعمدة: {len(df.columns)}")
                self.log_message(f"🏷️  الأعمدة: {', '.join(df.columns.tolist())}")
                
            except Exception as e:
                self.log_message(f"❌ خطأ في قراءة الملف: {e}")
                
    def analyze_data(self):
        if hasattr(self, 'current_data'):
            df = self.current_data
            
            self.log_message("\n📈 === نتائج التحليل ===")
            
            # إحصائيات أساسية
            self.log_message(f"📊 إحصائيات أساسية:")
            self.log_message(f"   الصفوف: {len(df)}")
            self.log_message(f"   الأعمدة: {len(df.columns)}")
            self.log_message(f"   القيم المفقودة: {df.isnull().sum().sum()}")
            
            # وصف الأعمدة العددية
            numeric_cols = df.select_dtypes(include=['number']).columns
            if len(numeric_cols) > 0:
                self.log_message(f"📈 الأعمدة العددية: {', '.join(numeric_cols)}")
                for col in numeric_cols[:3]:  # أول 3 أعمدة فقط
                    stats = df[col].describe()
                    self.log_message(f"   {col}:")
                    self.log_message(f"     المتوسط: {stats['mean']:.2f}")
                    self.log_message(f"     الوسيط: {stats['50%']:.2f}")
                    self.log_message(f"     الانحراف المعياري: {stats['std']:.2f}")
        else:
            self.log_message("⚠️  يرجى رفع ملف بيانات أولاً")
            
    def open_ai_assistant(self):
        self.log_message("\n🤖 === مساعد الذكاء الاصطناعي ===")
        self.log_message("   يتم تحميل نموذج الذكاء الاصطناعي المحلي...")
        self.log_message("   يمكنك سؤال المساعد عن:")
        self.log_message("   • تحليل البيانات")
        self.log_message("   • إنشاء تقارير")
        self.log_message("   • تفسير النتائج الإحصائية")
        
    def log_message(self, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.result_text.insert('end', f"[{timestamp}] {message}\n")
        self.result_text.see('end')
        self.root.update()

def main():
    root = tk.Tk()
    app = MARKODesktopApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
