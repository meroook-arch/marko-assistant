import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import time

# ===== إعداد الصفحة =====
st.set_page_config(
    page_title="MARKO - النظام الكامل",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ===== تصميم أخضر-أسود ثابت =====
st.markdown("""
<style>
    /* خلفية سوداء */
    .stApp {
        background-color: #000000 !important;
    }
    
    /* كل النصوص خضراء */
    h1, h2, h3, h4, h5, h6, p, div, span, label {
        color: #00FF00 !important;
    }
    
    /* الأزرار */
    .stButton > button {
        background-color: #000000 !important;
        color: #00FF00 !important;
        border: 2px solid #00FF00 !important;
        border-radius: 5px;
        padding: 10px 20px;
        font-weight: bold;
    }
    
    .stButton > button:hover {
        background-color: #00FF00 !important;
        color: #000000 !important;
    }
    
    /* الشريط الجانبي */
    section[data-testid="stSidebar"] {
        background-color: #111111 !important;
        border-right: 2px solid #00FF00 !important;
    }
    
    /* الكروت */
    .stCard {
        background-color: #111111 !important;
        border: 1px solid #00FF00 !important;
        border-radius: 10px;
        padding: 20px;
    }
</style>
""", unsafe_allow_html=True)

# ===== العنوان الرئيسي =====
st.title("🚀 نظام MARKO الكامل")
st.markdown(f"**التاريخ والوقت:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

# ===== الشريط الجانبي =====
with st.sidebar:
    st.header("⚙️ الإعدادات")
    
    # اللغة
    language = st.radio("اللغة:", ["العربية 🇸🇦", "English 🇺🇸"], index=0)
    
    # وضع التشغيل
    mode = st.selectbox("وضع التشغيل:", ["عادي", "متقدم", "تقرير سريع"])
    
    # زر التشغيل
    if st.button("🚀 تشغيل النظام", type="primary", use_container_width=True):
        st.sidebar.success("جاري التشغيل...")
        time.sleep(1)
        st.rerun()

# ===== التبويبات الرئيسية =====
tab1, tab2, tab3, tab4 = st.tabs(["📊 لوحة التحكم", "📁 الملفات", "🤖 المساعد", "📈 التقارير"])

with tab1:
    st.header("لوحة تحكم الأعمال")
    
    # مقاييس سريعة
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("المبيعات", "125,000 ر.س", "+15%")
    with col2:
        st.metric("العملاء", "342", "+8%")
    with col3:
        st.metric("الأرباح", "45,200 ر.س", "+12%")
    
    # رسم بياني
    st.subheader("تحليل الأداء")
    chart_data = pd.DataFrame(
        np.random.randn(30, 3),
        columns=["المبيعات", "المصاريف", "الأرباح"]
    )
    st.line_chart(chart_data)

with tab2:
    st.header("إدارة الملفات")
    
    # رفع ملف
    uploaded_file = st.file_uploader("ارفع ملف CSV أو Excel", type=["csv", "xlsx", "xls"])
    
    if uploaded_file is not None:
        st.success(f"✅ تم رفع الملف: {uploaded_file.name}")
        
        # قراءة الملف
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
        
        # عرض البيانات
        st.subheader("معاينة البيانات")
        st.dataframe(df.head(10))
        
        # تحميل كـ CSV
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 تحميل كـ CSV",
            data=csv,
            file_name="data_export.csv",
            mime="text/csv"
        )

with tab3:
    st.header("المساعد الذكي")
    
    # سؤال المستخدم
    user_input = st.text_input("اسأل المساعد الذكي:")
    
    if user_input:
        with st.chat_message("user"):
            st.write(user_input)
        
        with st.chat_message("assistant"):
            st.write(f"**تحليل سؤالك:** '{user_input}'")
            st.write("""
            **نتيجة التحليل:**
            1. بيانات المبيعات تظهر نمواً بنسبة 15%
            2. العملاء الجدد: 42 عميل هذا الشهر
            3. التوصية: زيادة الميزانية التسويقية بنسبة 10%
            """)
            
            # خيارات تنفيذية
            if st.button("إنشاء تقرير"):
                st.success("✅ تم إنشاء التقرير في تبويب 'التقارير'")

with tab4:
    st.header("التقارير والذكاء الاصطناعي")
    
    # أنواع التقارير
    report_type = st.selectbox("نوع التقرير:", [
        "تقرير مبيعات", 
        "تقرير عملاء", 
        "تحليل الأرباح",
        "تقرير شامل"
    ])
    
    # إنشاء تقرير
    if st.button("إنشاء التقرير الآن", type="primary"):
        with st.spinner("جاري إنشاء التقرير..."):
            time.sleep(2)
            
            # تقرير وهمي
            report_data = pd.DataFrame({
                'الشهر': ['يناير', 'فبراير', 'مارس', 'أبريل'],
                'المبيعات': [100000, 110000, 125000, 130000],
                'الأرباح': [35000, 38000, 45200, 48000]
            })
            
            st.success("✅ تم إنشاء التقرير بنجاح!")
            st.dataframe(report_data)
            
            # رسم بياني
            st.bar_chart(report_data.set_index('الشهر'))

# ===== تذييل الصفحة =====
st.divider()
col_left, col_center, col_right = st.columns(3)
with col_center:
    st.caption(f"© نظام MARKO | {datetime.now().year} | الإصدار 1.0")
    st.caption("يعمل بدون اتصال بالإنترنت")

st.success("✅ نظام MARKO يعمل بنجاح! اختر تبويباً لبدء العمل.")
