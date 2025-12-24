# MARKO Interactive Dashboard - لوحة تحكم تفاعلية
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os
from datetime import datetime
from lang_manager import LanguageManager

class AdvancedDashboard:
    def __init__(self):
        """تهيئة الداشبورد المتقدم"""
        self.lang_manager = LanguageManager()
        self.setup_page()
    
    def setup_page(self):
        """إعداد صفحة Streamlit"""
        st.set_page_config(
            page_title=self.lang_manager.get_text("dashboard"),
            page_icon="📈",
            layout="wide",
            initial_sidebar_state="expanded"
        )
        
        # CSS مخصص
        st.markdown("""
        <style>
        .main { background-color: #0e1117; }
        .stButton>button { background-color: #006400; color: white; }
        .metric-card { background-color: #1e1e1e; padding: 20px; border-radius: 10px; }
        </style>
        """, unsafe_allow_html=True)
    
    def display_header(self):
        """عرض ترويسة الداشبورد"""
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col1:
            logo_path = os.path.join(os.path.expanduser("~"), "Desktop", "marko.png")
            if os.path.exists(logo_path):
                st.image(logo_path, width=100)
            else:
                st.markdown("### 📊")
        
        with col2:
            st.title(self.lang_manager.get_text("dashboard"))
            st.caption(f"آخر تحديث: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        with col3:
            st.metric("🕒 الوقت", datetime.now().strftime("%H:%M:%S"))
    
    def display_metrics(self, data_file=None):
        """عرض المقاييس الأساسية"""
        st.subheader("📊 المقاييس الرئيسية")
        
        cols = st.columns(4)
        
        with cols[0]:
            st.metric("ملفات البيانات", "5", "+2")
        
        with cols[1]:
            st.metric("التنظيفات", "12", "↗️ 8%")
        
        with cols[2]:
            st.metric("التحليلات", "23", "↗️ 15%")
        
        with cols[3]:
            st.metric("التقارير", "7", "↗️ 3%")
        
        if data_file and os.path.exists(data_file):
            try:
                df = pd.read_csv(data_file, encoding='utf-8')
                
                st.subheader("📈 إحصائيات الملف")
                stats_cols = st.columns(3)
                
                with stats_cols[0]:
                    st.metric("الصفوف", df.shape[0])
                
                with stats_cols[1]:
                    st.metric("الأعمدة", df.shape[1])
                
                with stats_cols[2]:
                    st.metric("القيم الفارغة", df.isnull().sum().sum())
            
            except:
                pass
    
    def create_charts(self, data_file=None):
        """إنشاء الرسوم البيانية"""
        st.subheader("📊 الرسوم البيانية")
        
        tab1, tab2, tab3 = st.tabs(["مخطط الأعمدة", "مخطط الخطوط", "مخطط الانتشار"])
        
        with tab1:
            self.create_bar_chart(data_file)
        
        with tab2:
            self.create_line_chart(data_file)
        
        with tab3:
            self.create_scatter_chart(data_file)
    
    def create_bar_chart(self, data_file):
        """إنشاء مخطط الأعمدة"""
        st.write("مخطط الأعمدة - توزيع البيانات")
        
        if data_file and os.path.exists(data_file):
            try:
                df = pd.read_csv(data_file, encoding='utf-8')
                
                # البحث عن أعمدة مناسبة
                numeric_cols = df.select_dtypes(include=['number']).columns
                categorical_cols = df.select_dtypes(include=['object']).columns
                
                if len(numeric_cols) > 0 and len(categorical_cols) > 0:
                    col1 = st.selectbox("اختر العمود الفئوي:", categorical_cols)
                    col2 = st.selectbox("اختر العمود الرقمي:", numeric_cols)
                    
                    fig = px.bar(
                        df, 
                        x=col1, 
                        y=col2,
                        title=f"{col1} vs {col2}",
                        color=col1,
                        template="plotly_dark"
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.info("البيانات غير مناسبة لمخطط الأعمدة")
            
            except Exception as e:
                st.error(f"خطأ في إنشاء المخطط: {e}")
        else:
            st.info("قم بتحميل ملف بيانات لعرض الرسوم البيانية")
    
    def create_line_chart(self, data_file):
        """إنشاء مخطط الخطوط"""
        st.write("مخطط الخطوط - الاتجاهات الزمنية")
        
        if data_file and os.path.exists(data_file):
            try:
                df = pd.read_csv(data_file, encoding='utf-8')
                
                # البحث عن أعمدة زمنية
                date_cols = [col for col in df.columns if 'date' in col.lower() or 
                           'time' in col.lower() or 'year' in col.lower()]
                
                numeric_cols = df.select_dtypes(include=['number']).columns
                
                if len(date_cols) > 0 and len(numeric_cols) > 0:
                    date_col = st.selectbox("اختر عمود التاريخ:", date_cols)
                    value_col = st.selectbox("اختر عمود القيم:", numeric_cols)
                    
                    fig = px.line(
                        df, 
                        x=date_col, 
                        y=value_col,
                        title=f"اتجاه {value_col} عبر الزمن",
                        template="plotly_dark"
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.info("البيانات غير مناسبة لمخطط الخطوط")
            
            except:
                st.info("تحقق من تنسيق البيانات")
        else:
            st.info("قم بتحميل ملف بيانات لعرض الرسوم البيانية")
    
    def create_scatter_chart(self, data_file):
        """إنشاء مخطط الانتشار"""
        st.write("مخطط الانتشار - العلاقات بين المتغيرات")
        
        if data_file and os.path.exists(data_file):
            try:
                df = pd.read_csv(data_file, encoding='utf-8')
                
                numeric_cols = df.select_dtypes(include=['number']).columns
                
                if len(numeric_cols) >= 2:
                    x_col = st.selectbox("اختر محور X:", numeric_cols, key="scatter_x")
                    y_col = st.selectbox("اختر محور Y:", numeric_cols, key="scatter_y")
                    
                    fig = px.scatter(
                        df,
                        x=x_col,
                        y=y_col,
                        title=f"العلاقة بين {x_col} و {y_col}",
                        template="plotly_dark",
                        trendline="ols"
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.info("تحتاج إلى عمودين رقميين على الأقل")
            
            except:
                st.info("تحقق من تنسيق البيانات")
        else:
            st.info("قم بتحميل ملف بيانات لعرض الرسوم البيانية")
    
    def display_file_upload(self):
        """عرض قسم رفع الملفات"""
        st.subheader("📁 رفع وتحليل الملفات")
        
        uploaded_file = st.file_uploader(
            "اختر ملف البيانات",
            type=["csv", "xlsx"],
            key="dashboard_upload"
        )
        
        if uploaded_file is not None:
            # حفظ الملف
            save_path = os.path.join("C:\\MARKO\\data", uploaded_file.name)
            
            with open(save_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            
            st.success(f"تم رفع الملف: {uploaded_file.name}")
            
            return save_path
        
        return None
    
    def display_quick_actions(self):
        """عرض الإجراءات السريعة"""
        st.subheader("⚡ إجراءات سريعة")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            if st.button("🧹 تنظيف البيانات", use_container_width=True):
                st.session_state.action = "clean"
        
        with col2:
            if st.button("📊 تحليل كامل", use_container_width=True):
                st.session_state.action = "analyze"
        
        with col3:
            if st.button("🤖 استشارة AI", use_container_width=True):
                st.session_state.action = "ai"
        
        with col4:
            if st.button("📄 إنشاء تقرير", use_container_width=True):
                st.session_state.action = "report"
    
    def run(self):
        """تشغيل الداشبورد"""
        self.display_header()
        
        # الشريط الجانبي
        with st.sidebar:
            st.markdown("### ⚙️ الإعدادات")
            
            # اختيار اللغة
            lang_option = st.radio(
                "اللغة",
                ["العربية 🇸🇦", "English 🇺🇸"],
                index=0 if self.lang_manager.current_lang == "ar" else 1
            )
            
            if lang_option == "English 🇺🇸":
                self.lang_manager.switch_language("en")
                st.rerun()
            
            # اختيار الثيم
            theme = st.selectbox(
                "السمة",
                ["داكن (افتراضي)", "فاتح", "أخضر"]
            )
            
            st.divider()
            
            # روابط سريعة
            st.markdown("### 🔗 روابط سريعة")
            st.markdown("[📁 مجلد البيانات](file:///C:/MARKO/data)")
            st.markdown("[📄 التقارير](file:///C:/MARKO/exports)")
            st.markdown("[⚙️ الإعدادات](file:///C:/MARKO)")
        
        # المحتوى الرئيسي
        col_left, col_right = st.columns([2, 1])
        
        with col_left:
            # رفع الملفات
            current_file = self.display_file_upload()
            
            # المقاييس
            self.display_metrics(current_file)
            
            # الرسوم البيانية
            self.create_charts(current_file)
        
        with col_right:
            # الإجراءات السريعة
            self.display_quick_actions()
            
            # الإشعارات
            st.subheader("🔔 الإشعارات")
            
            notifications = [
                "✅ تم تحديث نظام اللغات",
                "📊 أضيفت رسوم بيانية جديدة",
                "🤖 AI Assistant جاهز للاستخدام",
                "🧹 وظيفة التنظيف محسنة"
            ]
            
            for notice in notifications:
                st.info(notice)
            
            # حالة النظام
            st.subheader("🟢 حالة النظام")
            
            system_status = {
                "قاعدة البيانات": "🟢 نشط",
                "معالجة البيانات": "🟢 جاهز",
                "التحليل": "🟢 جاهز",
                "التقارير": "🟢 جاهز",
                "AI Assistant": "🟢 جاهز"
            }
            
            for component, status in system_status.items():
                st.markdown(f"**{component}**: {status}")

# تشغيل الداشبورد
if __name__ == "__main__":
    dashboard = AdvancedDashboard()
    dashboard.run()