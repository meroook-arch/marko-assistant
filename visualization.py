# visualization.py - التصور البصري الأساسي
import pandas as pd
import plotly.express as px
from datetime import datetime
import os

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
            
            results = {
                "dashboard_files": [],
                "charts_created": 0,
                "data_shape": df.shape
            }
            
            # إنشاء مخططات بسيطة إذا كانت البيانات مناسبة
            numeric_cols = df.select_dtypes(include=['number']).columns
            
            if len(numeric_cols) > 0:
                # مخطط التوزيع
                try:
                    fig = px.histogram(df, x=numeric_cols[0], title=f"Distribution of {numeric_cols[0]}")
                    hist_file = f"{export_dir}\\histogram_{timestamp}.html"
                    fig.write_html(hist_file)
                    results["dashboard_files"].append(hist_file)
                    results["charts_created"] += 1
                except:
                    pass
                
                # مخطط علاقة بين عمودين عدديين
                if len(numeric_cols) >= 2:
                    try:
                        fig = px.scatter(df, x=numeric_cols[0], y=numeric_cols[1], 
                                       title=f"{numeric_cols[0]} vs {numeric_cols[1]}")
                        scatter_file = f"{export_dir}\\scatter_{timestamp}.html"
                        fig.write_html(scatter_file)
                        results["dashboard_files"].append(scatter_file)
                        results["charts_created"] += 1
                    except:
                        pass
            
            # إنشاء دليل التصور
            guide_file = f"{export_dir}\\VISUALIZATION_GUIDE_{timestamp}.txt"
            guide = f"""Visualization Guide
Created: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
Data: {df.shape[0]} rows × {df.shape[1]} columns
Charts created: {results['charts_created']}

Files:
"""
            for file in results["dashboard_files"]:
                guide += f"\n• {os.path.basename(file)}"
            
            guide += "\n\nOpen HTML files in browser to view interactive charts"
            
            with open(guide_file, 'w', encoding='utf-8') as f:
                f.write(guide)
            
            results["guide_file"] = guide_file
            
            return {
                "status": "success",
                **results
            }
            
        except Exception as e:
            return {"status": "error", "message": str(e)}

def visualize_data(data, title="MARKO Dashboard"):
    visualizer = AdvancedVisualizer()
    return visualizer.create_dashboard(data, title)

if __name__ == "__main__":
    sample_data = [
        {"Category": "A", "Value": 10},
        {"Category": "B", "Value": 20},
        {"Category": "C", "Value": 30}
    ]
    result = visualize_data(sample_data)
    print("Result:", result)