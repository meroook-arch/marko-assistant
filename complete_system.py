# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import plotly.graph_objects as go
import json, os, sys
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

sys.path.append('.')

# ===== ????? ????????? =====
MATRIX_BG = '#000000'
MATRIX_FG = '#00FF00'
MATRIX_ACCENT = '#00AA00'
MATRIX_HIGHLIGHT = '#00FF88'

# ===== ????? ???????? =====
COMPONENTS = {}

try:
    from agent_layer.agent_core import ai_manager
    COMPONENTS['ai'] = ai_manager
except:
    COMPONENTS['ai'] = None

try:
    from tools_layer.multilingual_system import MarketingAgent
    COMPONENTS['marketing'] = MarketingAgent()
except:
    COMPONENTS['marketing'] = None

try:
    from tools_layer.tableau_connector import export_to_tableau
    COMPONENTS['tableau'] = export_to_tableau
except:
    COMPONENTS['tableau'] = None

try:
    from tools_layer.powerbi_connector import export_to_powerbi
    COMPONENTS['powerbi'] = export_to_powerbi
except:
    COMPONENTS['powerbi'] = None

# ===== ??????? ??????? =====
class CompleteSystem:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("MARKO COMPLETE SYSTEM")
        self.root.geometry("1400x900")
        self.root.configure(bg=MATRIX_BG)
        
        self.df = None
        self.current_file = None
        
        self.setup_complete_ui()
    
    def setup_complete_ui(self):
        # ===== ?????? ?????? =====
        top_frame = tk.Frame(self.root, bg=MATRIX_BG, height=50)
        top_frame.pack(fill='x', pady=5)
        top_frame.pack_propagate(False)
        
        tk.Label(top_frame, text="?? MARKO PROFESSIONAL ANALYTICS", 
                bg=MATRIX_BG, fg=MATRIX_HIGHLIGHT,
                font=('Courier', 16, 'bold')).pack(side='left', padx=20)
        
        # ===== ????? ????? ???????? =====
        main_paned = tk.PanedWindow(self.root, orient='horizontal', bg=MATRIX_BG)
        main_paned.pack(fill='both', expand=True, padx=10, pady=10)
        
        # ===== ?????? ??????? =====
        sidebar = tk.Frame(main_paned, width=250, bg=MATRIX_BG)
        
        # ????? ?????? ???????
        sections = [
            ("?? DATA IMPORT", [
                ("CSV File", self.load_csv),
                ("Excel File", self.load_excel),
                ("JSON File", self.load_json),
                ("Sample Data", self.load_sample)
            ]),
            ("?? ANALYSIS", [
                ("Full Analysis", self.full_analysis),
                ("Quick Stats", self.quick_stats),
                ("Data Cleaning", self.data_cleaning),
                ("Pattern Detection", self.pattern_detection)
            ]),
            ("?? VISUALIZATION", [
                ("Bar Chart", self.create_bar_chart),
                ("Line Chart", self.create_line_chart),
                ("Pie Chart", self.create_pie_chart),
                ("Scatter Plot", self.create_scatter)
            ]),
            ("?? AI & TOOLS", [
                ("AI Assistant", self.open_ai_assistant),
                ("Marketing Offers", self.show_marketing),
                ("Tableau Export", self.export_tableau),
                ("Power BI Export", self.export_powerbi)
            ]),
            ("?? REPORTS", [
                ("Quick Report", self.generate_report),
                ("Export PDF", self.export_pdf),
                ("Export HTML", self.export_html),
                ("Dashboard", self.create_dashboard)
            ])
        ]
        
        for section_title, buttons in sections:
            section_frame = tk.Frame(sidebar, bg=MATRIX_BG)
            section_frame.pack(fill='x', padx=10, pady=(15, 5))
            
            tk.Label(section_frame, text=section_title, 
                    bg=MATRIX_BG, fg=MATRIX_ACCENT,
                    font=('Courier', 10, 'bold')).pack(anchor='w')
            
            for btn_text, btn_command in buttons:
                btn = tk.Button(section_frame, text=btn_text, command=btn_command,
                              bg=MATRIX_BG, fg=MATRIX_FG,
                              font=('Courier', 9),
                              relief='flat', anchor='w',
                              width=20)
                btn.pack(pady=2)
                btn.bind("<Enter>", lambda e, b=btn: b.config(bg=MATRIX_ACCENT, fg=MATRIX_BG))
                btn.bind("<Leave>", lambda e, b=btn: b.config(bg=MATRIX_BG, fg=MATRIX_FG))
        
        main_paned.add(sidebar)
        
        # ===== ????? ??????? ??????? =====
        content_frame = tk.Frame(main_paned, bg=MATRIX_BG)
        
        # ?????? ???????
        self.notebook = ttk.Notebook(content_frame)
        self.notebook.pack(fill='both', expand=True)
        
        style = ttk.Style()
        style.configure("TNotebook", background=MATRIX_BG)
        style.configure("TNotebook.Tab", background=MATRIX_BG, foreground=MATRIX_FG)
        
        # ????? ????????
        self.data_tab = tk.Frame(self.notebook, bg=MATRIX_BG)
        self.notebook.add(self.data_tab, text="?? DATA")
        
        self.data_text = scrolledtext.ScrolledText(self.data_tab, 
                                                  bg=MATRIX_BG, fg=MATRIX_FG,
                                                  font=('Courier', 9),
                                                  insertbackground=MATRIX_FG)
        self.data_text.pack(fill='both', expand=True, padx=5, pady=5)
        
        # ????? ???????
        self.analysis_tab = tk.Frame(self.notebook, bg=MATRIX_BG)
        self.notebook.add(self.analysis_tab, text="?? ANALYSIS")
        
        self.analysis_text = scrolledtext.ScrolledText(self.analysis_tab,
                                                      bg=MATRIX_BG, fg=MATRIX_FG,
                                                      font=('Courier', 9))
        self.analysis_text.pack(fill='both', expand=True, padx=5, pady=5)
        
        # ????? ?????? ????????
        self.chart_tab = tk.Frame(self.notebook, bg=MATRIX_BG)
        self.notebook.add(self.chart_tab, text="?? CHARTS")
        
        self.chart_frame = tk.Frame(self.chart_tab, bg=MATRIX_BG)
        self.chart_frame.pack(fill='both', expand=True, padx=5, pady=5)
        
        # ????? ????????
        self.report_tab = tk.Frame(self.notebook, bg=MATRIX_BG)
        self.notebook.add(self.report_tab, text="?? REPORTS")
        
        self.report_text = scrolledtext.ScrolledText(self.report_tab,
                                                    bg=MATRIX_BG, fg=MATRIX_FG,
                                                    font=('Courier', 9))
        self.report_text.pack(fill='both', expand=True, padx=5, pady=5)
        
        # ????? AI
        self.ai_tab = tk.Frame(self.notebook, bg=MATRIX_BG)
        self.notebook.add(self.ai_tab, text="?? AI ASSISTANT")
        
        self.ai_text = scrolledtext.ScrolledText(self.ai_tab,
                                                bg=MATRIX_BG, fg=MATRIX_FG,
                                                font=('Courier', 9))
        self.ai_text.pack(fill='both', expand=True, padx=5, pady=5)
        
        ai_input_frame = tk.Frame(self.ai_tab, bg=MATRIX_BG)
        ai_input_frame.pack(fill='x', padx=5, pady=5)
        
        self.ai_entry = tk.Entry(ai_input_frame, bg=MATRIX_BG, fg=MATRIX_FG,
                                insertbackground=MATRIX_FG, font=('Courier', 10))
        self.ai_entry.pack(side='left', fill='x', expand=True, padx=(0, 5))
        self.ai_entry.bind('<Return>', lambda e: self.process_ai_query())
        
        tk.Button(ai_input_frame, text="Ask", command=self.process_ai_query,
                 bg=MATRIX_ACCENT, fg=MATRIX_BG,
                 font=('Courier', 9, 'bold')).pack(side='right')
        
        main_paned.add(content_frame)
        
        # ===== ???? ?????? =====
        status_frame = tk.Frame(self.root, bg=MATRIX_BG, height=30)
        status_frame.pack(fill='x', side='bottom')
        status_frame.pack_propagate(False)
        
        self.status_label = tk.Label(status_frame, text="System Ready | Load data to begin",
                                    bg=MATRIX_BG, fg=MATRIX_FG,
                                    font=('Courier', 9))
        self.status_label.pack(side='left', padx=10)
        
        # ?????? ??????
        indicators_frame = tk.Frame(status_frame, bg=MATRIX_BG)
        indicators_frame.pack(side='right', padx=10)
        
        self.ai_indicator = tk.Label(indicators_frame, text="?? AI: " + 
                                    ("ONLINE" if COMPONENTS.get('ai') else "OFFLINE"),
                                    bg=MATRIX_BG, 
                                    fg=MATRIX_HIGHLIGHT if COMPONENTS.get('ai') else '#FF0000',
                                    font=('Courier', 8))
        self.ai_indicator.pack(side='left', padx=5)
        
        self.data_indicator = tk.Label(indicators_frame, text="?? DATA: NONE",
                                      bg=MATRIX_BG, fg=MATRIX_FG,
                                      font=('Courier', 8))
        self.data_indicator.pack(side='left', padx=5)
    
    # ===== ????? ????? ???????? =====
    def load_csv(self):
        file = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
        if file:
            self.df = pd.read_csv(file)
            self.current_file = file
            self.update_status(f"CSV Loaded: {os.path.basename(file)}")
            self.show_data_preview()
    
    def load_excel(self):
        file = filedialog.askopenfilename(filetypes=[("Excel files", "*.xlsx *.xls")])
        if file:
            self.df = pd.read_excel(file)
            self.current_file = file
            self.update_status(f"Excel Loaded: {os.path.basename(file)}")
            self.show_data_preview()
    
    def load_json(self):
        file = filedialog.askopenfilename(filetypes=[("JSON files", "*.json")])
        if file:
            with open(file, 'r') as f:
                data = json.load(f)
            self.df = pd.json_normalize(data)
            self.current_file = file
            self.update_status(f"JSON Loaded: {os.path.basename(file)}")
            self.show_data_preview()
    
    def load_sample(self):
        # ?????? ????
        self.df = pd.DataFrame({
            'Date': pd.date_range('2024-01-01', periods=100),
            'Sales': np.random.randint(100, 1000, 100),
            'Customers': np.random.randint(10, 100, 100),
            'Product': np.random.choice(['A', 'B', 'C', 'D'], 100),
            'Region': np.random.choice(['North', 'South', 'East', 'West'], 100),
            'Profit': np.random.uniform(50, 500, 100)
        })
        self.current_file = "Sample Data"
        self.update_status("Sample Data Loaded")
        self.show_data_preview()
    
    def show_data_preview(self):
        if self.df is not None:
            self.data_text.delete(1.0, tk.END)
            self.data_text.insert(tk.END, "?? DATA PREVIEW:\n")
            self.data_text.insert(tk.END, "="*50 + "\n\n")
            self.data_text.insert(tk.END, f"File: {self.current_file}\n")
            self.data_text.insert(tk.END, f"Shape: {self.df.shape[0]} rows � {self.df.shape[1]} columns\n")
            self.data_text.insert(tk.END, f"Memory: {self.df.memory_usage(deep=True).sum() / 1024:.1f} KB\n")
            self.data_text.insert(tk.END, "\nFirst 10 rows:\n")
            self.data_text.insert(tk.END, str(self.df.head(len(df))))
            
            self.data_indicator.config(text=f"?? DATA: {self.df.shape[0]}�{self.df.shape[1]}")
    
    # ===== ????? ??????? =====
    def full_analysis(self):
        if self.df is None:
            self.show_warning("No data loaded")
            return
        
        self.analysis_text.delete(1.0, tk.END)
        self.analysis_text.insert(tk.END, "?? COMPREHENSIVE ANALYSIS\n")
        self.analysis_text.insert(tk.END, "="*60 + "\n\n")
        
        # 1. Basic Info
        self.analysis_text.insert(tk.END, "1. BASIC INFORMATION:\n")
        self.analysis_text.insert(tk.END, f"   � Total Rows: {len(self.df):,}\n")
        self.analysis_text.insert(tk.END, f"   � Total Columns: {len(self.df.columns)}\n")
        self.analysis_text.insert(tk.END, f"   � Missing Values: {self.df.isnull().sum().sum():,}\n")
        self.analysis_text.insert(tk.END, f"   � Duplicate Rows: {self.df.duplicated().sum():,}\n")
        
        # 2. Column Analysis
        self.analysis_text.insert(tk.END, "\n2. COLUMN ANALYSIS:\n")
        for col in self.df.columns:
            dtype = self.df[col].dtype
            unique = self.df[col].nunique()
            nulls = self.df[col].isnull().sum()
            
            self.analysis_text.insert(tk.END, f"\n   {col}:\n")
            self.analysis_text.insert(tk.END, f"     � Type: {dtype}\n")
            self.analysis_text.insert(tk.END, f"     � Unique Values: {unique}\n")
            self.analysis_text.insert(tk.END, f"     � Null Values: {nulls}\n")
            
            if pd.api.types.is_numeric_dtype(self.df[col]):
                stats = self.df[col].describe()
                self.analysis_text.insert(tk.END, f"     � Min: {stats['min']:.2f}\n")
                self.analysis_text.insert(tk.END, f"     � Max: {stats['max']:.2f}\n")
                self.analysis_text.insert(tk.END, f"     � Mean: {stats['mean']:.2f}\n")
                self.analysis_text.insert(tk.END, f"     � Std: {stats['std']:.2f}\n")
        
        # 3. Statistical Summary
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 0:
            self.analysis_text.insert(tk.END, "\n3. STATISTICAL SUMMARY:\n")
            stats_df = self.df[numeric_cols].describe()
            self.analysis_text.insert(tk.END, str(stats_df.round(2)))
        
        self.update_status("Full analysis completed")
    
    def quick_stats(self):
        if self.df is None:
            self.show_warning("No data loaded")
            return
        
        self.analysis_text.delete(1.0, tk.END)
        self.analysis_text.insert(tk.END, "?? QUICK STATISTICS\n")
        self.analysis_text.insert(tk.END, "="*50 + "\n\n")
        
        # Basic stats
        self.analysis_text.insert(tk.END, f"Data Shape: {self.df.shape}\n\n")
        
        # Data Types
        self.analysis_text.insert(tk.END, "Data Types:\n")
        dtype_counts = self.df.dtypes.value_counts()
        for dtype, count in dtype_counts.items():
            self.analysis_text.insert(tk.END, f"  {dtype}: {count} columns\n")
        
        # Missing values
        missing = self.df.isnull().sum()
        if missing.sum() > 0:
            self.analysis_text.insert(tk.END, "\nMissing Values:\n")
            for col, count in missing[missing > 0].items():
                self.analysis_text.insert(tk.END, f"  {col}: {count}\n")
        
        self.update_status("Quick stats generated")
    
    def data_cleaning(self):
        if self.df is None:
            self.show_warning("No data loaded")
            return
        
        original_shape = self.df.shape
        cleaned_df = self.df.copy()
        
        # 1. Remove duplicates
        duplicates = cleaned_df.duplicated().sum()
        cleaned_df = cleaned_df.drop_duplicates()
        
        # 2. Fill missing values
        for col in cleaned_df.columns:
            if cleaned_df[col].isnull().any():
                if pd.api.types.is_numeric_dtype(cleaned_df[col]):
                    cleaned_df[col].fillna(cleaned_df[col].median(), inplace=True)
                else:
                    cleaned_df[col].fillna(cleaned_df[col].mode()[0] 
                                         if not cleaned_df[col].mode().empty 
                                         else "Unknown", inplace=True)
        
        # 3. Remove outliers (for numeric columns)
        numeric_cols = cleaned_df.select_dtypes(include=[np.number]).columns
        outliers_removed = 0
        
        for col in numeric_cols:
            Q1 = cleaned_df[col].quantile(0.25)
            Q3 = cleaned_df[col].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            outliers = ((cleaned_df[col] < lower_bound) | (cleaned_df[col] > upper_bound)).sum()
            outliers_removed += outliers
        
        self.analysis_text.delete(1.0, tk.END)
        self.analysis_text.insert(tk.END, "?? DATA CLEANING REPORT\n")
        self.analysis_text.insert(tk.END, "="*50 + "\n\n")
        self.analysis_text.insert(tk.END, f"Original Shape: {original_shape}\n")
        self.analysis_text.insert(tk.END, f"Duplicates Removed: {duplicates}\n")
        self.analysis_text.insert(tk.END, f"Outliers Detected: {outliers_removed}\n")
        self.analysis_text.insert(tk.END, f"Cleaned Shape: {cleaned_df.shape}\n")
        
        self.df = cleaned_df
        self.update_status(f"Data cleaned: {duplicates} duplicates removed")
    
    def pattern_detection(self):
        if self.df is None:
            self.show_warning("No data loaded")
            return
        
        self.analysis_text.delete(1.0, tk.END)
        self.analysis_text.insert(tk.END, "?? PATTERN DETECTION\n")
        self.analysis_text.insert(tk.END, "="*50 + "\n\n")
        
        patterns = []
        
        # Check for trends in numeric columns
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols[:3]:  # Check first 3 numeric columns
            if len(self.df) > 10:
                # Simple trend detection
                first_half = self.df[col].iloc[:len(self.df)//2].mean()
                second_half = self.df[col].iloc[len(self.df)//2:].mean()
                
                if second_half > first_half * 1.1:
                    patterns.append(f"?? {col}: Increasing trend detected")
                elif second_half < first_half * 0.9:
                    patterns.append(f"?? {col}: Decreasing trend detected")
        
        # Check for common values in categorical columns
        categorical_cols = self.df.select_dtypes(include=['object']).columns
        for col in categorical_cols[:3]:  # Check first 3 categorical columns
            top_value = self.df[col].value_counts().index[0] if not self.df[col].empty else None
            top_count = self.df[col].value_counts().iloc[0] if not self.df[col].empty else 0
            percentage = (top_count / len(self.df)) * 100
            
            if percentage > 50:
                patterns.append(f"?? {col}: '{top_value}' appears {percentage:.1f}% of the time")
        
        if patterns:
            for pattern in patterns:
                self.analysis_text.insert(tk.END, f"� {pattern}\n")
        else:
            self.analysis_text.insert(tk.END, "No significant patterns detected\n")
        
        self.update_status("Pattern detection completed")
    
    # ===== ????? ?????? ???????? =====
    def create_bar_chart(self):
        if self.df is None:
            self.show_warning("No data loaded")
            return
        
        # Clear previous chart
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        
        # Select column for bar chart
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        categorical_cols = self.df.select_dtypes(include=['object']).columns
        
        if len(categorical_cols) > 0 and len(numeric_cols) > 0:
            cat_col = categorical_cols[0]
            num_col = numeric_cols[0]
            
            # Create bar chart
            fig, ax = plt.subplots(figsize=(10, 6))
            bar_data = self.df.groupby(cat_col)[num_col].mean().sort_values(ascending=False).head(len(df))
            
            bars = ax.bar(range(len(bar_data)), bar_data.values, color=MATRIX_HIGHLIGHT)
            ax.set_xticks(range(len(bar_data)))
            ax.set_xticklabels(bar_data.index, rotation=45, ha='right')
            ax.set_xlabel(cat_col, color=MATRIX_FG)
            ax.set_ylabel(f'Average {num_col}', color=MATRIX_FG)
            ax.set_title(f'Bar Chart: {cat_col} vs {num_col}', color=MATRIX_FG)
            ax.tick_params(colors=MATRIX_FG)
            ax.set_facecolor(MATRIX_BG)
            fig.patch.set_facecolor(MATRIX_BG)
            
            # Embed in tkinter
            canvas = FigureCanvasTkAgg(fig, self.chart_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill='both', expand=True)
            
            self.update_status(f"Bar chart created: {cat_col} vs {num_col}")
        else:
            self.show_warning("Need both categorical and numeric columns for bar chart")
    
    def create_line_chart(self):
        if self.df is None:
            self.show_warning("No data loaded")
            return
        
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        
        if len(numeric_cols) >= 2:
            x_col = numeric_cols[0]
            y_col = numeric_cols[1]
            
            fig, ax = plt.subplots(figsize=(10, 6))
            ax.plot(self.df[x_col].values, self.df[y_col].values, 
                   color=MATRIX_HIGHLIGHT, linewidth=2, marker='o')
            ax.set_xlabel(x_col, color=MATRIX_FG)
            ax.set_ylabel(y_col, color=MATRIX_FG)
            ax.set_title(f'Line Chart: {x_col} vs {y_col}', color=MATRIX_FG)
            ax.tick_params(colors=MATRIX_FG)
            ax.set_facecolor(MATRIX_BG)
            fig.patch.set_facecolor(MATRIX_BG)
            
            canvas = FigureCanvasTkAgg(fig, self.chart_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill='both', expand=True)
            
            self.update_status(f"Line chart created: {x_col} vs {y_col}")
        else:
            self.show_warning("Need at least 2 numeric columns for line chart")
    
    def create_pie_chart(self):
        if self.df is None:
            self.show_warning("No data loaded")
            return
        
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        
        categorical_cols = self.df.select_dtypes(include=['object']).columns
        
        if len(categorical_cols) > 0:
            cat_col = categorical_cols[0]
            pie_data = self.df[cat_col].value_counts().head(8)
            
            colors = plt.cm.Set3(np.linspace(0, 1, len(pie_data)))
            
            fig, ax = plt.subplots(figsize=(8, 8))
            ax.pie(pie_data.values, labels=pie_data.index, autopct='%1.1f%%',
                  colors=colors, startangle=90)
            ax.set_title(f'Pie Chart: Distribution of {cat_col}', color=MATRIX_FG)
            
            canvas = FigureCanvasTkAgg(fig, self.chart_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill='both', expand=True)
            
            self.update_status(f"Pie chart created for {cat_col}")
        else:
            self.show_warning("Need categorical column for pie chart")
    
    def create_scatter(self):
        if self.df is None:
            self.show_warning("No data loaded")
            return
        
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        
        if len(numeric_cols) >= 2:
            x_col = numeric_cols[0]
            y_col = numeric_cols[1]
            
            fig, ax = plt.subplots(figsize=(10, 6))
            scatter = ax.scatter(self.df[x_col], self.df[y_col], 
                               c=self.df[numeric_cols[2]] if len(numeric_cols) >= 3 else 'blue',
                               cmap='viridis', alpha=0.6, s=100)
            ax.set_xlabel(x_col, color=MATRIX_FG)
            ax.set_ylabel(y_col, color=MATRIX_FG)
            ax.set_title(f'Scatter Plot: {x_col} vs {y_col}', color=MATRIX_FG)
            ax.tick_params(colors=MATRIX_FG)
            ax.set_facecolor(MATRIX_BG)
            fig.patch.set_facecolor(MATRIX_BG)
            
            if len(numeric_cols) >= 3:
                plt.colorbar(scatter, ax=ax)
            
            canvas = FigureCanvasTkAgg(fig, self.chart_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill='both', expand=True)
            
            self.update_status(f"Scatter plot created: {x_col} vs {y_col}")
        else:
            self.show_warning("Need at least 2 numeric columns for scatter plot")
    
    # ===== ????? AI ???????? =====
    def open_ai_assistant(self):
        self.notebook.select(self.ai_tab)
    
    def process_ai_query(self):
        if not COMPONENTS.get('ai'):
            self.ai_text.insert(tk.END, "\n? AI System is offline\n")
            return
        
        query = self.ai_entry.get().strip()
        if not query:
            return
        
        self.ai_text.insert(tk.END, f"\n?? You: {query}\n")
        self.ai_entry.delete(0, tk.END)
        
        try:
            response = COMPONENTS['ai'].process_request('chat', query)
            self.ai_text.insert(tk.END, f"?? AI: {response['message']}\n")
            
            if response.get('suggestions'):
                self.ai_text.insert(tk.END, "?? Suggestions:\n")
                for suggestion in response['suggestions']:
                    self.ai_text.insert(tk.END, f"  � {suggestion}\n")
        except Exception as e:
            self.ai_text.insert(tk.END, f"? AI Error: {str(e)}\n")
        
        self.ai_text.see(tk.END)
    
    def show_marketing(self):
        if not COMPONENTS.get('marketing'):
            self.report_text.delete(1.0, tk.END)
            self.report_text.insert(tk.END, "? Marketing system not available\n")
            return
        
        offers = COMPONENTS['marketing'].get_offers()
        
        self.report_text.delete(1.0, tk.END)
        self.report_text.insert(tk.END, "?? MARKETING OFFERS\n")
        self.report_text.insert(tk.END, "="*50 + "\n\n")
        
        for i, offer in enumerate(offers[:5], 1):
            self.report_text.insert(tk.END, f"?? Offer #{i}:\n")
            self.report_text.insert(tk.END, f"   Title: {offer.get('title', 'N/A')}\n")
            self.report_text.insert(tk.END, f"   Target: {offer.get('target_audience', 'N/A')}\n")
            self.report_text.insert(tk.END, f"   Description: {offer.get('description', 'N/A')}\n")
            self.report_text.insert(tk.END, "\n")
        
        self.update_status("Marketing offers displayed")
    
    def export_tableau(self):
        if not COMPONENTS.get('tableau'):
            self.show_warning("Tableau export not available")
            return
        
        if self.df is None:
            self.show_warning("No data to export")
            return
        
        file = filedialog.asksaveasfilename(
            defaultextension=".twb",
            filetypes=[("Tableau Workbook", "*.twb"), ("Tableau Data Source", "*.tds")]
        )
        
        if file:
            try:
                COMPONENTS['tableau'](self.df, file)
                self.update_status(f"Tableau export saved: {os.path.basename(file)}")
            except Exception as e:
                self.show_error(f"Tableau export failed: {str(e)}")
    
    def export_powerbi(self):
        if not COMPONENTS.get('powerbi'):
            self.show_warning("Power BI export not available")
            return
        
        if self.df is None:
            self.show_warning("No data to export")
            return
        
        file = filedialog.asksaveasfilename(
            defaultextension=".pbix",
            filetypes=[("Power BI Report", "*.pbix"), ("Power BI Template", "*.pbit")]
        )
        
        if file:
            try:
                COMPONENTS['powerbi'](self.df, file)
                self.update_status(f"Power BI export saved: {os.path.basename(file)}")
            except Exception as e:
                self.show_error(f"Power BI export failed: {str(e)}")
    
    # ===== ????? ???????? =====
    def generate_report(self):
        if self.df is None:
            self.show_warning("No data for report")
            return
        
        self.report_text.delete(1.0, tk.END)
        self.report_text.insert(tk.END, "?? COMPREHENSIVE REPORT\n")
        self.report_text.insert(tk.END, "="*60 + "\n\n")
        self.report_text.insert(tk.END, f"Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        self.report_text.insert(tk.END, f"Data Source: {self.current_file}\n\n")
        
        # 1. Executive Summary
        self.report_text.insert(tk.END, "1. EXECUTIVE SUMMARY\n")
        self.report_text.insert(tk.END, "-"*40 + "\n")
        self.report_text.insert(tk.END, f"� Total Records: {len(self.df):,}\n")
        self.report_text.insert(tk.END, f"� Total Variables: {len(self.df.columns)}\n")
        self.report_text.insert(tk.END, f"� Data Quality: {100 - (self.df.isnull().sum().sum() / self.df.size * 100):.1f}%\n\n")
        
        # 2. Key Findings
        self.report_text.insert(tk.END, "2. KEY FINDINGS\n")
        self.report_text.insert(tk.END, "-"*40 + "\n")
        
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 0:
            for col in numeric_cols[:3]:
                self.report_text.insert(tk.END, f"� {col}: Mean = {self.df[col].mean():.2f}, Range = {self.df[col].min():.2f} - {self.df[col].max():.2f}\n")
        
        self.report_text.insert(tk.END, "\n3. RECOMMENDATIONS\n")
        self.report_text.insert(tk.END, "-"*40 + "\n")
        self.report_text.insert(tk.END, "� Consider data cleaning for improved accuracy\n")
        self.report_text.insert(tk.END, "� Explore visualization for better insights\n")
        self.report_text.insert(tk.END, "� Regular data updates recommended\n")
        
        self.update_status("Report generated")
    
    def export_pdf(self):
        try:
            from reportlab.lib.pagesizes import letter
            from reportlab.pdfgen import canvas
            
            if self.df is None:
                self.show_warning("No data to export")
                return
            
            file = filedialog.asksaveasfilename(
                defaultextension=".pdf",
                filetypes=[("PDF files", "*.pdf")]
            )
            
            if file:
                c = canvas.Canvas(file, pagesize=letter)
                width, height = letter
                
                # Title
                c.setFont("Helvetica-Bold", 16)
                c.drawString(100, height - 100, "MARKO Analytics Report")
                c.setFont("Helvetica", 12)
                c.drawString(100, height - 130, f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                c.drawString(100, height - 150, f"Data Source: {self.current_file}")
                
                # Data summary
                c.drawString(100, height - 200, f"Total Records: {len(self.df):,}")
                c.drawString(100, height - 220, f"Total Columns: {len(self.df.columns)}")
                
                c.save()
                self.update_status(f"PDF exported: {os.path.basename(file)}")
                
        except ImportError:
            self.show_warning("PDF export requires reportlab library")
        except Exception as e:
            self.show_error(f"PDF export failed: {str(e)}")
    
    def export_html(self):
        if self.df is None:
            self.show_warning("No data to export")
            return
        
        file = filedialog.asksaveasfilename(
            defaultextension=".html",
            filetypes=[("HTML files", "*.html")]
        )
        
        if file:
            try:
                html_content = f"""
                <!DOCTYPE html>
                <html>
                <head>
                    <title>MARKO Analytics Report</title>
                    <style>
                        body {{ font-family: Arial, sans-serif; margin: 40px; }}
                        h1 {{ color: #333; }}
                        .summary {{ background: #f5f5f5; padding: 20px; border-radius: 5px; }}
                        table {{ border-collapse: collapse; width: 100%; margin-top: 20px; }}
                        th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
                        th {{ background-color: #4CAF50; color: white; }}
                    </style>
                </head>
                <body>
                    <h1>?? MARKO Analytics Report</h1>
                    <p>Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                    <p>Data Source: {self.current_file}</p>
                    
                    <div class="summary">
                        <h2>Executive Summary</h2>
                        <p>Total Records: {len(self.df):,}</p>
                        <p>Total Columns: {len(self.df.columns)}</p>
                        <p>Data Quality: {100 - (self.df.isnull().sum().sum() / self.df.size * 100):.1f}%</p>
                    </div>
                    
                    <h2>Data Preview</h2>
                    {self.df.head(20).to_html()}
                </body>
                </html>
                """
                
                with open(file, 'w', encoding='utf-8') as f:
                    f.write(html_content)
                
                self.update_status(f"HTML exported: {os.path.basename(file)}")
                
            except Exception as e:
                self.show_error(f"HTML export failed: {str(e)}")
    
    def create_dashboard(self):
        if self.df is None:
            self.show_warning("No data for dashboard")
            return
        
        # ????? ????? ???????
        dashboard_window = tk.Toplevel(self.root)
        dashboard_window.title("?? Interactive Dashboard")
        dashboard_window.geometry("1200x800")
        dashboard_window.configure(bg=MATRIX_BG)
        
        # ????? ?????????
        tk.Label(dashboard_window, text="?? INTERACTIVE DASHBOARD", 
                bg=MATRIX_BG, fg=MATRIX_HIGHLIGHT,
                font=('Courier', 16, 'bold')).pack(pady=20)
        
        # ???????? ?????
        stats_frame = tk.Frame(dashboard_window, bg=MATRIX_BG)
        stats_frame.pack(pady=20)
        
        stats = [
            ("Total Rows", len(self.df)),
            ("Total Columns", len(self.df.columns)),
            ("Numeric Columns", len(self.df.select_dtypes(include=[np.number]).columns)),
            ("Categorical Columns", len(self.df.select_dtypes(include=['object']).columns))
        ]
        
        for i, (label, value) in enumerate(stats):
            stat_frame = tk.Frame(stats_frame, bg=MATRIX_BG)
            stat_frame.grid(row=i//2, column=i%2, padx=20, pady=10)
            
            tk.Label(stat_frame, text=label, 
                    bg=MATRIX_BG, fg=MATRIX_FG,
                    font=('Courier', 10)).pack()
            tk.Label(stat_frame, text=str(value), 
                    bg=MATRIX_BG, fg=MATRIX_HIGHLIGHT,
                    font=('Courier', 14, 'bold')).pack()
        
        # ????? ??? ??? ???? ?????? ??????
        missing = self.df.isnull().sum().sum()
        if missing > 0:
            warning_frame = tk.Frame(dashboard_window, bg='#330000')
            warning_frame.pack(pady=20, padx=20, fill='x')
            
            tk.Label(warning_frame, text=f"?? WARNING: {missing} missing values detected", 
                    bg='#330000', fg='#FF0000',
                    font=('Courier', 12, 'bold')).pack(pady=10)
    
    # ===== ????? ???????? =====
    def update_status(self, message):
        self.status_label.config(text=message)
        self.root.update_idletasks()
    
    def show_warning(self, message):
        messagebox.showwarning("Warning", message)
    
    def show_error(self, message):
        messagebox.showerror("Error", message)
    
    def run(self):
        self.root.mainloop()

# ===== ????? ?????? =====
if __name__ == "__main__":
    app = CompleteSystem()
    app.run()
