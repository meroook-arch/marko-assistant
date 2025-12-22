# 📊 MARKO Business Intelligence Tools
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import json
import os
import sqlite3
from typing import Dict, List, Any, Optional

class BusinessIntelligence:
    """أدوات ذكاء الأعمال المتقدمة"""
    
    def __init__(self, data_source=None):
        self.name = "MARKO BI Suite"
        self.version = "2.0.0"
        self.data_source = data_source
        
        # إعدادات التصور
        plt.style.use('seaborn-v0_8-darkgrid')
        sns.set_palette("husl")
        
        print(f"📊 {self.name} v{self.version} initialized")
    
    def load_data(self, file_path=None, db_connection=None, query=None):
        """تحميل البيانات من مصادر متعددة"""
        if file_path:
            if file_path.endswith('.csv'):
                return pd.read_csv(file_path)
            elif file_path.endswith(('.xlsx', '.xls')):
                return pd.read_excel(file_path)
        elif db_connection and query:
            conn = sqlite3.connect(db_connection)
            return pd.read_sql_query(query, conn)
        
        return None
    
    def create_etl_pipeline(self, source_config: Dict, transformations: List):
        """إنشاء خط أنابيب ETL (استخراج، تحويل، تحميل)"""
        print("🔄 Creating ETL Pipeline...")
        
        pipeline = {
            "pipeline_name": "MARKO_ETL",
            "created": datetime.now().isoformat(),
            "steps": []
        }
        
        # الاستخراج (Extract)
        pipeline["steps"].append({
            "step": "extract",
            "source": source_config,
            "timestamp": datetime.now().isoformat()
        })
        
        # التحويل (Transform)
        for i, transform in enumerate(transformations):
            pipeline["steps"].append({
                "step": f"transform_{i+1}",
                "operation": transform,
                "timestamp": datetime.now().isoformat()
            })
        
        # التحميل (Load)
        pipeline["steps"].append({
            "step": "load",
            "destination": "data_warehouse",
            "timestamp": datetime.now().isoformat()
        })
        
        return pipeline
    
    def calculate_kpis(self, data: pd.DataFrame, kpi_definitions: Dict) -> Dict:
        """حساب مؤشرات الأداء الرئيسية"""
        print("📈 Calculating KPIs...")
        
        kpi_results = {}
        
        for kpi_name, kpi_config in kpi_definitions.items():
            try:
                if kpi_config["type"] == "sum":
                    result = data[kpi_config["column"]].sum()
                elif kpi_config["type"] == "average":
                    result = data[kpi_config["column"]].mean()
                elif kpi_config["type"] == "count":
                    result = data[kpi_config["column"]].count()
                elif kpi_config["type"] == "growth":
                    # حساب النمو
                    current = data[kpi_config["column"]].iloc[-1]
                    previous = data[kpi_config["column"]].iloc[0]
                    result = ((current - previous) / previous) * 100
                else:
                    result = None
                
                kpi_results[kpi_name] = {
                    "value": float(result) if result is not None else None,
                    "unit": kpi_config.get("unit", ""),
                    "target": kpi_config.get("target", None),
                    "status": self._evaluate_kpi_status(result, kpi_config.get("target"))
                }
                
            except Exception as e:
                kpi_results[kpi_name] = {
                    "value": None,
                    "error": str(e),
                    "status": "error"
                }
        
        return kpi_results
    
    def _evaluate_kpi_status(self, value, target):
        """تقييم حالة KPI"""
        if value is None or target is None:
            return "unknown"
        
        if isinstance(target, dict):
            if "min" in target and "max" in target:
                if target["min"] <= value <= target["max"]:
                    return "on_target"
                elif value < target["min"]:
                    return "below_target"
                else:
                    return "above_target"
        
        # مقارنة بسيطة
        tolerance = 0.1  # 10% تسامح
        if abs(value - target) <= target * tolerance:
            return "on_target"
        elif value < target:
            return "below_target"
        else:
            return "above_target"
    
    def create_dashboard(self, data: pd.DataFrame, dashboard_config: Dict):
        """إنشاء لوحة تحكم تفاعلية"""
        print("📊 Creating Interactive Dashboard...")
        
        dashboard = {
            "dashboard_id": f"dashboard_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "title": dashboard_config.get("title", "MARKO BI Dashboard"),
            "created": datetime.now().isoformat(),
            "widgets": []
        }
        
        # أنواع الويدجات المتاحة
        widget_types = {
            "line_chart": self._create_line_chart,
            "bar_chart": self._create_bar_chart,
            "pie_chart": self._create_pie_chart,
            "kpi_card": self._create_kpi_card,
            "table": self._create_table
        }
        
        # إنشاء كل ويدجت
        for widget_config in dashboard_config.get("widgets", []):
            widget_type = widget_config.get("type")
            if widget_type in widget_types:
                try:
                    widget = widget_types[widget_type](data, widget_config)
                    dashboard["widgets"].append(widget)
                except Exception as e:
                    print(f"⚠️ Error creating widget {widget_type}: {e}")
        
        return dashboard
    
    def _create_line_chart(self, data, config):
        """إنشاء مخطط خطي"""
        chart_data = {
            "type": "line",
            "title": config.get("title", "Line Chart"),
            "x_axis": config.get("x_column"),
            "y_axis": config.get("y_column"),
            "data": data[[config.get("x_column"), config.get("y_column")]].to_dict('records')
        }
        
        # حفظ كصورة
        plt.figure(figsize=(10, 6))
        plt.plot(data[config.get("x_column")], data[config.get("y_column")])
        plt.title(config.get("title", "Line Chart"))
        plt.xlabel(config.get("x_column"))
        plt.ylabel(config.get("y_column"))
        plt.grid(True)
        
        chart_file = f"charts/line_{datetime.now().strftime('%H%M%S')}.png"
        os.makedirs("charts", exist_ok=True)
        plt.savefig(chart_file)
        plt.close()
        
        chart_data["image_file"] = chart_file
        return chart_data
    
    def _create_bar_chart(self, data, config):
        """إنشاء مخطط شريطي"""
        chart_data = {
            "type": "bar",
            "title": config.get("title", "Bar Chart"),
            "x_axis": config.get("x_column"),
            "y_axis": config.get("y_column"),
            "data": data.groupby(config.get("x_column"))[config.get("y_column")].sum().to_dict()
        }
        
        plt.figure(figsize=(10, 6))
        data.groupby(config.get("x_column"))[config.get("y_column")].sum().plot(kind='bar')
        plt.title(config.get("title", "Bar Chart"))
        plt.xlabel(config.get("x_column"))
        plt.ylabel(config.get("y_column"))
        plt.tight_layout()
        
        chart_file = f"charts/bar_{datetime.now().strftime('%H%M%S')}.png"
        plt.savefig(chart_file)
        plt.close()
        
        chart_data["image_file"] = chart_file
        return chart_data
    
    def _create_pie_chart(self, data, config):
        """إنشاء مخطط دائري"""
        chart_data = {
            "type": "pie",
            "title": config.get("title", "Pie Chart"),
            "category_column": config.get("category_column"),
            "value_column": config.get("value_column")
        }
        
        aggregated = data.groupby(config.get("category_column"))[config.get("value_column")].sum()
        chart_data["data"] = aggregated.to_dict()
        
        plt.figure(figsize=(8, 8))
        aggregated.plot(kind='pie', autopct='%1.1f%%')
        plt.title(config.get("title", "Pie Chart"))
        plt.ylabel('')
        
        chart_file = f"charts/pie_{datetime.now().strftime('%H%M%S')}.png"
        plt.savefig(chart_file)
        plt.close()
        
        chart_data["image_file"] = chart_file
        return chart_data
    
    def _create_kpi_card(self, data, config):
        """إنشاء بطاقة KPI"""
        value = self.calculate_kpis(data, {config["kpi_name"]: config})[config["kpi_name"]]
        
        return {
            "type": "kpi_card",
            "title": config.get("title", config["kpi_name"]),
            "value": value["value"],
            "unit": value.get("unit", ""),
            "status": value["status"],
            "trend": config.get("trend", "neutral")
        }
    
    def _create_table(self, data, config):
        """إنشاء جدول"""
        columns = config.get("columns", data.columns.tolist())
        return {
            "type": "table",
            "title": config.get("title", "Data Table"),
            "columns": columns,
            "data": data[columns].head(config.get("rows", 10)).to_dict('records')
        }
    
    def predictive_analysis(self, data: pd.DataFrame, target_column: str, forecast_periods: int = 12):
        """تحليل تنبؤي باستخدام نماذج بسيطة"""
        print("🔮 Running Predictive Analysis...")
        
        from sklearn.linear_model import LinearRegression
        from sklearn.model_selection import train_test_split
        from sklearn.metrics import mean_absolute_error, r2_score
        
        results = {
            "model": "Linear Regression",
            "target_column": target_column,
            "forecast_periods": forecast_periods,
            "created": datetime.now().isoformat()
        }
        
        try:
            # تحضير البيانات
            data_numeric = data.select_dtypes(include=[np.number])
            
            if target_column not in data_numeric.columns:
                return {"error": f"Target column {target_column} not found or not numeric"}
            
            X = data_numeric.drop(columns=[target_column])
            y = data_numeric[target_column]
            
            # تقسيم البيانات
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
            
            # تدريب النموذج
            model = LinearRegression()
            model.fit(X_train, y_train)
            
            # التنبؤ والتقييم
            y_pred = model.predict(X_test)
            
            results["metrics"] = {
                "mae": mean_absolute_error(y_test, y_pred),
                "r2_score": r2_score(y_test, y_pred),
                "train_size": len(X_train),
                "test_size": len(X_test)
            }
            
            # التنبؤ المستقبلي
            last_data = X.iloc[-forecast_periods:].copy()
            forecasts = model.predict(last_data)
            
            results["forecasts"] = {
                "dates": [datetime.now() + timedelta(days=i) for i in range(forecast_periods)],
                "values": forecasts.tolist(),
                "confidence_interval": {
                    "lower": (forecasts * 0.9).tolist(),  # تقدير
                    "upper": (forecasts * 1.1).tolist()   # تقدير
                }
            }
            
        except Exception as e:
            results["error"] = str(e)
        
        return results
    
    def generate_bi_report(self, data_path: str, report_type: str = "executive"):
        """توليد تقرير BI متكامل"""
        print(f"📄 Generating {report_type} BI Report...")
        
        data = self.load_data(data_path)
        
        report = {
            "report_id": f"bi_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "type": report_type,
            "generated": datetime.now().isoformat(),
            "data_source": data_path,
            "sections": []
        }
        
        # قسم البيانات الأساسية
        report["sections"].append({
            "section": "data_overview",
            "title": "نظرة عامة على البيانات",
            "content": {
                "rows": len(data),
                "columns": len(data.columns),
                "column_names": data.columns.tolist(),
                "data_types": data.dtypes.astype(str).to_dict(),
                "missing_values": data.isnull().sum().to_dict()
            }
        })
        
        # قسم KPIs
        if report_type == "executive":
            kpi_defs = {
                "total_sales": {"type": "sum", "column": "sales", "unit": "$"},
                "average_order": {"type": "average", "column": "order_value", "unit": "$"},
                "customer_count": {"type": "count", "column": "customer_id"},
                "growth_rate": {"type": "growth", "column": "revenue", "unit": "%"}
            }
            
            # نستخدم أعمدة موجودة فقط
            available_columns = set(data.columns)
            filtered_kpis = {k: v for k, v in kpi_defs.items() 
                           if v["column"] in available_columns}
            
            if filtered_kpis:
                kpis = self.calculate_kpis(data, filtered_kpis)
                report["sections"].append({
                    "section": "kpis",
                    "title": "مؤشرات الأداء الرئيسية",
                    "content": kpis
                })
        
        # قسم التحليلات التنبؤية
        if report_type == "analytical" and len(data) > 50:
            numeric_cols = data.select_dtypes(include=[np.number]).columns
            if len(numeric_cols) > 1:
                target = numeric_cols[0]
                forecast = self.predictive_analysis(data, target, 6)
                report["sections"].append({
                    "section": "predictive_analysis",
                    "title": "تحليل تنبؤي",
                    "content": forecast
                })
        
        # حفظ التقرير
        report_file = f"reports/{report['report_id']}.json"
        os.makedirs("reports", exist_ok=True)
        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        
        report["file_path"] = report_file
        return report

# اختبار سريع
if __name__ == "__main__":
    print("🧪 Testing Business Intelligence Tools...")
    
    bi = BusinessIntelligence()
    
    # إنشاء بيانات تجريبية
    sample_data = pd.DataFrame({
        'date': pd.date_range('2024-01-01', periods=100, freq='D'),
        'sales': np.random.randint(1000, 5000, 100),
        'customers': np.random.randint(10, 100, 100),
        'region': np.random.choice(['North', 'South', 'East', 'West'], 100)
    })
    
    print(f"📊 Sample data created: {len(sample_data)} rows")
    
    # اختبار KPIs
    kpi_definitions = {
        "total_sales": {"type": "sum", "column": "sales", "unit": "$"},
        "avg_customers": {"type": "average", "column": "customers", "unit": "customers"}
    }
    
    kpis = bi.calculate_kpis(sample_data, kpi_definitions)
    print(f"📈 KPIs calculated: {kpis}")
    
    # اختبار تقرير
    sample_data.to_csv("sample_sales_data.csv", index=False)
    report = bi.generate_bi_report("sample_sales_data.csv", "executive")
    print(f"📄 Report generated: {report.get('file_path', 'N/A')}")
    
    print("✅ Business Intelligence Tools test completed!")
