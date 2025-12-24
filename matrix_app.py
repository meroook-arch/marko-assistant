import tkinter as tk
from tkinter import filedialog, scrolledtext
import pandas as pd
import numpy as np
import sys, os
sys.path.append('.')

# ألوان الماتريكس فقط
MATRIX_BG = '#000000'
MATRIX_FG = '#00FF00'
MATRIX_ACCENT = '#00AA00'

# تحميل AI
try:
    from agent_layer.agent_core import ai_manager
    AI_READY = True
except:
    AI_READY = False

class MatrixApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("MARKO MATRIX")
        self.root.geometry("1200x800")
        self.root.configure(bg=MATRIX_BG)
        
        self.df = None
        self.setup_matrix_ui()
        
    def setup_matrix_ui(self):
        # شريط القوائم الماتريكس
        menubar = tk.Menu(self.root, bg=MATRIX_BG, fg=MATRIX_FG)
        self.root.config(menu=menubar)
        
        # ملف
        file_menu = tk.Menu(menubar, tearoff=0, bg=MATRIX_BG, fg=MATRIX_FG)
        menubar.add_cascade(label="FILE", menu=file_menu)
        file_menu.add_command(label="OPEN CSV", command=self.open_csv)
        file_menu.add_command(label="SAVE", command=self.save_csv)
        file_menu.add_separator()
        file_menu.add_command(label="EXIT", command=self.root.quit)
        
        # تحليل
        analysis_menu = tk.Menu(menubar, tearoff=0, bg=MATRIX_BG, fg=MATRIX_FG)
        menubar.add_cascade(label="ANALYSIS", menu=analysis_menu)
        analysis_menu.add_command(label="FULL DEEP ANALYSIS", command=self.deep_analysis)
        analysis_menu.add_command(label="DATA CLEANING", command=self.deep_cleaning)
        analysis_menu.add_command(label="SQL ANALYSIS", command=self.sql_analysis)
        analysis_menu.add_command(label="R-STYLE ANALYSIS", command=self.r_analysis)
        
        # ذكاء اصطناعي
        ai_menu = tk.Menu(menubar, tearoff=0, bg=MATRIX_BG, fg=MATRIX_FG)
        menubar.add_cascade(label="AI", menu=ai_menu)
        ai_menu.add_command(label="AI DEEP ANALYZE", command=self.ai_deep_analyze)
        ai_menu.add_command(label="AI CLEANING ADVICE", command=self.ai_cleaning_advice)
        
        # لوحة التحكم
        control_frame = tk.Frame(self.root, bg=MATRIX_BG)
        control_frame.pack(pady=10)
        
        # أزرار الماتريكس
        buttons = [
            ("📁 LOAD CSV", self.open_csv),
            ("📊 FULL ANALYSIS", self.deep_analysis),
            ("🧹 DEEP CLEAN", self.deep_cleaning),
            ("🗃️ SQL MODE", self.sql_analysis),
            ("📈 R MODE", self.r_analysis),
            ("🤖 AI ANALYZE", self.ai_deep_analyze)
        ]
        
        for text, cmd in buttons:
            btn = tk.Button(control_frame, text=text, command=cmd, 
                          bg=MATRIX_BG, fg=MATRIX_FG,
                          font=('Courier', 10, 'bold'),
                          relief='raised', bd=2)
            btn.pack(side='left', padx=5)
            btn.config(activebackground=MATRIX_ACCENT, activeforeground=MATRIX_BG)
        
        # منطقة النتائج الماتريكس
        self.text = scrolledtext.ScrolledText(self.root, 
                                            bg=MATRIX_BG, 
                                            fg=MATRIX_FG,
                                            insertbackground=MATRIX_FG,
                                            font=('Courier', 9),
                                            relief='sunken',
                                            bd=3)
        self.text.pack(pady=10, padx=10, fill='both', expand=True)
        
        # شريط الحالة
        self.status = tk.Label(self.root, text="MATRIX SYSTEM READY", 
                              bg=MATRIX_BG, fg=MATRIX_ACCENT,
                              font=('Courier', 10, 'bold'))
        self.status.pack(side='bottom', fill='x')
        
    def open_csv(self):
        file = filedialog.askopenfilename(filetypes=[("CSV", "*.csv")])
        if file:
            self.df = pd.read_csv(file)
            self.matrix_log(f"✅ LOADED: {os.path.basename(file)}")
            self.matrix_log(f"📊 ROWS: {len(self.df)} | COLS: {len(self.df.columns)}")
            self.status.config(text=f"LOADED: {os.path.basename(file)}")
    
    def deep_analysis(self):
        if self.df is None:
            self.matrix_log("❌ NO DATA LOADED")
            return
        
        self.matrix_log("\n" + "="*60)
        self.matrix_log("📊 DEEP FULL ANALYSIS")
        self.matrix_log("="*60)
        
        # 1. التحليل الأساسي
        self.matrix_log(f"\n📈 DATA SHAPE: {self.df.shape[0]} rows × {self.df.shape[1]} columns")
        self.matrix_log(f"📊 TOTAL CELLS: {self.df.size}")
        
        # 2. جميع الأعمدة بالتفصيل
        for idx, col in enumerate(self.df.columns, 1):
            self.matrix_log(f"\n🔍 COLUMN {idx}/{len(self.df.columns)}: {col}")
            self.matrix_log(f"   TYPE: {self.df[col].dtype}")
            self.matrix_log(f"   UNIQUE VALUES: {self.df[col].nunique()}")
            self.matrix_log(f"   NULL VALUES: {self.df[col].isnull().sum()}")
            
            if pd.api.types.is_numeric_dtype(self.df[col]):
                col_data = self.df[col].dropna()
                if len(col_data) > 0:
                    self.matrix_log(f"   MIN: {col_data.min():.4f}")
                    self.matrix_log(f"   MAX: {col_data.max():.4f}")
                    self.matrix_log(f"   MEAN: {col_data.mean():.4f}")
                    self.matrix_log(f"   STD: {col_data.std():.4f}")
                    self.matrix_log(f"   MEDIAN: {col_data.median():.4f}")
            
            elif pd.api.types.is_string_dtype(self.df[col]):
                top_values = self.df[col].value_counts().head(3)
                for val, count in top_values.items():
                    self.matrix_log(f"   TOP: '{val}' ({count} times)")
        
        # 3. التحليل الإحصائي المتقدم
        self.matrix_log("\n" + "="*60)
        self.matrix_log("📈 ADVANCED STATISTICAL ANALYSIS")
        self.matrix_log("="*60)
        
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 0:
            self.matrix_log("\n🔢 NUMERIC COLUMNS ANALYSIS:")
            stats = self.df[numeric_cols].describe(percentiles=[.25, .5, .75])
            self.matrix_log(str(stats))
            
            # الارتباط
            if len(numeric_cols) > 1:
                self.matrix_log("\n📊 CORRELATION MATRIX:")
                corr = self.df[numeric_cols].corr()
                self.matrix_log(str(corr.round(3)))
    
    def deep_cleaning(self):
        if self.df is None:
            self.matrix_log("❌ NO DATA TO CLEAN")
            return
        
        self.matrix_log("\n" + "="*60)
        self.matrix_log("🧹 DEEP DATA CLEANING REPORT")
        self.matrix_log("="*60)
        
        original_rows = len(self.df)
        original_cols = len(self.df.columns)
        
        # 1. القيم المفقودة
        missing_before = self.df.isnull().sum().sum()
        self.matrix_log(f"\n📊 MISSING VALUES: {missing_before}")
        
        if missing_before > 0:
            # خيارات التنظيف
            self.matrix_log("\n🧹 CLEANING OPTIONS:")
            self.matrix_log("   1. Remove rows with any missing values")
            self.matrix_log("   2. Fill numeric with median")
            self.matrix_log("   3. Fill categorical with mode")
            
            # تطبيق التنظيف
            for col in self.df.columns:
                if self.df[col].isnull().any():
                    if pd.api.types.is_numeric_dtype(self.df[col]):
                        median_val = self.df[col].median()
                        self.df[col].fillna(median_val, inplace=True)
                        self.matrix_log(f"   ✅ Filled {col} with median: {median_val:.2f}")
                    else:
                        mode_val = self.df[col].mode()[0] if not self.df[col].mode().empty else 'UNKNOWN'
                        self.df[col].fillna(mode_val, inplace=True)
                        self.matrix_log(f"   ✅ Filled {col} with mode: {mode_val}")
        
        # 2. التكرارات
        duplicates = self.df.duplicated().sum()
        self.matrix_log(f"\n📊 DUPLICATE ROWS: {duplicates}")
        if duplicates > 0:
            self.df.drop_duplicates(inplace=True)
            self.matrix_log(f"   ✅ Removed {duplicates} duplicate rows")
        
        # 3. القيم المتطرفة
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        outliers_count = 0
        for col in numeric_cols:
            q1 = self.df[col].quantile(0.25)
            q3 = self.df[col].quantile(0.75)
            iqr = q3 - q1
            outliers = ((self.df[col] < (q1 - 1.5 * iqr)) | (self.df[col] > (q3 + 1.5 * iqr))).sum()
            if outliers > 0:
                self.matrix_log(f"   ⚠️ Outliers in {col}: {outliers}")
                outliers_count += outliers
        
        # النتيجة
        self.matrix_log("\n" + "="*60)
        self.matrix_log("🧹 CLEANING COMPLETE")
        self.matrix_log(f"   Original: {original_rows} rows, {original_cols} cols")
        self.matrix_log(f"   Current: {len(self.df)} rows, {len(self.df.columns)} cols")
        self.matrix_log(f"   Removed: {original_rows - len(self.df)} rows")
        self.matrix_log(f"   Missing values fixed: {missing_before}")
        self.status.config(text="DATA CLEANED")
    
    def sql_analysis(self):
        if self.df is None:
            self.matrix_log("❌ NO DATA FOR SQL ANALYSIS")
            return
        
        self.matrix_log("\n" + "="*60)
        self.matrix_log("🗃️ SQL-STYLE ANALYSIS")
        self.matrix_log("="*60)
        
        # 1. SELECT
        self.matrix_log("\n🔍 SELECT * LIMIT 10:")
        self.matrix_log(str(self.df.head(10)))
        
        # 2. GROUP BY
        categorical_cols = self.df.select_dtypes(include=['object']).columns
        if len(categorical_cols) > 0:
            sample_col = categorical_cols[0]
            numeric_cols = self.df.select_dtypes(include=[np.number]).columns
            
            if len(numeric_cols) > 0:
                sample_num_col = numeric_cols[0]
                self.matrix_log(f"\n📊 GROUP BY {sample_col}, AVG({sample_num_col}):")
                grouped = self.df.groupby(sample_col)[sample_num_col].mean()
                self.matrix_log(str(grouped.round(2)))
        
        # 3. WHERE/Filter
        if len(self.df.columns) >= 2:
            col1 = self.df.columns[0]
            if pd.api.types.is_numeric_dtype(self.df[col1]):
                median_val = self.df[col1].median()
                self.matrix_log(f"\n🔍 WHERE {col1} > {median_val:.2f}:")
                filtered = self.df[self.df[col1] > median_val]
                self.matrix_log(f"   Found {len(filtered)} rows")
    
    def r_analysis(self):
        if self.df is None:
            self.matrix_log("❌ NO DATA FOR R ANALYSIS")
            return
        
        self.matrix_log("\n" + "="*60)
        self.matrix_log("📈 R-STYLE STATISTICAL ANALYSIS")
        self.matrix_log("="*60)
        
        # تحليل R-style
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        
        if len(numeric_cols) > 0:
            # Summary مثل R
            self.matrix_log("\n📊 summary():")
            for col in numeric_cols[:3]:  # أول 3 أعمدة فقط
                data = self.df[col].dropna()
                self.matrix_log(f"\n{col}:")
                self.matrix_log(f"   Min:    {data.min():.4f}")
                self.matrix_log(f"   1st Qu: {data.quantile(0.25):.4f}")
                self.matrix_log(f"   Median: {data.median():.4f}")
                self.matrix_log(f"   Mean:   {data.mean():.4f}")
                self.matrix_log(f"   3rd Qu: {data.quantile(0.75):.4f}")
                self.matrix_log(f"   Max:    {data.max():.4f}")
            
            # lm() simulation
            if len(numeric_cols) >= 2:
                self.matrix_log("\n📈 lm() LINEAR REGRESSION SIMULATION:")
                x_col = numeric_cols[0]
                y_col = numeric_cols[1]
                
                from scipy import stats
                slope, intercept, r_value, p_value, std_err = stats.linregress(
                    self.df[x_col].dropna(), 
                    self.df[y_col].dropna()
                )
                
                self.matrix_log(f"   Model: {y_col} ~ {x_col}")
                self.matrix_log(f"   Slope: {slope:.4f}")
                self.matrix_log(f"   Intercept: {intercept:.4f}")
                self.matrix_log(f"   R-squared: {r_value**2:.4f}")
                self.matrix_log(f"   p-value: {p_value:.4f}")
    
    def ai_deep_analyze(self):
        if not AI_READY:
            self.matrix_log("❌ AI SYSTEM OFFLINE")
            return
        
        if self.df is None:
            self.matrix_log("❌ NO DATA FOR AI ANALYSIS")
            return
        
        self.matrix_log("\n" + "="*60)
        self.matrix_log("🤖 AI DEEP ANALYSIS")
        self.matrix_log("="*60)
        
        try:
            # استخدام AI للتحليل
            result = ai_manager.process_request('analyze', self.df)
            
            if result.get('success'):
                self.matrix_log("✅ AI ANALYSIS COMPLETE")
                
                if 'summary' in result:
                    summary = result['summary']
                    self.matrix_log(f"📊 Data Shape: {summary.get('rows', 'N/A')} × {len(summary.get('columns', []))}")
                
                if 'patterns' in result:
                    patterns = result['patterns']
                    self.matrix_log(f"🔍 Patterns Found: {len(patterns)}")
                    for pattern in patterns[:5]:
                        self.matrix_log(f"   • {pattern.get('type', 'Pattern')}: {pattern}")
            else:
                self.matrix_log(f"❌ AI FAILED: {result.get('error', 'Unknown')}")
                
        except Exception as e:
            self.matrix_log(f"❌ AI ERROR: {str(e)}")
    
    def ai_cleaning_advice(self):
        if not AI_READY:
            self.matrix_log("❌ AI SYSTEM OFFLINE")
            return
        
        self.matrix_log("\n🤖 AI CLEANING ADVICE:")
        response = ai_manager.process_request('chat', 'Give me data cleaning advice')
        self.matrix_log(f"AI: {response['message']}")
        
        if response.get('suggestions'):
            self.matrix_log("Suggestions:")
            for suggestion in response['suggestions']:
                self.matrix_log(f"   • {suggestion}")
    
    def save_csv(self):
        if self.df is None:
            self.matrix_log("❌ NO DATA TO SAVE")
            return
        
        file = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV", "*.csv")]
        )
        
        if file:
            self.df.to_csv(file, index=False)
            self.matrix_log(f"💾 SAVED TO: {file}")
            self.status.config(text=f"SAVED: {os.path.basename(file)}")
    
    def matrix_log(self, message):
        """تسجيل برسالة ماتريكس"""
        self.text.insert('end', message + '\n')
        self.text.see('end')
        self.text.update_idletasks()

# تشغيل التطبيق
if __name__ == "__main__":
    app = MatrixApp()
    app.root.mainloop()
