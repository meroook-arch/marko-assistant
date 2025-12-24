# ===== واجهة MARKO المحسنة =====
# واجهة جديدة تماماً - لا تؤثر على النظام الأساسي

import streamlit as st
import pandas as pd
import sys
import os

# إضافة الملفات الجديدة
sys.path.append(os.path.dirname(__file__))

# استيراد الميزات المحسنة
try:
    from enhanced_features import enhanced_system
    ENHANCED_AVAILABLE = True
except:
    ENHANCED_AVAILABLE = False

# استيراد النظام الأساسي (إذا كان موجوداً)
try:
    from agent_layer.agent_core import ai_manager
    AI_AVAILABLE = True
except:
    AI_AVAILABLE = False

# ===== إعداد الصفحة =====
st.set_page_config(
    page_title="MARKO Pro - الإصدار المحسن",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ===== التصميم المحسن =====
st.markdown("""
<style>
/* التصميم الأساسي */
.stApp {
    background: linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 100%);
    color: #00ff88;
}

/* العناوين */
h1, h2, h3 {
    color: #00ff88 !important;
    border-bottom: 2px solid #00ff88;
    padding-bottom: 10px;
}

/* الأزرار المحسنة */
.stButton > button {
    background: linear-gradient(45deg, #006633, #00aa55) !important;
    color: white !important;
    font-weight: bold !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 12px 24px !important;
    transition: all 0.3s ease !important;
}

.stButton > button:hover {
    background: linear-gradient(45deg, #00aa55, #00ff88) !important;
    transform: translateY(-2px);
    box-shadow: 0 5px 15px rgba(0, 255, 136, 0.4);
}

/* الكروت */
.marko-pro-card {
    background: rgba(0, 40, 0, 0.8) !important;
    border: 1px solid #00ff88 !important;
    border-radius: 12px !important;
    padding: 20px !important;
    margin: 15px 0 !important;
    backdrop-filter: blur(10px);
}

/* الجداول */
.stDataFrame {
    background: rgba(0, 20, 0, 0.9) !important;
    border: 1px solid #00aa55 !important;
    border-radius: 8px !important;
}
</style>
""", unsafe_allow_html=True)

# ===== الوظائف الرئيسية =====
def main():
    st.title("🚀 MARKO Pro - النظام المحسن")
    st.markdown("### نظام تحليل البيانات الذكي مع ميزات متطورة")
    
    # ===== الشريط الجانبي =====
    with st.sidebar:
        st.markdown("###  لوحة التحكم المتقدمة")
        
        # حالة النظام
        col1, col2 = st.columns(2)
        with col1:
            st.metric("الميزات", "4", "جديدة")
        with col2:
            st.metric("الحالة", "نشط", "")
        
        st.markdown("---")
        
        # التنقل
        page = st.radio(
            " الصفحات:",
            [" الرئيسية", " رفع البيانات", " التحليل المتقدم", " المساعد الذكي", " الميزات الجديدة"]
        )
        
        st.markdown("---")
        
        # معلومات النظام
        if ENHANCED_AVAILABLE:
            st.info(f" {enhanced_system.name} v{enhanced_system.version}")
    
    # ===== محتوى الصفحات =====
    if page == "🏠 الرئيسية":
        show_home()
    
    elif page == "📁 رفع البيانات":
        show_upload()
    
    elif page == "📊 التحليل المتقدم":
        show_advanced_analysis()
    
    elif page == "🤖 المساعد الذكي":
        show_assistant()
    
    elif page == "⚡ الميزات الجديدة":
        show_new_features()

def show_home():
    """الصفحة الرئيسية"""
    st.markdown("""
    <div class='marko-pro-card'>
    <h2> نظام MARKO Pro المحسن</h2>
    <p>نظام متكامل لتحليل البيانات مع ميزات جديدة ومتطورة</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### ✨ الميزات الجديدة:
        
        **📊 التحليل المتقدم**
        - خوارزميات تحليل ذكية
        - اكتشاف الأنماط تلقائياً
        - تقارير تفصيلية
        
        ** مساعد AI محسن**
        - فهم طلباتك بشكل أفضل
        - اقتراحات ذكية
        - تعلم من استخدامك
        
        ** أدوات سريعة**
        - معالجة بيانات فورية
        - تصدير بتنسيقات متعددة
        - تكامل مع أدوات أخرى
        """)
    
    with col2:
        st.markdown("""
        ###  كيفية الاستخدام:
        
        1. **ارفع بياناتك** (CSV/Excel)
        2. **استخدم التحليل المتقدم**
        3. **استشر المساعد الذكي**
        4. **احصل على نتائج فورية**
        
        ###  الدعم:
        - نظام يعمل بدون إنترنت
        - تحديثات مستمرة
        - واجهة عربية كاملة
        """)
    
    # أزرار سريعة
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button(" رفع بيانات سريع", use_container_width=True):
            st.session_state.page = " رفع البيانات"
            st.rerun()
    
    with col2:
        if st.button(" فتح المساعد", use_container_width=True):
            st.session_state.page = " المساعد الذكي"
            st.rerun()
    
    with col3:
        if st.button(" عرض الميزات", use_container_width=True):
            st.session_state.page = " الميزات الجديدة"
            st.rerun()

def show_upload():
    """صفحة رفع البيانات"""
    st.header(" رفع البيانات")
    
    uploaded_file = st.file_uploader("اختر ملف بيانات", type=['csv', 'xlsx', 'xls'])
    
    if uploaded_file is not None:
        try:
            # قراءة الملف
            if uploaded_file.name.endswith('.csv'):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)
            
            # حفظ في الجلسة
            st.session_state.current_data = df
            st.session_state.file_name = uploaded_file.name
            
            st.success(f" تم رفع الملف: {uploaded_file.name}")
            st.write(f"**الأبعاد:** {df.shape[0]} صف × {df.shape[1]} عمود")
            
            # عرض عينة
            with st.expander(" عرض عينة من البيانات"):
                st.dataframe(df.head(10))
                
        except Exception as e:
            st.error(f" خطأ: {str(e)}")
    else:
        st.info(" اختر ملف بيانات لبدء التحليل")

