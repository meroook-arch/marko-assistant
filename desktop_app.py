import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk
import pandas as pd
import os

class BetterApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("MARKO Desktop")
        self.root.geometry("700x500")
        self.df = None
        
        self.setup_ui()
    
    def setup_ui(self):
        # شريط القوائم
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Open CSV", command=self.open_csv)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # أزرار رئيسية
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="📁 Open CSV", command=self.open_csv, width=15).pack(side="left", padx=5)
        tk.Button(btn_frame, text=" View Data", command=self.view_data, width=15).pack(side="left", padx=5)
        tk.Button(btn_frame, text=" Statistics", command=self.show_stats, width=15).pack(side="left", padx=5)
        tk.Button(btn_frame, text="💾 Save", command=self.save_data, width=15).pack(side="left", padx=5)
        
        # منطقة النتائج
        self.text = scrolledtext.ScrolledText(self.root, height=20, width=80)
        self.text.pack(pady=10, padx=10, fill="both", expand=True)
        
        # حالة
        self.status = tk.Label(self.root, text="Ready", bd=1, relief="sunken", anchor="w")
        self.status.pack(side="bottom", fill="x")
    
    def open_csv(self):
        file = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv"), ("All files", "*.*")])
        if file:
            try:
                self.df = pd.read_csv(file)
                self.log(f" Loaded: {os.path.basename(file)}")
                self.log(f" Shape: {self.df.shape[0]} rows, {self.df.shape[1]} columns")
                self.status.config(text=f"Loaded: {os.path.basename(file)}")
            except Exception as e:
                messagebox.showerror("Error", f"Cannot load file: {e}")
    
    def view_data(self):
        if self.df is not None:
            self.log("\n Data Preview:")
            self.log(str(self.df.head(10)))
        else:
            messagebox.showwarning("No Data", "Please open a CSV file first")
    
    def show_stats(self):
        if self.df is not None:
            self.log("\n Statistics:")
            stats = self.df.describe()
            self.log(str(stats))
            
            # معلومات إضافية
            self.log(f"\n Info:")
            self.log(f"Missing values: {self.df.isnull().sum().sum()}")
            self.log(f"Data types: {self.df.dtypes.unique()}")
        else:
            messagebox.showwarning("No Data", "Please open a CSV file first")
    
    def save_data(self):
        if self.df is not None:
            file = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV", "*.csv")])
            if file:
                try:
                    self.df.to_csv(file, index=False)
                    self.log(f" Saved to: {file}")
                    self.status.config(text=f"Saved: {os.path.basename(file)}")
                except Exception as e:
                    messagebox.showerror("Error", f"Cannot save file: {e}")
        else:
            messagebox.showwarning("No Data", "No data to save")
    
    def log(self, message):
        self.text.insert("end", message + "\n")
        self.text.see("end")
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = BetterApp()
    app.run()
