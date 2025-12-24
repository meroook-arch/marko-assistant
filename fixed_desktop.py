import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import pandas as pd
import os
import sys

# AI Agent
sys.path.append('.')
AI_AVAILABLE = False
try:
    from agent_layer.agent_core import ai_manager
    AI_AVAILABLE = True
except Exception as e:
    print(f"AI Load Error: {e}")

class FixedApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("MARKO Desktop")
        self.root.geometry("700x500")
        self.df = None
        self.setup_ui()
    
    def setup_ui(self):
        # أزرار
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text=" Open CSV", command=self.open_csv, width=15).pack(side="left", padx=2)
        tk.Button(btn_frame, text=" View Data", command=self.view_data, width=15).pack(side="left", padx=2)
        tk.Button(btn_frame, text=" Statistics", command=self.show_stats, width=15).pack(side="left", padx=2)
        
        if AI_AVAILABLE:
            tk.Button(btn_frame, text=" AI Help", command=self.ai_help, width=15).pack(side="left", padx=2)
        
        # منطقة النتائج
        self.text = scrolledtext.ScrolledText(self.root, height=20)
        self.text.pack(pady=10, padx=10, fill="both", expand=True)
        
        # حالة
        self.status = tk.Label(self.root, text="Ready", bd=1, relief="sunken", anchor="w")
        self.status.pack(side="bottom", fill="x")
    
    def open_csv(self):
        file = filedialog.askopenfilename(filetypes=[("CSV", "*.csv")])
        if file:
            try:
                self.df = pd.read_csv(file)
                self.log(f" Loaded: {os.path.basename(file)}")
                self.log(f" Rows: {len(self.df)}, Columns: {len(self.df.columns)}")
                self.status.config(text=f"Loaded: {os.path.basename(file)}")
            except Exception as e:
                messagebox.showerror("Error", str(e))
    
    def view_data(self):
        if self.df is not None:
            self.log("\n📋 Data Preview:")
            self.log(str(self.df.head()))
        else:
            messagebox.showwarning("No Data", "Open CSV first")
    
    def show_stats(self):
        if self.df is not None:
            self.log("\n Statistics:")
            self.log(str(self.df.describe()))
        else:
            messagebox.showwarning("No Data", "Open CSV first")
    
    def ai_help(self):
        if not AI_AVAILABLE:
            messagebox.showinfo("AI Offline", "AI system not available")
            return
        
        if self.df is not None:
            self.log("\n AI Assistant:")
            
            # سؤال بسيط بدلاً من تحليل كامل
            response = ai_manager.process_request('chat', 'Help me analyze my data')
            self.log(f"AI: {response['message']}")
            
            if response.get('suggestions'):
                self.log("Suggestions:")
                for suggestion in response['suggestions']:
                    self.log(f"   {suggestion}")
        else:
            messagebox.showwarning("No Data", "Open CSV first")
    
    def log(self, message):
        self.text.insert("end", message + "\n")
        self.text.see("end")
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = FixedApp()
    app.run()
