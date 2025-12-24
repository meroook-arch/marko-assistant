import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import pandas as pd
import sys, os
sys.path.append('.')

# تحميل AI
try:
    from agent_layer.agent_core import ai_manager
    AI = ai_manager
except:
    AI = None

class ShortApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("MARKO Quick")
        self.root.geometry("800x600")
        self.df = None
        
        # واجهة بسيطة
        tk.Button(self.root, text="📁 Open CSV", command=self.open_csv).pack(pady=10)
        tk.Button(self.root, text="📊 Full Analysis", command=self.full_analysis).pack(pady=10)
        tk.Button(self.root, text="🤖 AI Help", command=self.ai_help).pack(pady=10)
        
        self.text = scrolledtext.ScrolledText(self.root, height=25)
        self.text.pack(pady=10, padx=10, fill='both', expand=True)
        
        self.root.mainloop()
    
    def open_csv(self):
        file = filedialog.askopenfilename(filetypes=[("CSV", "*.csv")])
        if file:
            self.df = pd.read_csv(file)
            self.log(f"✅ Loaded: {os.path.basename(file)}")
            self.log(f"📊 Rows: {len(self.df)}, Cols: {len(self.df.columns)}")
    
    def full_analysis(self):
        if self.df is None:
            messagebox.showwarning("No Data", "Open CSV first")
            return
        
        self.log("\n📈 FULL ANALYSIS:")
        
        # جميع الأعمدة
        for col in self.df.columns:
            dtype = self.df[col].dtype
            unique = self.df[col].nunique()
            nulls = self.df[col].isnull().sum()
            
            self.log(f"\n{col}:")
            self.log(f"  Type: {dtype}")
            self.log(f"  Unique: {unique}")
            self.log(f"  Nulls: {nulls}")
            
            if dtype in ['int64', 'float64']:
                self.log(f"  Min: {self.df[col].min():.2f}")
                self.log(f"  Max: {self.df[col].max():.2f}")
                self.log(f"  Mean: {self.df[col].mean():.2f}")
        
        # إحصائيات عامة
        self.log(f"\n📊 TOTAL: {len(self.df)} rows × {len(self.df.columns)} columns")
        self.log(f"📊 Null values: {self.df.isnull().sum().sum()}")
    
    def ai_help(self):
        if AI:
            self.log("\n🤖 AI Assistant:")
            response = AI.process_request('chat', 'Help analyze my data')
            self.log(f"AI: {response['message']}")
        else:
            self.log("\n❌ AI not available")
    
    def log(self, msg):
        self.text.insert('end', msg + '\n')
        self.text.see('end')

# تشغيل
if __name__ == "__main__":
    ShortApp()
