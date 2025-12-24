import streamlit as st
import json
import os
from datetime import datetime
import pandas as pd
from lang_manager import LanguageManager

# تهيئة مدير اللغات
lang_manager = LanguageManager()

# إعداد صفحة Streamlit
st.set_page_config(
    page_title=lang_manager.get_text("app_title"),
    page_icon="📊",
    layout="wide"
)

# شريط جانبي لاختيار اللغة
with st.sidebar:
    st.markdown("### 🌐 اللغة / Language")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("العربية 🇸🇦"):
            lang_manager.switch_language("ar")
            st.rerun()
    with col2:
        if st.button("English 🇺🇸"):
            lang_manager.switch_language("en")
            st.rerun()
    
    st.divider()

# ترويسة الصفحة مع اللوغو
col_logo, col_title = st.columns([1, 3])
with col_logo:
    logo_path = os.path.join(os.path.expanduser("~"), "Desktop", "marko.png")
    if os.path.exists(logo_path):
        st.image(logo_path, width=100)
    else:
        st.markdown("### 📊")

with col_title:
    st.title(lang_manager.get_text("app_title"))
    st.caption(lang_manager.get_text("welcome"))

# عرض الوقت والتاريخ
time_col, date_col = st.columns(2)
with time_col:
    st.metric("🕒 الوقت", datetime.now().strftime("%H:%M:%S"))
with date_col:
    st.metric("📅 التاريخ", datetime.now().strftime("%Y-%m-%d"))



# قسم رفع الملفات
st.markdown("---")
st.header("📁 " + lang_manager.get_text("upload"))

uploaded_file = st.file_uploader(
    lang_manager.get_text("select_file"),
    type=["csv", "xlsx", "xls"]
)

if uploaded_file is not None:
    # حفظ الملف
    save_path = os.path.join("C:\\MARKO\\data", uploaded_file.name)
    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    # تحليل معلومات الملف
    file_size = uploaded_file.size / 1024  # KB
    st.success(f"{lang_manager.get_text('file_uploaded')}")
    st.info(f"📝 **{lang_manager.get_text('file')}:** {uploaded_file.name}")
    st.info(f"📊 **{lang_manager.get_text('size')}:** {file_size:.2f} KB")
    st.info(f"📁 **{lang_manager.get_text('saved_to')}:** {save_path}")
    
    # معاينة البيانات
    if uploaded_file.name.endswith('.csv'):
        df = pd.read_csv(uploaded_file)
    elif uploaded_file.name.endswith(('.xlsx', '.xls')):
        df = pd.read_excel(uploaded_file)
    
    st.subheader("📋 " + lang_manager.get_text("data_preview"))
    st.dataframe(df.head(), use_container_width=True)
    
    # إحصائيات أساسية
    st.subheader("📈 " + lang_manager.get_text("basic_stats"))
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(lang_manager.get_text("rows"), df.shape[0])
    with col2:
        st.metric(lang_manager.get_text("columns"), df.shape[1])
    with col3:
        st.metric(lang_manager.get_text("missing"), df.isnull().sum().sum())
