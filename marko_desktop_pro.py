import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import pandas as pd
import sys
import os

# إضافة مسار النظام
sys.path.append('.')

class MARKODesktopPro:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("MARKO Professional - Desktop Edition")
        self.root.geometry("1000x700")
        self.root.configure(bg='#0a0a0a')
        
        self.df = None
        self.current_file = None
        
        # استيراد المكونات
        self.load_components()
        self.setup_ui()
    
    def load_components(self):
        """تحميل مكونات النظام"""
        self.components = {}
        
        try:
            from agent_layer.agent_core import ai_manager
            self.components['ai'] = ai_manager
        except:
            self.components['ai'] = None
        
        try:
            from tools_layer.multilingual_system import MarketingAgent
            self.components['marketing'] = MarketingAgent()
        except:
            self.components['marketing'] = None
    
    def setup_ui(self):
        """إعداد واجهة المستخدم"""
        # شريط القوائم
        menubar = tk.Menu(self.root, bg='#1a1a1a', fg='#00ff00')
        self.root.config(menu=menubar)
        
        # قائمة الملف
        file_menu = tk.Menu(menubar, tearoff=0, bg='#1a1a1a', fg='#00ff00')
        menubar.add_cascade(label="📁 ملف", menu=file_menu)
        file_menu.add_command(label="فتح CSV", command=self.open_csv)
        file_menu.add_command(label="حفظ", command=self.save_csv)
        file_menu.add_separator()
        file_menu.add_command(label="خروج", command=self.root.quit)
        
        # قائمة التحليل
        analysis_menu = tk.Menu(menubar, tearoff=0, bg='#1a1a1a', fg='#00ff00')
        menubar.add_cascade(label=" تحليل", menu=analysis_menu)
        analysis_menu.add_command(label="عرض البيانات", command=self.view_data)
        analysis_menu.add_command(label="إحصائيات", command=self.show_stats)
        analysis_menu.add_command(label="تحليل متقدم", command=self.advanced_analysis)
        
        # قائمة التقارير
        report_menu = tk.Menu(menubar, tearoff=0, bg='#1a1a1a', fg='#00ff00')
        menubar.add_cascade(label=" تقارير", menu=report_menu)
        report_menu.add_command(label="تقرير سريع", command=self.quick_report)
        report_menu.add_command(label="تصدير Tableau", command=self.export_tableau)
        report_menu.add_command(label="تصدير Power BI", command=self.export_powerbi)
        
        # قائمة الذكاء الاصطناعي
        if self.components.get('ai'):
            ai_menu = tk.Menu(menubar, tearoff=0, bg='#1a1a1a', fg='#00ff00')
            menubar.add_cascade(label=" ذكاء اصطناعي", menu=ai_menu)
            ai_menu.add_command(label="مساعد AI", command=self.open_ai_chat)
            ai_menu.add_command(label="تحليل ذكي", command=self.ai_analysis)
        
        # منطقة العمل الرئيسية
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # لوحة التحكم اليسرى
        left_panel = ttk.Frame(main_frame, width=200)
        left_panel.pack(side='left', fill='y', padx=(0, 10))
        
        # أزرار التحكم
        ttk.Button(left_panel, text=" فتح ملف", command=self.open_csv, width=20).pack(pady=5)
        ttk.Button(left_panel, text=" عرض البيانات", command=self.view_data, width=20).pack(pady=5)
        ttk.Button(left_panel, text=" إحصائيات", command=self.show_stats, width=20).pack(pady=5)
        ttk.Button(left_panel, text=" تحليل AI", command=self.ai_analysis, width=20).pack(pady=5)
        ttk.Button(left_panel, text=" تقرير", command=self.quick_report, width=20).pack(pady=5)
        ttk.Button(left_panel, text=" تسويق", command=self.show_marketing, width=20).pack(pady=5)
        
        # منطقة النتائج
        right_panel = ttk.Frame(main_frame)
        right_panel.pack(side='right', fill='both', expand=True)
        
        # علامات التبويب
        self.notebook = ttk.Notebook(right_panel)
        self.notebook.pack(fill='both', expand=True)
        
        # تبويب البيانات
        self.data_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.data_tab, text=" البيانات")
        
        self.data_text = scrolledtext.ScrolledText(self.data_tab, height=20, bg='#1a1a1a', fg='#00ff00')
        self.data_text.pack(fill='both', expand=True, padx=5, pady=5)
        
        # تبويب التحليل
        self.analysis_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.analysis_tab, text=" التحليل")
        
        self.analysis_text = scrolledtext.ScrolledText(self.analysis_tab, height=20, bg='#1a1a1a', fg='#00ff00')
        self.analysis_text.pack(fill='both', expand=True, padx=5, pady=5)
        
        # تبويب التقارير
        self.report_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.report_tab, text=" التقارير")
        
        self.report_text = scrolledtext.ScrolledText(self.report_tab, height=20, bg='#1a1a1a', fg='#00ff00')
        self.report_text.pack(fill='both', expand=True, padx=5, pady=5)
        
        # شريط الحالة
        self.status_bar = ttk.Label(self.root, text="جاهز", relief='sunken')
        self.status_bar.pack(side='bottom', fill='x')
    
    def open_csv(self):
        """فتح ملف CSV"""
        file = filedialog.askopenfilename(
            title="اختر ملف CSV",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if file:
            try:
                self.df = pd.read_csv(file)
                self.current_file = file
                
                # عرض المعلومات
                self.log_data(f" تم تحميل الملف: {os.path.basename(file)}")
                self.log_data(f" عدد الصفوف: {len(self.df)}")
                self.log_data(f" عدد الأعمدة: {len(self.df.columns)}")
                self.log_data(f" الأعمدة: {', '.join(self.df.columns.tolist())}")
                
                self.status_bar.config(text=f"محمول: {os.path.basename(file)}")
                
            except Exception as e:
                messagebox.showerror("خطأ", f"فشل تحميل الملف: {str(e)}")
    
    def view_data(self):
        """عرض البيانات"""
        if self.df is not None:
            self.log_data("\n البيانات (أول 20 صف):")
            self.log_data(str(self.df.head(20)))
        else:
            messagebox.showwarning("لا توجد بيانات", "يرجى فتح ملف CSV أولاً")
    
    def show_stats(self):
        """عرض الإحصائيات"""
        if self.df is not None:
            self.log_analysis("\n الإحصائيات الوصفية:")
            self.log_analysis(str(self.df.describe()))
            
            # معلومات إضافية
            self.log_analysis(f"\n معلومات البيانات:")
            self.log_analysis(f"القيم المفقودة: {self.df.isnull().sum().sum()}")
            self.log_analysis(f"أنواع البيانات: {self.df.dtypes.unique()}")
        else:
            messagebox.showwarning("لا توجد بيانات", "يرجى فتح ملف CSV أولاً")
    
    def advanced_analysis(self):
        """تحليل متقدم"""
        if self.df is not None:
            self.log_analysis("\n التحليل المتقدم:")
            
            # التحليلات الأساسية
            numeric_cols = self.df.select_dtypes(include=['number']).columns
            
            if len(numeric_cols) > 0:
                self.log_analysis(" الأعمدة الرقمية:")
                for col in numeric_cols:
                    self.log_analysis(f"  {col}: المتوسط = {self.df[col].mean():.2f}")
            
            # العلاقات
            if len(numeric_cols) >= 2:
                self.log_analysis("\n العلاقات (عينة):")
                correlation = self.df[numeric_cols[:3]].corr()
                self.log_analysis(str(correlation))
        else:
            messagebox.showwarning("لا توجد بيانات", "يرجى فتح ملف CSV أولاً")
    
    def ai_analysis(self):
        """تحليل بواسطة الذكاء الاصطناعي"""
        if self.components.get('ai') and self.df is not None:
            self.log_analysis("\n تحليل الذكاء الاصطناعي:")
            
            try:
                # تحليل باستخدام AI
                result = self.components['ai'].process_request('analyze', self.df)
                
                if result.get('success'):
                    summary = result.get('summary', {})
                    self.log_analysis(f" التحليل اكتمل:")
                    self.log_analysis(f"   الصفوف: {summary.get('rows', 'N/A')}")
                    self.log_analysis(f"   الأعمدة: {len(summary.get('columns', []))}")
                    
                    if 'patterns' in result:
                        patterns = result['patterns']
                        self.log_analysis(f"   الأنماط المكتشفة: {len(patterns)}")
                        
                        for pattern in patterns[:3]:
                            self.log_analysis(f"     - {pattern.get('type', 'نمط')}")
                else:
                    self.log_analysis(f" فشل التحليل: {result.get('error', 'غير معروف')}")
                    
            except Exception as e:
                self.log_analysis(f" خطأ في AI: {str(e)}")
        else:
            messagebox.showwarning("غير متوفر", "الذكاء الاصطناعي غير متوفر أو لا توجد بيانات")
    
    def quick_report(self):
        """تقرير سريع"""
        if self.df is not None:
            self.log_report("\n التقرير السريع:")
            self.log_report(f"تاريخ الإنشاء: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M')}")
            self.log_report(f"الملف: {self.current_file or 'غير محدد'}")
            self.log_report(f"حجم البيانات: {len(self.df)} صف × {len(self.df.columns)} عمود")
            
            # ملخص
            self.log_report("\n ملخص البيانات:")
            for col in self.df.columns[:5]:  # أول 5 أعمدة فقط
                dtype = self.df[col].dtype
                unique = self.df[col].nunique()
                self.log_report(f"  {col}: {dtype} ({unique} قيمة فريدة)")
        else:
            messagebox.showwarning("لا توجد بيانات", "يرجى فتح ملف CSV أولاً")
    
    def export_tableau(self):
        """تصدير لـ Tableau"""
        if self.df is not None:
            file = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[("CSV for Tableau", "*.csv")]
            )
            
            if file:
                try:
                    self.df.to_csv(file, index=False)
                    self.log_report(f" تم التصدير لـ Tableau: {file}")
                except Exception as e:
                    messagebox.showerror("خطأ", f"فشل التصدير: {str(e)}")
        else:
            messagebox.showwarning("لا توجد بيانات", "يرجى فتح ملف CSV أولاً")
    
    def export_powerbi(self):
        """تصدير لـ Power BI"""
        if self.df is not None:
            file = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[("CSV for Power BI", "*.csv")]
            )
            
            if file:
                try:
                    self.df.to_csv(file, index=False, encoding='utf-8-sig')
                    self.log_report(f" تم التصدير لـ Power BI: {file}")
                except Exception as e:
                    messagebox.showerror("خطأ", f"فشل التصدير: {str(e)}")
        else:
            messagebox.showwarning("لا توجد بيانات", "يرجى فتح ملف CSV أولاً")
    
    def show_marketing(self):
        """عرض عروض التسويق"""
        if self.components.get('marketing'):
            offers = self.components['marketing'].get_offers()
            
            self.log_report("\n عروض التسويق:")
            for i, offer in enumerate(offers[:3], 1):
                self.log_report(f"\nعرض #{i}:")
                self.log_report(f"  العنوان: {offer.get('title', 'بدون عنوان')}")
                self.log_report(f"  الجمهور: {offer.get('target_audience', 'غير محدد')}")
                if 'description' in offer:
                    self.log_report(f"  الوصف: {offer['description'][:100]}...")
        else:
            messagebox.showinfo("غير متوفر", "نظام التسويق غير متوفر")
    
    def open_ai_chat(self):
        """فتح نافذة محادثة AI"""
        if not self.components.get('ai'):
            messagebox.showinfo("غير متوفر", "الذكاء الاصطناعي غير متوفر")
            return
        
        chat_window = tk.Toplevel(self.root)
        chat_window.title("مساعد MARKO الذكي")
        chat_window.geometry("500x400")
        
        # منطقة الدردشة
        chat_text = scrolledtext.ScrolledText(chat_window, height=15, bg='#1a1a1a', fg='#00ff00')
        chat_text.pack(fill='both', expand=True, padx=10, pady=10)
        
        # إدخال الرسالة
        input_frame = ttk.Frame(chat_window)
        input_frame.pack(fill='x', padx=10, pady=5)
        
        entry = ttk.Entry(input_frame)
        entry.pack(side='left', fill='x', expand=True, padx=(0, 5))
        
        def send_message():
            user_msg = entry.get().strip()
            if user_msg:
                chat_text.insert('end', f"أنت: {user_msg}\n", 'user')
                entry.delete(0, 'end')
                
                try:
                    response = self.components['ai'].process_request('chat', user_msg)
                    chat_text.insert('end', f"المساعد: {response['message']}\n\n", 'assistant')
                except Exception as e:
                    chat_text.insert('end', f"خطأ: {str(e)}\n\n", 'error')
                
                chat_text.see('end')
        
        ttk.Button(input_frame, text="إرسال", command=send_message).pack(side='right')
        
        # إضافة ألوان للنصوص
        chat_text.tag_config('user', foreground='#00aaff')
        chat_text.tag_config('assistant', foreground='#00ff00')
        chat_text.tag_config('error', foreground='#ff0000')
        
        # التركيز على الإدخال
        entry.focus()
    
    def save_csv(self):
        """حفظ البيانات"""
        if self.df is not None:
            file = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[("CSV files", "*.csv")]
            )
            
            if file:
                try:
                    self.df.to_csv(file, index=False)
                    self.status_bar.config(text=f"محفوظ: {os.path.basename(file)}")
                    messagebox.showinfo("نجاح", "تم حفظ الملف بنجاح")
                except Exception as e:
                    messagebox.showerror("خطأ", f"فشل الحفظ: {str(e)}")
        else:
            messagebox.showwarning("لا توجد بيانات", "لا توجد بيانات للحفظ")
    
    def log_data(self, message):
        """تسجيل في تبويب البيانات"""
        self.data_text.insert('end', message + '\n')
        self.data_text.see('end')
    
    def log_analysis(self, message):
        """تسجيل في تبويب التحليل"""
        self.analysis_text.insert('end', message + '\n')
        self.analysis_text.see('end')
    
    def log_report(self, message):
        """تسجيل في تبويب التقارير"""
        self.report_text.insert('end', message + '\n')
        self.report_text.see('end')
    
    def run(self):
        """تشغيل التطبيق"""
        self.root.mainloop()

# تشغيل التطبيق
if __name__ == "__main__":
    app = MARKODesktopPro()
    app.run()
