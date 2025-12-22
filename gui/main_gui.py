# 🖥️ MARKO GUI System - واجهة المستخدم المتقدمة
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import customtkinter as ctk
import pandas as pd
import numpy as np
from datetime import datetime
import os
import json
from sql_manager import DatabaseManager
import threading

class MARKOGUI:
    """واجهة المستخدم الرئيسية لـ MARKO"""
    
    def __init__(self):
        # إعداد النافذة الرئيسية
        self.root = ctk.CTk()
        self.root.title("🤖 MARKO Assistant - المساعد الذكي")
        self.root.geometry("1200x800")
        
        # تهيئة نظام قاعدة البيانات
        self.db = DatabaseManager()
        
        # إعداد الثيم
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # إنشاء واجهة المستخدم
        self.setup_ui()
        
    def setup_ui(self):
        """بناء واجهة المستخدم"""
        # إنشاء الشريط الجانبي
        self.create_sidebar()
        
        # إنشاء المنطقة الرئيسية
        self.create_main_area()
        
        # إنشاء شريط الحالة
        self.create_status_bar()
        
    def create_sidebar(self):
        """إنشاء الشريط الجانبي"""
        sidebar = ctk.CTkFrame(self.root, width=250, corner_radius=0)
        sidebar.pack(side="left", fill="y")
        
        # العنوان
        title_label = ctk.CTkLabel(
            sidebar, 
            text="🤖 MARKO",
            font=("Arial", 24, "bold")
        )
        title_label.pack(pady=20)
        
        # أزرار التنقل
        buttons_data = [
            ("📊 تحليل البيانات", self.show_analysis),
            ("📁 إدارة الملفات", self.show_file_manager),
            ("📈 Dashboards", self.show_dashboards),
            ("🗃️ قاعدة البيانات", self.show_database),
            ("⚙️ الإعدادات", self.show_settings),
            ("📊 R Studio", self.show_r_studio),
            ("📈 Tableau", self.show_tableau),
            ("📊 Power BI", self.show_powerbi),
            ("🚀 النشر", self.show_deployment)
        ]
        
        for text, command in buttons_data:
            btn = ctk.CTkButton(
                sidebar,
                text=text,
                command=command,
                height=40,
                corner_radius=10,
                font=("Arial", 14)
            )
            btn.pack(pady=5, padx=10, fill="x")
        
        # فاصل
        separator = ctk.CTkFrame(sidebar, height=2, fg_color="gray")
        separator.pack(pady=20, padx=10, fill="x")
        
        # زر التشغيل السريع
        quick_btn = ctk.CTkButton(
            sidebar,
            text="🚀 بدء التحليل السريع",
            command=self.quick_analysis,
            height=50,
            corner_radius=15,
            fg_color="green",
            hover_color="dark green",
            font=("Arial", 16, "bold")
        )
        quick_btn.pack(pady=10, padx=10, fill="x")
        
        # إحصائيات سريعة
        self.update_sidebar_stats()
    
    def create_main_area(self):
        """إنشاء المنطقة الرئيسية"""
        self.main_frame = ctk.CTkFrame(self.root, corner_radius=10)
        self.main_frame.pack(side="right", fill="both", expand=True, padx=10, pady=10)
        
        # عرض الشاشة الافتراضية
        self.show_welcome_screen()
    
    def create_status_bar(self):
        """إنشاء شريط الحالة"""
        status_bar = ctk.CTkFrame(self.root, height=30)
        status_bar.pack(side="bottom", fill="x")
        
        # حالة النظام
        self.status_label = ctk.CTkLabel(
            status_bar,
            text="✅ النظام جاهز",
            font=("Arial", 12)
        )
        self.status_label.pack(side="left", padx=10)
        
        # عدد الملفات
        self.file_count_label = ctk.CTkLabel(
            status_bar,
            text="📁 الملفات: 0",
            font=("Arial", 12)
        )
        self.file_count_label.pack(side="left", padx=10)
        
        # قاعدة البيانات
        self.db_status_label = ctk.CTkLabel(
            status_bar,
            text="🗃️ قاعدة البيانات: نشطة",
            font=("Arial", 12)
        )
        self.db_status_label.pack(side="left", padx=10)
        
        # الوقت
        self.time_label = ctk.CTkLabel(
            status_bar,
            text="⏰ " + datetime.now().strftime("%H:%M:%S"),
            font=("Arial", 12)
        )
        self.time_label.pack(side="right", padx=10)
        
        # تحديث الوقت
        self.update_time()
    
    def show_welcome_screen(self):
        """عرض شاشة الترحيب"""
        self.clear_main_area()
        
        welcome_frame = ctk.CTkFrame(self.main_frame)
        welcome_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # العنوان الرئيسي
        title = ctk.CTkLabel(
            welcome_frame,
            text="مرحباً بك في MARKO Assistant",
            font=("Arial", 32, "bold")
        )
        title.pack(pady=40)
        
        # الوصف
        description = ctk.CTkLabel(
            welcome_frame,
            text="""المساعد الذكي المتكامل لتحليل البيانات وإنشاء التقارير
يتضمن: تحليل البيانات • Dashboards • قاعدة بيانات • تكامل مع R • Tableau • Power BI""",
            font=("Arial", 18),
            justify="center"
        )
        description.pack(pady=20)
        
        # أزرار سريعة
        quick_buttons_frame = ctk.CTkFrame(welcome_frame)
        quick_buttons_frame.pack(pady=40)
        
        quick_actions = [
            ("📂 رفع ملف بيانات", self.upload_file),
            ("📊 تحليل سريع", self.quick_analysis),
            ("📈 عرض Dashboards", self.show_dashboards),
            ("🗃️ قاعدة البيانات", self.show_database)
        ]
        
        for text, command in quick_actions:
            btn = ctk.CTkButton(
                quick_buttons_frame,
                text=text,
                command=command,
                width=200,
                height=50,
                font=("Arial", 16)
            )
            btn.pack(pady=10)
        
        # الإحصائيات
        stats_frame = ctk.CTkFrame(welcome_frame)
        stats_frame.pack(pady=30)
        
        self.update_welcome_stats(stats_frame)
    
    def show_analysis(self):
        """عرض شاشة تحليل البيانات"""
        self.clear_main_area()
        
        analysis_frame = ctk.CTkFrame(self.main_frame)
        analysis_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # العنوان
        title = ctk.CTkLabel(
            analysis_frame,
            text="📊 تحليل البيانات المتقدم",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=20)
        
        # منطقة رفع الملفات
        upload_frame = ctk.CTkFrame(analysis_frame)
        upload_frame.pack(pady=20, padx=20, fill="x")
        
        upload_label = ctk.CTkLabel(
            upload_frame,
            text="رفع ملف البيانات (CSV, Excel, JSON)",
            font=("Arial", 18)
        )
        upload_label.pack(pady=10)
        
        # زر رفع الملف
        upload_btn = ctk.CTkButton(
            upload_frame,
            text="📁 اختر ملف...",
            command=self.upload_file,
            width=200,
            height=50,
            font=("Arial", 16)
        )
        upload_btn.pack(pady=10)
        
        # منطقة خيارات التحليل
        options_frame = ctk.CTkFrame(analysis_frame)
        options_frame.pack(pady=20, padx=20, fill="x")
        
        options_label = ctk.CTkLabel(
            options_frame,
            text="خيارات التحليل:",
            font=("Arial", 18)
        )
        options_label.pack(pady=10)
        
        # خيارات التحليل
        self.analysis_options = {
            "statistical": ctk.CTkCheckBox(options_frame, text="📊 تحليل إحصائي"),
            "cleaning": ctk.CTkCheckBox(options_frame, text="🧹 تنظيف البيانات"),
            "visualization": ctk.CTkCheckBox(options_frame, text="📈 تصور بياني"),
            "correlation": ctk.CTkCheckBox(options_frame, text="🔗 تحليل الارتباط"),
            "forecasting": ctk.CTkCheckBox(options_frame, text="🔮 التنبؤ"),
            "ml": ctk.CTkCheckBox(options_frame, text="🤖 تعلم الآلة")
        }
        
        for option in self.analysis_options.values():
            option.pack(pady=5, padx=20, anchor="w")
        
        # زر بدء التحليل
        analyze_btn = ctk.CTkButton(
            analysis_frame,
            text="🚀 بدء التحليل",
            command=self.start_analysis,
            width=300,
            height=60,
            fg_color="green",
            hover_color="dark green",
            font=("Arial", 18, "bold")
        )
        analyze_btn.pack(pady=30)
    
    def upload_file(self):
        """رفع ملف"""
        filetypes = [
            ("ملفات البيانات", "*.csv *.xlsx *.xls *.json"),
            ("ملفات CSV", "*.csv"),
            ("ملفات Excel", "*.xlsx *.xls"),
            ("جميع الملفات", "*.*")
        ]
        
        filepath = filedialog.askopenfilename(
            title="اختر ملف البيانات",
            filetypes=filetypes
        )
        
        if filepath:
            self.current_file = filepath
            filename = os.path.basename(filepath)
            self.status_label.configure(text=f"✅ تم رفع الملف: {filename}")
            
            # عرض معاينة الملف
            self.show_file_preview(filepath)
            
            # تحديث شريط الحالة
            self.update_file_count()
    
    def show_file_preview(self, filepath):
        """عرض معاينة للملف"""
        try:
            # قراءة أول 5 صفوف من الملف
            if filepath.endswith('.csv'):
                df = pd.read_csv(filepath, nrows=5)
            elif filepath.endswith(('.xlsx', '.xls')):
                df = pd.read_excel(filepath, nrows=5)
            else:
                return
            
            # عرض المعاينة في منطقة جديدة
            preview_frame = ctk.CTkFrame(self.main_frame)
            preview_frame.pack(pady=20, padx=20, fill="both", expand=True)
            
            preview_label = ctk.CTkLabel(
                preview_frame,
                text=f"معاينة الملف: {os.path.basename(filepath)}",
                font=("Arial", 16, "bold")
            )
            preview_label.pack(pady=10)
            
            # إنشاء جدول للمعاينة
            columns = list(df.columns)
            preview_text = f"الأعمدة ({len(columns)}): {', '.join(columns[:5])}"
            if len(columns) > 5:
                preview_text += f" ... و{len(columns)-5} أعمدة أخرى"
            
            columns_label = ctk.CTkLabel(
                preview_frame,
                text=preview_text,
                font=("Arial", 14)
            )
            columns_label.pack(pady=5)
            
            # عرض بيانات المعاينة
            preview_data = df.to_string(index=False)
            preview_box = scrolledtext.ScrolledText(
                preview_frame,
                width=80,
                height=15,
                font=("Courier", 10)
            )
            preview_box.insert("1.0", preview_data)
            preview_box.configure(state="disabled")
            preview_box.pack(pady=10, padx=10, fill="both", expand=True)
            
        except Exception as e:
            messagebox.showerror("خطأ", f"تعذر قراءة الملف: {e}")
    
    def start_analysis(self):
        """بدء عملية التحليل"""
        if not hasattr(self, 'current_file'):
            messagebox.showwarning("تحذير", "الرجاء رفع ملف أولاً")
            return
        
        # التحقق من الخيارات المحددة
        selected_options = []
        for name, checkbox in self.analysis_options.items():
            if checkbox.get():
                selected_options.append(name)
        
        if not selected_options:
            messagebox.showwarning("تحذير", "الرجاء اختيار نوع التحليل")
            return
        
        # بدء التحليل في thread منفصل
        self.status_label.configure(text="⏳ جاري التحليل...")
        
        analysis_thread = threading.Thread(
            target=self.perform_analysis,
            args=(self.current_file, selected_options)
        )
        analysis_thread.daemon = True
        analysis_thread.start()
    
    def perform_analysis(self, filepath, options):
        """تنفيذ التحليل (في thread منفصل)"""
        try:
            # محاكاة عملية التحليل
            import time
            time.sleep(2)  # محاكاة وقت التحليل
            
            # قراءة الملف
            if filepath.endswith('.csv'):
                df = pd.read_csv(filepath)
            elif filepath.endswith(('.xlsx', '.xls')):
                df = pd.read_excel(filepath)
            
            # جمع معلومات الملف
            file_info = {
                'project_name': os.path.basename(filepath),
                'file_path': filepath,
                'file_size_mb': os.path.getsize(filepath) / (1024 * 1024),
                'rows_count': len(df),
                'columns_count': len(df.columns)
            }
            
            # حفظ في قاعدة البيانات
            project_id = self.db.save_project(file_info)
            
            # تنفيذ التحليلات المطلوبة
            for option in options:
                if option == 'statistical':
                    results = self.perform_statistical_analysis(df)
                elif option == 'cleaning':
                    results = self.perform_data_cleaning(df)
                elif option == 'visualization':
                    results = self.generate_visualizations(df)
                
                # حفظ نتائج التحليل
                analysis_data = {
                    'analysis_type': option,
                    'results': results,
                    'execution_time_seconds': 1.5
                }
                self.db.save_analysis(project_id, analysis_data)
            
            # تحديث الواجهة
            self.root.after(0, self.analysis_complete, filepath, project_id)
            
        except Exception as e:
            self.root.after(0, self.analysis_failed, str(e))
    
    def analysis_complete(self, filepath, project_id):
        """عند اكتمال التحليل"""
        filename = os.path.basename(filepath)
        
        # تحديث شريط الحالة
        self.status_label.configure(text=f"✅ تم تحليل الملف: {filename}")
        
        # عرض رسالة نجاح
        messagebox.showinfo(
            "اكتمال التحليل",
            f"تم تحليل الملف بنجاح!\n\n"
            f"الملف: {filename}\n"
            f"رقم المشروع: {project_id}\n\n"
            f"يمكنك الآن:\n"
            f"• عرض التقارير\n"
            f"• إنشاء Dashboard\n"
            f"• تصدير النتائج"
        )
        
        # تحديث الإحصائيات
        self.update_sidebar_stats()
    
    def analysis_failed(self, error_msg):
        """عند فشل التحليل"""
        self.status_label.configure(text="❌ فشل التحليل")
        messagebox.showerror("خطأ في التحليل", f"حدث خطأ:\n{error_msg}")
    
    def perform_statistical_analysis(self, df):
        """تنفيذ التحليل الإحصائي"""
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        
        results = {
            'numeric_columns': list(numeric_cols),
            'descriptive_stats': {},
            'missing_values': int(df.isnull().sum().sum()),
            'data_types': df.dtypes.astype(str).to_dict()
        }
        
        for col in numeric_cols:
            results['descriptive_stats'][col] = {
                'mean': float(df[col].mean()),
                'median': float(df[col].median()),
                'std': float(df[col].std()),
                'min': float(df[col].min()),
                'max': float(df[col].max())
            }
        
        return results
    
    def perform_data_cleaning(self, df):
        """تنفيذ تنظيف البيانات"""
        cleaned_df = df.copy()
        
        # إحصائيات التنظيف
        stats = {
            'original_rows': len(df),
            'original_columns': len(df.columns),
            'missing_before': int(df.isnull().sum().sum()),
            'duplicates_before': df.duplicated().sum()
        }
        
        # تنظيف البيانات
        # 1. حذف الصفوف المكررة
        cleaned_df = cleaned_df.drop_duplicates()
        stats['duplicates_removed'] = stats['duplicates_before'] - cleaned_df.duplicated().sum()
        
        # 2. معالجة القيم المفقودة
        numeric_cols = cleaned_df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            if cleaned_df[col].isnull().sum() > 0:
                cleaned_df[col].fillna(cleaned_df[col].median(), inplace=True)
        
        stats['missing_after'] = int(cleaned_df.isnull().sum().sum())
        stats['missing_fixed'] = stats['missing_before'] - stats['missing_after']
        stats['final_rows'] = len(cleaned_df)
        
        return stats
    
    def generate_visualizations(self, df):
        """إنشاء تصورات بيانية"""
        import matplotlib.pyplot as plt
        import io
        import base64
        
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        
        visualizations = {
            'available_plots': [],
            'plot_data': {}
        }
        
        if len(numeric_cols) > 0:
            # إنشاء histogram للعمود الأول الرقمي
            fig, ax = plt.subplots(figsize=(10, 6))
            df[numeric_cols[0]].hist(ax=ax, bins=20, edgecolor='black')
            ax.set_title(f'Histogram of {numeric_cols[0]}')
            ax.set_xlabel(numeric_cols[0])
            ax.set_ylabel('Frequency')
            
            # حفظ الصورة كـ base64
            buf = io.BytesIO()
            plt.savefig(buf, format='png', dpi=100)
            buf.seek(0)
            img_str = base64.b64encode(buf.read()).decode('utf-8')
            
            visualizations['available_plots'].append('histogram')
            visualizations['plot_data']['histogram'] = img_str
            
            plt.close()
        
        return visualizations
    
    def update_sidebar_stats(self):
        """تحديث الإحصائيات في الشريط الجانبي"""
        # يمكن تحديث هذا ليعرض إحصائيات حقيقية
        pass
    
    def update_welcome_stats(self, parent_frame):
        """تحديث الإحصائيات في شاشة الترحيب"""
        try:
            stats = self.db.get_database_stats()
            
            stats_text = f"""
📊 إحصائيات النظام:
• المشاريع: {stats.get('total_projects', 0)}
• التحليلات: {stats.get('total_analyses', 0)}
• التقارير: {stats.get('total_reports', 0)}
• العملاء: {stats.get('total_clients', 0)}
• حجم قاعدة البيانات: {stats.get('database_size_mb', 0):.2f} MB
"""
            
            stats_label = ctk.CTkLabel(
                parent_frame,
                text=stats_text,
                font=("Arial", 14),
                justify="left"
            )
            stats_label.pack()
            
        except:
            pass
    
    def update_file_count(self):
        """تحديث عدد الملفات"""
        import glob
        data_files = glob.glob("data/*.csv") + glob.glob("data/*.xlsx")
        self.file_count_label.configure(text=f"📁 الملفات: {len(data_files)}")
    
    def update_time(self):
        """تحديث الوقت"""
        current_time = datetime.now().strftime("%H:%M:%S")
        self.time_label.configure(text=f"⏰ {current_time}")
        self.root.after(1000, self.update_time)
    
    def clear_main_area(self):
        """مسح المنطقة الرئيسية"""
        for widget in self.main_frame.winfo_children():
            widget.destroy()
    
    def quick_analysis(self):
        """تحليل سريع"""
        self.show_analysis()
        messagebox.showinfo("تحليل سريع", "اختر ملف للتحليل السريع")
    
    def show_file_manager(self):
        """إدارة الملفات"""
        messagebox.showinfo("إدارة الملفات", "هذه الشاشة قيد التطوير")
    
    def show_dashboards(self):
        """عرض Dashboards"""
        messagebox.showinfo("Dashboards", "هذه الشاشة قيد التطوير")
    
    def show_database(self):
        """عرض قاعدة البيانات"""
        messagebox.showinfo("قاعدة البيانات", "هذه الشاشة قيد التطوير")
    
    def show_settings(self):
        """الإعدادات"""
        messagebox.showinfo("الإعدادات", "هذه الشاشة قيد التطوير")
    
    def show_r_studio(self):
        """R Studio"""
        messagebox.showinfo("R Studio", "هذه الشاشة قيد التطوير")
    
    def show_tableau(self):
        """Tableau"""
        messagebox.showinfo("Tableau", "هذه الشاشة قيد التطوير")
    
    def show_powerbi(self):
        """Power BI"""
        messagebox.showinfo("Power BI", "هذه الشاشة قيد التطوير")
    
    def show_deployment(self):
        """النشر"""
        messagebox.showinfo("النشر", "هذه الشاشة قيد التطوير")
    
    def run(self):
        """تشغيل الواجهة"""
        self.root.mainloop()

def main():
    """الدالة الرئيسية"""
    app = MARKOGUI()
    app.run()

if __name__ == "__main__":
    main()
