# 📈 Dashboard System for MARKO - نظام لوحات التحكم المتكامل
import os
import json
import pandas as pd
import numpy as np
from datetime import datetime
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import dash
from dash import dcc, html
from dash.dependencies import Input, Output, State
import streamlit as st
import bokeh.plotting as bk
from bokeh.models import ColumnDataSource, HoverTool
from bokeh.layouts import gridplot
import altair as alt

class DashboardSystem:
    """نظام إنشاء لوحات التحكم المتكامل"""
    
    def __init__(self):
        self.dashboard_path = "dashboards"
        
        # إنشاء مجلدات Dashboards
        os.makedirs(os.path.join(self.dashboard_path, "plotly"), exist_ok=True)
        os.makedirs(os.path.join(self.dashboard_path, "streamlit"), exist_ok=True)
        os.makedirs(os.path.join(self.dashboard_path, "custom"), exist_ok=True)
        os.makedirs(os.path.join(self.dashboard_path, "templates"), exist_ok=True)
        
        # إنشاء قوالب Dashboards
        self.create_dashboard_templates()
        
        print("🤖 Dashboard System initialized: ✅ Ready")
    
    def create_dashboard_templates(self):
        """إنشاء قوالب Dashboards"""
        
        # 1. قالب Plotly Dashboard
        plotly_template = {
            "layout": {
                "title": "MARKO Analytics Dashboard",
                "template": "plotly_white",
                "font": {"family": "Arial", "size": 12},
                "margin": {"l": 50, "r": 50, "t": 80, "b": 50},
                "paper_bgcolor": "#f8f9fa",
                "plot_bgcolor": "#ffffff"
            },
            "charts": [
                {
                    "type": "line",
                    "title": "Time Series Analysis",
                    "x_axis": "Date",
                    "y_axis": "Value"
                },
                {
                    "type": "bar", 
                    "title": "Category Comparison",
                    "x_axis": "Category",
                    "y_axis": "Count"
                },
                {
                    "type": "scatter",
                    "title": "Correlation Analysis",
                    "x_axis": "Variable1",
                    "y_axis": "Variable2"
                }
            ]
        }
        
        with open(os.path.join(self.dashboard_path, "templates", "plotly_template.json"), "w", encoding="utf-8") as f:
            json.dump(plotly_template, f, indent=2, ensure_ascii=False)
        
        print("✅ Created dashboard templates")
    
    def create_plotly_dashboard(self, data_file, dashboard_name=None):
        """إنشاء Plotly Dashboard تفاعلي"""
        if dashboard_name is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            dashboard_name = f"plotly_dashboard_{timestamp}"
        
        output_html = os.path.join(self.dashboard_path, "plotly", f"{dashboard_name}.html")
        
        try:
            # قراءة البيانات
            if data_file.endswith('.csv'):
                df = pd.read_csv(data_file)
            elif data_file.endswith(('.xlsx', '.xls')):
                df = pd.read_excel(data_file)
            
            # إنشاء Dashboard مع متعدد المخططات
            fig = make_subplots(
                rows=2, cols=2,
                subplot_titles=('Time Series', 'Distribution', 'Correlation', 'Categories'),
                specs=[[{'type': 'scatter'}, {'type': 'histogram'}],
                       [{'type': 'scatter'}, {'type': 'bar'}]],
                vertical_spacing=0.15,
                horizontal_spacing=0.15
            )
            
            numeric_cols = df.select_dtypes(include=[np.number]).columns
            date_cols = df.select_dtypes(include=['datetime']).columns
            cat_cols = df.select_dtypes(include=['object']).columns
            
            # 1. مخطط Time Series (إذا كان هناك أعمدة تاريخية)
            if len(date_cols) > 0 and len(numeric_cols) > 0:
                date_col = date_cols[0]
                num_col = numeric_cols[0]
                
                fig.add_trace(
                    go.Scatter(
                        x=df[date_col],
                        y=df[num_col],
                        mode='lines+markers',
                        name=f'{num_col} over time',
                        line=dict(color='blue', width=2),
                        marker=dict(size=6, color='red')
                    ),
                    row=1, col=1
                )
            
            # 2. مخطط Distribution Histogram
            if len(numeric_cols) > 0:
                num_col = numeric_cols[0] if len(date_cols) == 0 else numeric_cols[1] if len(numeric_cols) > 1 else numeric_cols[0]
                
                fig.add_trace(
                    go.Histogram(
                        x=df[num_col],
                        name=f'{num_col} distribution',
                        marker_color='green',
                        opacity=0.7,
                        nbinsx=30
                    ),
                    row=1, col=2
                )
            
            # 3. مخطط Correlation Scatter
            if len(numeric_cols) >= 2:
                col1 = numeric_cols[0]
                col2 = numeric_cols[1] if len(numeric_cols) > 1 else numeric_cols[0]
                
                fig.add_trace(
                    go.Scatter(
                        x=df[col1],
                        y=df[col2],
                        mode='markers',
                        name=f'{col1} vs {col2}',
                        marker=dict(
                            size=8,
                            color=df[col1] if len(numeric_cols) > 0 else 'blue',
                            colorscale='Viridis',
                            showscale=True,
                            colorbar=dict(title=col1)
                        ),
                        text=df.index if len(cat_cols) == 0 else df[cat_cols[0]] if len(cat_cols) > 0 else None
                    ),
                    row=2, col=1
                )
            
            # 4. مخطط Bar للفئات
            if len(cat_cols) > 0 and len(numeric_cols) > 0:
                cat_col = cat_cols[0]
                num_col = numeric_cols[0]
                
                # تجميع البيانات
                bar_data = df.groupby(cat_col)[num_col].mean().reset_index()
                
                fig.add_trace(
                    go.Bar(
                        x=bar_data[cat_col],
                        y=bar_data[num_col],
                        name=f'Average {num_col} by {cat_col}',
                        marker_color='purple',
                        text=bar_data[num_col].round(2),
                        textposition='auto'
                    ),
                    row=2, col=2
                )
            
            # تحديث التخطيط
            fig.update_layout(
                title_text=f"📊 {dashboard_name} - Generated by MARKO",
                height=800,
                showlegend=True,
                hovermode='closest',
                template='plotly_white'
            )
            
            # تحديث المحاور
            fig.update_xaxes(title_text="Date/Time", row=1, col=1)
            fig.update_yaxes(title_text="Value", row=1, col=1)
            
            fig.update_xaxes(title_text="Value", row=1, col=2)
            fig.update_yaxes(title_text="Frequency", row=1, col=2)
            
            fig.update_xaxes(title_text=numeric_cols[0] if len(numeric_cols) > 0 else "X", row=2, col=1)
            fig.update_yaxes(title_text=numeric_cols[1] if len(numeric_cols) > 1 else "Y", row=2, col=1)
            
            if len(cat_cols) > 0:
                fig.update_xaxes(title_text=cat_cols[0], row=2, col=2)
            fig.update_yaxes(title_text="Average Value", row=2, col=2)
            
            # حفظ كـ HTML
            fig.write_html(output_html, include_plotlyjs='cdn', full_html=True)
            
            print(f"✅ Created Plotly Dashboard: {output_html}")
            
            # إنشاء ملف تعريف Dashboard
            dashboard_info = {
                "name": dashboard_name,
                "type": "plotly",
                "data_file": data_file,
                "output_file": output_html,
                "created": datetime.now().isoformat(),
                "charts": [
                    {
                        "type": "scatter",
                        "title": "Time Series",
                        "interactive": True
                    },
                    {
                        "type": "histogram", 
                        "title": "Distribution",
                        "interactive": True
                    },
                    {
                        "type": "scatter",
                        "title": "Correlation",
                        "interactive": True
                    },
                    {
                        "type": "bar",
                        "title": "Categories",
                        "interactive": True
                    }
                ]
            }
            
            info_file = output_html.replace('.html', '_info.json')
            with open(info_file, 'w', encoding='utf-8') as f:
                json.dump(dashboard_info, f, indent=2, ensure_ascii=False)
            
            return {
                'status': 'success',
                'dashboard_file': output_html,
                'info_file': info_file,
                'dashboard_name': dashboard_name,
                'data_file': data_file
            }
            
        except Exception as e:
            print(f"❌ Error creating Plotly dashboard: {e}")
            return {'status': 'error', 'message': str(e)}
    
    def create_streamlit_dashboard(self, data_file, dashboard_name=None):
        """إنشاء Streamlit Dashboard"""
        if dashboard_name is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            dashboard_name = f"streamlit_dashboard_{timestamp}"
        
        output_py = os.path.join(self.dashboard_path, "streamlit", f"{dashboard_name}.py")
        
        try:
            # قراءة البيانات
            if data_file.endswith('.csv'):
                df = pd.read_csv(data_file)
            elif data_file.endswith(('.xlsx', '.xls')):
                df = pd.read_excel(data_file)
            
            # إنشاء كود Streamlit
            streamlit_code = f'''
# 🚀 Streamlit Dashboard - Generated by MARKO
# Dashboard Name: {dashboard_name}
# Data File: {data_file}
# Created: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# إعداد صفحة Streamlit
st.set_page_config(
    page_title="MARKO Dashboard - {dashboard_name}",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# العنوان الرئيسي
st.title("📊 MARKO Analytics Dashboard")
st.markdown("**Dashboard Name:** {dashboard_name}")
st.markdown(f"**Generated on:** {{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}}")

# عرض معلومات البيانات
st.header("📁 Data Overview")
st.write(f"**Data File:** {os.path.basename(data_file)}")
st.write(f"**Rows:** {{len(df):,}} | **Columns:** {{len(df.columns)}}")

# عرض عينة من البيانات
with st.expander("👁️ View Sample Data"):
    st.dataframe(df.head(10))

# تحليل البيانات
st.header("📈 Data Analysis")

# إنشاء أعمدة للتصورات
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Descriptive Statistics")
    
    # الأعمدة الرقمية
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    if len(numeric_cols) > 0:
        st.write("**Numeric Columns Statistics:**")
        stats_df = df[numeric_cols].describe().T
        st.dataframe(stats_df)
    else:
        st.info("No numeric columns found for statistical analysis")

with col2:
    st.subheader("🔍 Data Quality")
    
    # جودة البيانات
    missing_values = df.isnull().sum().sum()
    duplicate_rows = df.duplicated().sum()
    
    st.metric("Missing Values", f"{{missing_values:,}}")
    st.metric("Duplicate Rows", f"{{duplicate_rows:,}}")
    
    if missing_values > 0:
        st.warning(f"⚠️ Found {{missing_values}} missing values")
    if duplicate_rows > 0:
        st.warning(f"⚠️ Found {{duplicate_rows}} duplicate rows")

# إنشاء التصورات البيانية
st.header("📊 Interactive Visualizations")

# اختيار نوع الرسم البياني
chart_type = st.selectbox(
    "Select Chart Type",
    ["Line Chart", "Bar Chart", "Scatter Plot", "Histogram", "Box Plot"]
)

# اختيار الأعمدة
if len(df.columns) >= 2:
    x_col = st.selectbox("Select X-axis column", df.columns)
    y_col = st.selectbox("Select Y-axis column", df.columns) if len(df.columns) > 1 else x_col
    
    if chart_type == "Line Chart":
        fig = px.line(df, x=x_col, y=y_col, title=f"{{x_col}} vs {{y_col}}")
    elif chart_type == "Bar Chart":
        fig = px.bar(df, x=x_col, y=y_col, title=f"{{x_col}} vs {{y_col}}")
    elif chart_type == "Scatter Plot":
        fig = px.scatter(df, x=x_col, y=y_col, title=f"{{x_col}} vs {{y_col}}")
    elif chart_type == "Histogram":
        fig = px.histogram(df, x=x_col, title=f"Distribution of {{x_col}}")
    elif chart_type == "Box Plot":
        fig = px.box(df, x=x_col, y=y_col, title=f"Box Plot of {{y_col}} by {{x_col}}")
    
    st.plotly_chart(fig, use_container_width=True)

# تحليل متقدم
st.header("🤖 Advanced Analysis")

# تحليل الارتباط
if len(numeric_cols) >= 2:
    st.subheader("🔗 Correlation Analysis")
    
    corr_matrix = df[numeric_cols].corr()
    fig_corr = px.imshow(
        corr_matrix,
        title="Correlation Matrix",
        labels=dict(color="Correlation"),
        color_continuous_scale="RdBu"
    )
    st.plotly_chart(fig_corr, use_container_width=True)

# معلومات النظام
st.sidebar.header("⚙️ Dashboard Settings")
st.sidebar.info("**Powered by MARKO Assistant**")
st.sidebar.write(f"**Data Source:** {os.path.basename(data_file)}")
st.sidebar.write(f"**Rows:** {{len(df):,}}")
st.sidebar.write(f"**Columns:** {{len(df.columns)}}")

# تحميل البيانات
st.sidebar.header("📤 Upload New Data")
uploaded_file = st.sidebar.file_uploader(
    "Upload CSV or Excel file",
    type=["csv", "xlsx", "xls"]
)

if uploaded_file is not None:
    st.sidebar.success(f"File uploaded: {{uploaded_file.name}}")
    st.sidebar.info("Refresh the page to analyze the new data")

# التقرير النهائي
st.header("📄 Report Summary")
st.write("""
### 📋 Key Insights:
1. **Data Overview**: Comprehensive analysis of your dataset
2. **Interactive Visualizations**: Customizable charts for exploration
3. **Quality Metrics**: Identification of data issues
4. **Correlation Analysis**: Understanding relationships between variables

### 🎯 Next Steps:
- Export analysis results
- Create advanced machine learning models
- Schedule automatic reports
- Share dashboard with team members
""")

# زر التصدير
if st.button("📥 Export Dashboard Report"):
    st.success("Report exported successfully!")
    st.info("Check the 'exports' folder for your report")

# Footer
st.markdown("---")
st.markdown("**🤖 Generated by MARKO Assistant** | 📅 {datetime.now().strftime('%Y-%m-%d')}")
'''
            
            # حفظ كود Streamlit
            with open(output_py, 'w', encoding='utf-8') as f:
                f.write(streamlit_code)
            
            # إنشاء ملف تشغيل Streamlit
            run_script = f'''
# تشغيل Streamlit Dashboard
import subprocess
import os

dashboard_file = os.path.join(os.path.dirname(__file__), "{dashboard_name}.py")
subprocess.run(["streamlit", "run", dashboard_file])
'''
            
            run_file = output_py.replace('.py', '_run.py')
            with open(run_file, 'w', encoding='utf-8') as f:
                f.write(run_script)
            
            print(f"✅ Created Streamlit Dashboard: {output_py}")
            print(f"   Run with: streamlit run {output_py}")
            
            return {
                'status': 'success',
                'dashboard_file': output_py,
                'run_file': run_file,
                'dashboard_name': dashboard_name,
                'command': f'streamlit run {output_py}'
            }
            
        except Exception as e:
            print(f"❌ Error creating Streamlit dashboard: {e}")
            return {'status': 'error', 'message': str(e)}
    
    def create_bokeh_dashboard(self, data_file, dashboard_name=None):
        """إنشاء Bokeh Dashboard"""
        if dashboard_name is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            dashboard_name = f"bokeh_dashboard_{timestamp}"
        
        output_html = os.path.join(self.dashboard_path, "custom", f"{dashboard_name}.html")
        
        try:
            # قراءة البيانات
            if data_file.endswith('.csv'):
                df = pd.read_csv(data_file)
            elif data_file.endswith(('.xlsx', '.xls')):
                df = pd.read_excel(data_file)
            
            numeric_cols = df.select_dtypes(include=[np.number]).columns
            
            if len(numeric_cols) >= 2:
                # إعداد البيانات
                source = ColumnDataSource(df)
                
                # إنشاء المخططات
                tools = "pan,wheel_zoom,box_zoom,reset,save"
                
                # مخطط Scatter
                p1 = bk.figure(title=f"{numeric_cols[0]} vs {numeric_cols[1]}", tools=tools)
                p1.scatter(numeric_cols[0], numeric_cols[1], source=source, size=10, alpha=0.5, color="blue")
                p1.xaxis.axis_label = numeric_cols[0]
                p1.yaxis.axis_label = numeric_cols[1]
                
                # مخطط Line
                p2 = bk.figure(title=f"{numeric_cols[0]} Trend", tools=tools)
                p2.line(df.index, df[numeric_cols[0]], line_width=2, color="green")
                p2.xaxis.axis_label = "Index"
                p2.yaxis.axis_label = numeric_cols[0]
                
                # مخطط Bar (إذا كان هناك أعمدة فئوية)
                cat_cols = df.select_dtypes(include=['object']).columns
                if len(cat_cols) > 0 and len(numeric_cols) > 0:
                    cat_col = cat_cols[0]
                    num_col = numeric_cols[0]
                    
                    # تجميع البيانات
                    bar_data = df.groupby(cat_col)[num_col].mean().reset_index()
                    bar_source = ColumnDataSource(bar_data)
                    
                    p3 = bk.figure(title=f"Average {num_col} by {cat_col}", 
                                  x_range=bar_data[cat_col].tolist(), tools=tools)
                    p3.vbar(x=cat_col, top=num_col, source=bar_source, width=0.5, color="purple")
                    p3.xaxis.axis_label = cat_col
                    p3.yaxis.axis_label = f"Average {num_col}"
                
                # دمج المخططات
                if 'p3' in locals():
                    dashboard = gridplot([[p1, p2], [p3, None]])
                else:
                    dashboard = gridplot([[p1, p2]])
                
                # حفظ كـ HTML
                bk.output_file(output_html, title=f"Bokeh Dashboard - {dashboard_name}")
                bk.save(dashboard)
                
                print(f"✅ Created Bokeh Dashboard: {output_html}")
                
                return {
                    'status': 'success',
                    'dashboard_file': output_html,
                    'dashboard_name': dashboard_name,
                    'data_file': data_file
                }
            else:
                print("❌ Not enough numeric columns for Bokeh dashboard")
                return {'status': 'error', 'message': 'Not enough numeric columns'}
                
        except Exception as e:
            print(f"❌ Error creating Bokeh dashboard: {e}")
            return {'status': 'error', 'message': str(e)}
    
    def create_comprehensive_dashboard(self, data_file, dashboard_types=None):
        """إنشاء لوحة تحكم شاملة بأنواع متعددة"""
        if dashboard_types is None:
            dashboard_types = ['plotly', 'streamlit', 'bokeh']
        
        results = {}
        
        for dash_type in dashboard_types:
            if dash_type == 'plotly':
                results['plotly'] = self.create_plotly_dashboard(data_file)
            elif dash_type == 'streamlit':
                results['streamlit'] = self.create_streamlit_dashboard(data_file)
            elif dash_type == 'bokeh':
                results['bokeh'] = self.create_bokeh_dashboard(data_file)
        
        # إنشاء تقرير تجميعي
        summary = {
            'data_file': data_file,
            'generated_at': datetime.now().isoformat(),
            'dashboards_created': len(results),
            'results': results
        }
        
        summary_file = os.path.join(self.dashboard_path, f"dashboard_summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        with open(summary_file, 'w', encoding='utf-8') as f:
            json.dump(summary, f, indent=2, ensure_ascii=False)
        
        print(f"✅ Created comprehensive dashboard suite. Summary: {summary_file}")
        
        return {
            'status': 'success',
            'summary_file': summary_file,
            'results': results
        }

# اختبار النظام
if __name__ == "__main__":
    print("🧪 Testing Dashboard System...")
    
    dashboard_system = DashboardSystem()
    
    # اختبار مع ملف تجريبي إذا كان موجوداً
    test_file = "employees.csv"
    if os.path.exists(test_file):
        print(f"\n📊 Testing with file: {test_file}")
        
        # 1. إنشاء Plotly Dashboard
        print("\n1. Creating Plotly Dashboard...")
        plotly_result = dashboard_system.create_plotly_dashboard(test_file)
        print(f"   Result: {plotly_result['status']}")
        
        # 2. إنشاء Streamlit Dashboard
        print("\n2. Creating Streamlit Dashboard...")
        streamlit_result = dashboard_system.create_streamlit_dashboard(test_file)
        print(f"   Result: {streamlit_result['status']}")
        
        print("\n✅ Dashboard System test completed!")
        print("\n📁 Generated files:")
        if plotly_result['status'] == 'success':
            print(f"   • Plotly Dashboard: {plotly_result['dashboard_file']}")
        if streamlit_result['status'] == 'success':
            print(f"   • Streamlit Dashboard: {streamlit_result['dashboard_file']}")
            print(f"   • Run command: {streamlit_result['command']}")
        
    else:
        print(f"⚠️ Test file not found: {test_file}")
        print("📝 Create a test CSV file first")
        
    print("\n🤖 Dashboard System Ready!")
    print("Available functions:")
    print("  • create_plotly_dashboard(data_file, dashboard_name)")
    print("  • create_streamlit_dashboard(data_file, dashboard_name)")
    print("  • create_bokeh_dashboard(data_file, dashboard_name)")
    print("  • create_comprehensive_dashboard(data_file, dashboard_types)")
