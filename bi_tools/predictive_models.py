# predictive_models.py - Predictive Models
import pandas as pd
import numpy as np
import os
from datetime import datetime

class PredictiveModels:
    def create_model(self, data, target_column=None, model_type="basic"):
        try:
            if isinstance(data, list):
                df = pd.DataFrame(data)
            else:
                df = data
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            export_dir = "C:\\MARKO\\exports\\predictive_models"
            os.makedirs(export_dir, exist_ok=True)
            
            report_file = f"{export_dir}\\model_{timestamp}.txt"
            
            report = f"""=== PREDICTIVE MODELS REPORT ===

Date: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
Data: {df.shape[0]} rows × {df.shape[1]} columns
Model Type: {model_type}
Target Column: {target_column if target_column else 'Not specified'}

📊 MODEL SETUP:
"""
            
            numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
            categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
            
            report += f"\\nNumeric Features: {len(numeric_cols)}"
            report += f"\\nCategorical Features: {len(categorical_cols)}"
            
            if target_column and target_column in df.columns:
                report += f"\\n\\n🎯 TARGET ANALYSIS:"
                if target_column in numeric_cols:
                    report += f"\\n• Type: Numeric (Regression)"
                    report += f"\\n• Range: {df[target_column].min():.2f} to {df[target_column].max():.2f}"
                else:
                    report += f"\\n• Type: Categorical (Classification)"
                    report += f"\\n• Unique values: {df[target_column].nunique()}"
            
            report += "\\n\\n🚀 RECOMMENDED MODELS:"
            if target_column in numeric_cols:
                report += "\\n• Linear Regression"
                report += "\\n• Random Forest Regressor"
                report += "\\n• Gradient Boosting Regressor"
            elif target_column and target_column in categorical_cols:
                report += "\\n• Logistic Regression"
                report += "\\n• Decision Tree Classifier"
                report += "\\n• Random Forest Classifier"
            else:
                report += "\\n• K-Means Clustering"
                report += "\\n• PCA for dimensionality reduction"
                report += "\\n• DBSCAN for density-based clustering"
            
            report += "\\n\\n📋 NEXT STEPS:"
            report += "\\n1. Split data into train/test sets"
            report += "\\n2. Train selected model"
            report += "\\n3. Evaluate model performance"
            report += "\\n4. Deploy model for predictions"
            
            with open(report_file, 'w', encoding='utf-8') as f:
                f.write(report)
            
            return {
                "status": "success",
                "report_file": report_file,
                "data_shape": df.shape,
                "model_type": model_type,
                "target_column": target_column
            }
        except Exception as e:
            return {"status": "error", "message": str(e)}