# visualization.py - Data Visualization
import pandas as pd
import plotly.express as px
import os
from datetime import datetime

class AdvancedVisualizer:
    def create_dashboard(self, data, title="MARKO Dashboard"):
        try:
            if isinstance(data, list):
                df = pd.DataFrame(data)
            else:
                df = data
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            export_dir = "C:\\MARKO\\exports\\visualizations"
            os.makedirs(export_dir, exist_ok=True)
            
            charts_created = 0
            chart_files = []
            
            numeric_cols = df.select_dtypes(include=['number']).columns
            
            # مخطط التوزيع
            if len(numeric_cols) > 0:
                try:
                    fig = px.histogram(df, x=numeric_cols[0], 
                                     title=f"Distribution of {numeric_cols[0]}")
                    hist_file = f"{export_dir}\\histogram_{timestamp}.html"
                    fig.write_html(hist_file)
                    chart_files.append(hist_file)
                    charts_created += 1
                except:
                    pass
            
            # مخطط العلاقة
            if len(numeric_cols) >= 2:
                try:
                    fig = px.scatter(df, x=numeric_cols[0], y=numeric_cols[1],
                                   title=f"{numeric_cols[0]} vs {numeric_cols[1]}")
                    scatter_file = f"{export_dir}\\scatter_{timestamp}.html"
                    fig.write_html(scatter_file)
                    chart_files.append(scatter_file)
                    charts_created += 1
                except:
                    pass
            
            guide_file = f"{export_dir}\\VISUALIZATION_GUIDE_{timestamp}.txt"
            guide = f"""Visualization Guide
Created: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
Charts Created: {charts_created}

Files:
"""
            for file in chart_files:
                guide += f"• {os.path.basename(file)}\\n"
            
            guide += "\\nOpen HTML files in browser to view charts"
            
            with open(guide_file, 'w', encoding='utf-8') as f:
                f.write(guide)
            
            return {
                "status": "success",
                "chart_files": chart_files,
                "guide_file": guide_file,
                "charts_created": charts_created,
                "data_shape": df.shape
            }
        except Exception as e:
            return {"status": "error", "message": str(e)}