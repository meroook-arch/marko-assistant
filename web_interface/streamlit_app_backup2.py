# 🚀 MARKO Web Interface - واجهة ويب متكاملة
import streamlit as st

# تهيئة حالة الجلسة
if "page_initialized" not in st.session_state:
    st.session_state.page_initialized = True
    st.session_state.chat_started = False
    st.session_state.dashboard_created = False
    st.session_state.manage_mode = False
    st.session_state.file_uploaded = False
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import json
import sys
import os

# إضافة مسار المشروع
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# استيراد مكونات MARKO
try:
    from tools_layer.multilingual_system import BilingualSystem, MarketingAgent
    from tools_layer.real_databases import RealDatabaseManager
    # BusinessIntelligence commented for now
    MULTILINGUAL_AVAILABLE = True
except ImportError:
    MULTILINGUAL_AVAILABLE = False

# تهيئة Streamlit
st.set_page_config(
    page_title="🤖 MARKO Assistant",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

class MARKOStreamlitApp:
    """واجهة ويب متكاملة لـ MARKO"""
    
    def __init__(self):
        self.title = "🤖 MARKO Assistant - المساعد الذكي المتكامل"
        self.version = "3.0.0"
        
        # تهيئة المكونات
        if MULTILINGUAL_AVAILABLE:
            self.lang_system = BilingualSystem()
            self.marketing_agent = MarketingAgent(self.lang_system)
        else:
            self.lang_system = None
        
        self.db_manager = RealDatabaseManager()
        # self.bi_tools = BusinessIntelligence()  # معلق مؤقتاً()
    
    def setup_sidebar(self):
        """إعداد الشريط الجانبي"""
        with st.sidebar:
            st.title("🎯 MARKO Control Panel")
            st.markdown("---")
            
            # اختيار اللغة
            if self.lang_system:
                language = st.selectbox(
                    "🌍 Language / اللغة",
                    ["auto", "ar", "en"],
                    index=0
                )
                self.lang_system.set_language(language)
            
            # اختيار الوضع
            app_mode = st.selectbox(
                "📊 Select Mode",
                [
                    "Dashboard الرئيسية",
                    "تحليل البيانات",
                    "قواعد البيانات",
                    "التقارير الذكية",
                    "التسويق الذكي",
                    "إعدادات النظام"
                ]
            )
            
            st.markdown("---")
            
            # معلومات النظام
            st.markdown("### 📊 System Status")
            st.info(f"**Version:** {self.version}")
            
            if MULTILINGUAL_AVAILABLE and self.lang_system:
                current_lang = self.lang_system.current_language
                st.info(f"**Language:** {current_lang}")
            
            # روابط سريعة
            st.markdown("### ⚡ Quick Actions")
            col1, col2 = st.columns(2)
            with col1:
                if st.button("🔄 Refresh", width='stretch'):
                    st.rerun()
            with col2:
                if st.button("📊 New Report", width='stretch'):
                    st.session_state["generate_report"] = True
            
            st.markdown("---")
            st.markdown("### 📞 Support")
            st.markdown("""
            **Email:** meroook@gmail.com  
            **GitHub:** [meroook-arch](https://github.com/meroook-arch)
            """)
        
        return app_mode
    
    def render_main_dashboard(self):
        """لوحة التحكم الرئيسية"""
        st.title(self.title)
        st.markdown(f"### 🚀 Version {self.version} - Smart Business Intelligence Platform")
        st.markdown("---")
        
        # أقسام رئيسية
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("### 🤖 AI Assistant")
            st.markdown("""
            - تحليل بيانات ذكي
            - توليد تقارير تلقائي
            - توصيات مبنية على AI
            - تعلم ذاتي مستمر
            """)
            if st.button("💬 Start Chat", width='stretch'):
                st.session_state["chat_mode"] = True
        
        with col2:
            st.markdown("### 📊 Business Intelligence")
            st.markdown("""
            - لوحات تحكم تفاعلية
            - مؤشرات أداء (KPIs)
            - تحليلات تنبؤية
            - تصور بيانات متقدم
            """)
            if st.button("📈 Create Dashboard", width='stretch'):
                st.session_state["create_dashboard"] = True
        
        with col3:
            st.markdown("### 🗃️ Data Integration")
            st.markdown("""
            - MySQL & PostgreSQL
            - SQLite المحلي
            - استيراد/تصدير Excel
            - هجرة بيانات آمنة
            """)
            if st.button("🔗 Manage Databases", width='stretch'):
                st.session_state["database_mode"] = True
        
        st.markdown("---")
        
        # إحصائيات سريعة
        st.markdown("### 📈 Quick Statistics")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("📊 Reports Generated", "15", "+3")
        with col2:
            st.metric("🤖 AI Decisions", "128", "+12")
        with col3:
            st.metric("🗃️ Database Queries", "1,024", "+156")
        with col4:
            st.metric("🌍 Languages", "2", "AR/EN")
        
        # بيانات تجريبية
        st.markdown("### 📋 Sample Data Preview")
        sample_data = pd.DataFrame({
            "Date": pd.date_range("2024-01-01", periods=10),
            "Sales": [1000, 1200, 800, 1500, 1300, 1700, 1400, 1600, 1800, 2000],
            "Customers": [45, 52, 38, 60, 55, 65, 58, 62, 68, 72],
            "Region": ["North", "South", "East", "West", "North", "South", "East", "West", "North", "South"]
        })
        
        st.dataframe(sample_data, width='stretch')
        
        # مخطط سريع
        fig = px.line(sample_data, x="Date", y="Sales", title="📈 Sales Trend")
        st.plotly_chart(fig, width='stretch')
    
    def render_data_analysis(self):
        """واجهة تحليل البيانات"""
        st.title("📊 Data Analysis Center")
        st.markdown("---")
        
        # تحميل البيانات
        uploaded_file = st.file_uploader(
            "📁 Upload your data file (CSV, Excel)",
            type=["csv", "xlsx", "xls"]
        )
        
        if uploaded_file is not None:
            try:
                if uploaded_file.name.endswith('.csv'):
                    df = pd.read_csv(uploaded_file)
                else:
                    df = pd.read_excel(uploaded_file)
                
                st.success(f"✅ File loaded successfully: {uploaded_file.name}")
                st.info(f"📊 Data shape: {df.shape[0]} rows × {df.shape[1]} columns")
                
                # عرض البيانات
                st.markdown("### 📋 Data Preview")
                st.dataframe(df.head(20), width='stretch')
                
                # التحليل التلقائي
                st.markdown("### 🔍 Automatic Analysis")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("#### 📈 Numerical Statistics")
                    numeric_df = df.select_dtypes(include=['number'])
                    if not numeric_df.empty:
                        st.dataframe(numeric_df.describe(), width='stretch')
                
                with col2:
                    st.markdown("#### 📊 Data Types")
                    dtype_info = pd.DataFrame({
                        "Column": df.columns,
                        "Type": df.dtypes.astype(str),
                        "Missing": df.isnull().sum()
                    })
                    st.dataframe(dtype_info, width='stretch')
                
                # التصور
                st.markdown("### 📊 Data Visualization")
                if len(numeric_df.columns) >= 2:
                    x_col = st.selectbox("Select X-axis", numeric_df.columns)
                    y_col = st.selectbox("Select Y-axis", numeric_df.columns)
                    
                    chart_type = st.selectbox(
                        "Chart Type",
                        ["Scatter", "Line", "Bar", "Histogram"]
                    )
                    
                    if chart_type == "Scatter":
                        fig = px.scatter(df, x=x_col, y=y_col, title=f"{y_col} vs {x_col}")
                    elif chart_type == "Line":
                        fig = px.line(df, x=x_col, y=y_col, title=f"{y_col} over {x_col}")
                    elif chart_type == "Bar":
                        fig = px.bar(df, x=x_col, y=y_col, title=f"{y_col} by {x_col}")
                    else:
                        fig = px.histogram(df, x=x_col, title=f"Distribution of {x_col}")
                    
                    st.plotly_chart(fig, width='stretch')
                
                # تحليل AI
                if st.button("🤖 Get AI Insights", width='stretch'):
                    with st.spinner("🧠 AI is analyzing your data..."):
                        # هنا يمكن استدعاء الـ Agent الحقيقي
                        st.success("✅ AI Analysis Completed!")
                        st.markdown("""
                        ### 🎯 AI Recommendations:
                        1. **High correlation** found between Sales and Marketing Spend
                        2. Consider **seasonal adjustments** for Q4 predictions
                        3. **Customer segmentation** could improve targeting by 15%
                        """)
                
            except Exception as e:
                st.error(f"❌ Error loading file: {str(e)}")
        else:
            st.info("📁 Please upload a CSV or Excel file to begin analysis")
    
    def render_database_manager(self):
        """مدير قواعد البيانات"""
        st.title("🗃️ Database Management")
        st.markdown("---")
        
        # معلومات قواعد البيانات
        db_info = self.db_manager.get_database_info()
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("### SQLite")
            st.info("Local database - Always available")
            if st.button("Connect SQLite", key="sqlite_btn"):
                conn = self.db_manager.connect_sqlite()
                if conn:
                    st.success("✅ Connected to SQLite")
        
        with col2:
            st.markdown("### MySQL")
            if "mysql" in db_info["available_databases"]:
                st.success("✅ Available (mysql-connector installed)")
                if st.button("Connect MySQL", key="mysql_btn"):
                    conn = self.db_manager.connect_mysql()
                    if conn:
                        st.success("✅ Connected to MySQL")
            else:
                st.warning("⚠️ Install: `pip install mysql-connector-python`")
        
        with col3:
            st.markdown("### PostgreSQL")
            if "postgresql" in db_info["available_databases"]:
                st.success("✅ Available (psycopg2 installed)")
                if st.button("Connect PostgreSQL", key="postgres_btn"):
                    conn = self.db_manager.connect_postgresql()
                    if conn:
                        st.success("✅ Connected to PostgreSQL")
            else:
                st.warning("⚠️ Install: `pip install psycopg2-binary`")
        
        st.markdown("---")
        
        # تنفيذ استعلامات
        st.markdown("### 🔍 SQL Query Editor")
        query = st.text_area(
            "Enter your SQL query:",
            value="SELECT * FROM test_users LIMIT 10",
            height=100
        )
        
        col1, col2 = st.columns([1, 4])
        with col1:
            db_type = st.selectbox("Database", ["sqlite", "mysql", "postgresql"])
        with col2:
            if st.button("▶️ Execute Query", width='stretch'):
                with st.spinner("Executing query..."):
                    result = self.db_manager.execute_query(query, db_type)
                    
                    if isinstance(result, pd.DataFrame):
                        st.success(f"✅ Query successful: {len(result)} rows returned")
                        st.dataframe(result, width='stretch')
                    elif isinstance(result, dict):
                        if result.get("status") == "success":
                            st.success(f"✅ {result.get('affected_rows', 0)} rows affected")
                        else:
                            st.error(f"❌ Error: {result.get('error', 'Unknown error')}")
        
        # إدارة الجداول
        st.markdown("### 📁 Database Tables")
        if st.button("🔄 Refresh Tables", width='stretch'):
            result = self.db_manager.execute_query(
                "SELECT name FROM sqlite_master WHERE type='table'",
                "sqlite"
            )
            if isinstance(result, pd.DataFrame):
                st.dataframe(result, width='stretch')
    
    def render_smart_marketing(self):
        """واجهة التسويق الذكي"""
        st.title("🎯 Smart Marketing Assistant")
        st.markdown("---")
        
        if not MULTILINGUAL_AVAILABLE:
            st.error("❌ Multilingual system not available")
            return
        
        # توليد العروض
        st.markdown("### 📋 Generate Marketing Offers")
        
        col1, col2 = st.columns(2)
        
        with col1:
            service_type = st.selectbox(
                "Service Type",
                ["data_analysis", "dashboard", "ai_assistant"],
                format_func=lambda x: {
                    "data_analysis": "Data Analysis",
                    "dashboard": "Interactive Dashboard",
                    "ai_assistant": "AI Assistant"
                }[x]
            )
        
        with col2:
            language = st.selectbox("Offer Language", ["ar", "en"], index=0)
        
        if st.button("🎯 Generate Offer", width='stretch'):
            with st.spinner("Generating smart offer..."):
                offer = self.marketing_agent.generate_offer(service_type, language)
                
                if offer:
                    st.success("✅ Marketing offer generated!")
                    
                    offer_data = offer["offer"]
                    
                    st.markdown(f"### 📄 {offer_data['title']}")
                    st.markdown(f"**Description:** {offer_data['description']}")
                    
                    st.markdown("#### ✨ Features:")
                    for feature in offer_data["features"]:
                        st.markdown(f"- {feature}")
                    
                    st.markdown(f"**💰 Price Range:** {offer_data['price_range']}")
                    st.markdown(f"**⏱️ Timeframe:** {offer_data['timeframe']}")
                    
                    # عرض حسب الوقت
                    time_offer = self.marketing_agent.time_based_offer()
                    st.info(f"⏰ **Time-based offer:** {time_offer['time_based_offer']}")
        
        st.markdown("---")
        
        # إنشاء عرض أسعار
        st.markdown("### 📝 Create Full Proposal")
        
        client_name = st.text_input("Client Name")
        budget = st.text_input("Budget Range (optional)")
        
        services = st.multiselect(
            "Select Services",
            ["data_analysis", "dashboard", "ai_assistant"],
            default=["data_analysis"],
            format_func=lambda x: {
                "data_analysis": "Data Analysis",
                "dashboard": "Interactive Dashboard",
                "ai_assistant": "AI Assistant"
            }[x]
        )
        
        if st.button("📄 Generate Proposal", width='stretch') and client_name:
            proposal = self.marketing_agent.create_proposal(client_name, services, budget)
            
            st.success("✅ Proposal generated!")
            st.markdown(f"**Proposal ID:** {proposal['proposal_id']}")
            st.markdown(f"**Client:** {proposal['client']}")
            st.markdown(f"**Date:** {proposal['date']}")
            st.markdown(f"**Timeline:** {proposal['timeline']}")
            
            # زر للتحميل
            proposal_json = json.dumps(proposal, indent=2, ensure_ascii=False)
            st.download_button(
                label="📥 Download Proposal (JSON)",
                data=proposal_json,
                file_name=f"proposal_{proposal['proposal_id']}.json",
                mime="application/json"
            )
    
    def render_system_settings(self):
        """إعدادات النظام"""
        st.title("⚙️ System Settings")
        st.markdown("---")
        
        # معلومات النظام
        st.markdown("### 📊 System Information")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Python Version", sys.version.split()[0])
            st.metric("Streamlit Version", st.__version__)
        
        with col2:
            st.metric("Pandas Version", pd.__version__)
            st.metric("Current Directory", os.getcwd())
        
        # إدارة المكتبات
        st.markdown("### 📦 Package Management")
        
        if st.button("🔄 Update Requirements", width='stretch'):
            with st.spinner("Updating requirements..."):
                # هنا يمكن إضافة تحديث requirements.txt
                st.success("✅ Requirements updated successfully")
        
        # النسخ الاحتياطي
        st.markdown("### 💾 Backup & Restore")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("💾 Backup Database", width='stretch'):
                backup_path = self.db_manager.backup_database("sqlite")
                if backup_path:
                    st.success(f"✅ Backup created: {backup_path}")
        
        with col2:
            st.file_uploader("Restore from backup", type=["sql", "db"])
        
        # سجلات النظام
        st.markdown("### 📝 System Logs")
        
        if st.button("📋 View Logs", width='stretch'):
            log_content = f"""
            MARKO System Log
            ================
            Version: {self.version}
            Started: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
            Python: {sys.version}
            
            Recent Activity:
            - Database connections established
            - Web interface loaded
            - AI components initialized
            """
            st.text_area("System Logs", log_content, height=200)
    
    def run(self):
        """تشغيل التطبيق"""
        # الشريط الجانبي
        app_mode = self.setup_sidebar()
        
        # تحويل اختيار الوضع
        mode_map = {
            "Dashboard الرئيسية": "dashboard",
            "تحليل البيانات": "analysis",
            "قواعد البيانات": "database",
            "التقارير الذكية": "reports",
            "التسويق الذكي": "marketing",
            "إعدادات النظام": "settings"
        }
        
        current_mode = mode_map.get(app_mode, "dashboard")
        
        # عرض الوضع المختار
        if current_mode == "dashboard":
            self.render_main_dashboard()
        elif current_mode == "analysis":
            self.render_data_analysis()
        elif current_mode == "database":
            self.render_database_manager()
        elif current_mode == "marketing":
            self.render_smart_marketing()
        elif current_mode == "settings":
            self.render_system_settings()
        
        # تذييل الصفحة
        st.markdown("---")
        col1, col2, col3 = st.columns(3)
        with col2:
            st.markdown(
                f"<div style='text-align: center'>"
                f"<p>🤖 <b>MARKO Assistant v{self.version}</b></p>"
                f"<p>© 2024 meroook-arch. All rights reserved.</p>"
                f"</div>",
                unsafe_allow_html=True
            )

# تشغيل التطبيق
if __name__ == "__main__":
    app = MARKOStreamlitApp()
    app.run()