def show_advanced_analysis():
    """صفحة التحليل المتقدم"""
    st.header(" التحليل المتقدم")
    
    if 'current_data' not in st.session_state:
        st.warning(" يرجى رفع بيانات أولاً")
        return
    
    df = st.session_state.current_data
    
    if ENHANCED_AVAILABLE:
        tab1, tab2, tab3 = st.tabs([" التحليل الذكي", " اكتشاف الأنماط", " التقرير السريع"])
        
        with tab1:
            if st.button("تشغيل التحليل الذكي", use_container_width=True):
                with st.spinner("جارٍ تحليل البيانات..."):
                    results = enhanced_system.smart_data_analysis(df)
                    
                    st.success(" اكتمل التحليل")
                    st.json(results["analysis_results"])
        
        with tab2:
            # اكتشاف الأنماط البسيطة
            st.subheader(" الأنماط في بياناتك")
            
            for col in df.columns:
                if df[col].dtype == 'object':
                    unique_count = df[col].nunique()
                    st.write(f"**{col}:** {unique_count} قيمة فريدة")
                    
                    if unique_count < 10:
                        values = df[col].value_counts()
                        st.bar_chart(values)
        
        with tab3:
            report_type = st.selectbox("نوع التقرير:", ["ملخص", "مفصل"])
            
            if st.button("إنشاء التقرير", use_container_width=True):
                report = enhanced_system.generate_quick_report(df, report_type)
                st.success(f" تم إنشاء تقرير {report_type}")
                st.json(report)
    else:
        st.warning("الميزات المتقدمة غير متوفرة")

def show_assistant():
    """صفحة المساعد الذكي"""
    st.header(" المساعد الذكي")
    
    if AI_AVAILABLE:
        # تهيئة سجل المحادثة
        if 'chat_history' not in st.session_state:
            st.session_state.chat_history = []
        
        # عرض السجل
        for chat in st.session_state.chat_history[-5:]:
            if chat['sender'] == 'user':
                st.markdown(f"**أنت:** {chat['message']}")
            else:
                st.markdown(f"**المساعد:** {chat['message']}")
        
        # إدخال الرسالة
        user_input = st.text_input("اكتب رسالتك:", placeholder="اسأل عن تحليل البيانات أو أي استفسار...")
        
        if st.button("إرسال", use_container_width=True) and user_input:
            # إضافة رسالة المستخدم
            st.session_state.chat_history.append({
                'sender': 'user',
                'message': user_input
            })
            
            # الحصول على رد المساعد
            response = ai_manager.process_request('chat', user_input)
            
            # إضافة رد المساعد
            st.session_state.chat_history.append({
                'sender': 'assistant',
                'message': response['message']
            })
            
            st.rerun()
    else:
        st.warning("المساعد الذكي غير متوفر")

def show_new_features():
    """صفحة الميزات الجديدة"""
    st.header(" الميزات الجديدة")
    
    if ENHANCED_AVAILABLE:
        features = enhanced_system.get_available_features()
        
        # عرض الميزات ككروت
        for feature in features:
            with st.container():
                st.markdown(f"""
                <div class='marko-pro-card'>
                <h3>{feature['icon']} {feature['name']}</h3>
                <p>{feature['description']}</p>
                <p><strong>الفئة:</strong> {feature['category']}</p>
                </div>
                """, unsafe_allow_html=True)
                
                if st.button(f"تجربة {feature['name']}", key=feature['id']):
                    st.info(f"جارٍ تشغيل {feature['name']}...")
                    
                    if 'current_data' in st.session_state:
                        if feature['id'] == 'smart_analysis':
                            results = enhanced_system.smart_data_analysis(st.session_state.current_data)
                            st.json(results)
                        elif feature['id'] == 'auto_reports':
                            report = enhanced_system.generate_quick_report(st.session_state.current_data)
                            st.json(report)
                    else:
                        st.warning("يرجى رفع بيانات أولاً")
    else:
        st.warning("الميزات المتقدمة غير متوفرة")

# تشغيل التطبيق
if __name__ == "__main__":
    if 'page' not in st.session_state:
        st.session_state.page = " الرئيسية"
    
    main()
