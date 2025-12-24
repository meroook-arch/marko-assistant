import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# ===== تصميم MARKO الاحترافي الكامل =====
st.set_page_config(
    page_title="نظام MARKO الذكي",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS مخصص بتصميم احترافي
st.markdown("""
<style>
/* الخلفية الرئيسية - أسود فاخر */
.stApp {
    background: linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 100%) !important;
    color: #ffffff !important;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

/* العناوين - أخضر نيون */
h1, h2, h3 {
    color: #00ff88 !important;
    font-weight: 700;
    border-bottom: 2px solid #00ff88;
    padding-bottom: 10px;
    margin-bottom: 20px !important;
}

/* الأزرار الرئيسية */
.stButton > button {
    background: linear-gradient(45deg, #00ff88, #00cc6a) !important;
    color: #000000 !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: bold !important;
    padding: 12px 24px !important;
    font-size: 16px !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 15px rgba(0, 255, 136, 0.3) !important;
}

.stButton > button:hover {
    transform: translateY(-3px) !important;
    box-shadow: 0 6px 20px rgba(0, 255, 136, 0.5) !important;
}

/* الشريط الجانبي */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111111 0%, #1a1a1a 100%) !important;
    border-right: 3px solid #00ff88 !important;
}

/* الكروت والصناديق */
.card {
    background: rgba(30, 30, 30, 0.9) !important;
    border: 1px solid #333333 !important;
    border-radius: 12px !important;
    padding: 20px !important;
    margin: 10px 0 !important;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3) !important;
}

/* الجداول */
.stDataFrame {
    background: rgba(20, 20, 20, 0.9) !important;
    border: 1px solid #333333 !important;
    border-radius: 8px !important;
}

/* المؤشرات */
.metric-card {
    background: linear-gradient(45deg, #111111, #1a1a1a) !important;
    border: 2px solid #00ff88 !important;
    border-radius: 10px !important;
    padding: 15px !important;
    text-align: center !important;
}

.metric-value {
    color: #00ff88 !important;
    font-size: 32px !important;
    font-weight: bold !important;
}

.metric-label {
    color: #cccccc !important;
    font-size: 14px !important;
}

/* علامات التبويب */
.stTabs [data-baseweb="tab-list"] {
    gap: 10px !important;
}

.stTabs [data-baseweb="tab"] {
    background-color: #222222 !important;
    border-radius: 8px 8px 0 0 !important;
    padding: 10px 20px !important;
    border: 1px solid #333333 !important;
}

.stTabs [aria-selected="true"] {
    background-color: #00ff88 !important;
    color: #000000 !important;
    font-weight: bold !important;
}

/* ألوان النصوص */
* {
    color: #ffffff !important;
}

/* الرسومات البيانية */
.js-plotly-plot .plotly {
    background-color: rgba(20, 20, 20, 0.8) !important;
}

/* حقل الإدخال */
.stTextInput > div > div > input {
    background-color: #222222 !important;
    border: 1px solid #444444 !important;
    color: #ffffff !important;
    border-radius: 6px !important;
}

/* انتقاء */
.stSelectbox > div > div {
    background-color: #222222 !important;
    border: 1px solid #444444 !important;
    color: #ffffff !important;
    border-radius: 6px !important;
}

/* ألوان الرسم البياني */
.green-gradient {
    background: linear-gradient(45deg, #00ff88, #00cc6a) !important;
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    background-clip: text !important;
}
</style>
""", unsafe_allow_html=True)

# ===== بيانات حقيقية للعرض =====
@st.cache_data
def generate_realistic_data():
    """إنشاء بيانات واقعية للعرض"""
    # بيانات المبيعات
    dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')
    np.random.seed(42)
    
    sales_data = pd.DataFrame({
        'date': dates,
        'sales': np.random.randint(1000, 5000, len(dates)),
        'customers': np.random.randint(50, 200, len(dates)),
        'revenue': np.random.uniform(5000, 20000, len(dates)),
        'product_category': np.random.choice(['إلكترونيات', 'ملابس', 'أغذية', 'أثاث'], len(dates)),
        'region': np.random.choice(['الرياض', 'جدة', 'الدمام', 'مكة'], len(dates))
    })
    
    # بيانات المنتجات
    products = pd.DataFrame({
        'product': ['لابتوب', 'هاتف', 'تلفزيون', 'ساعة', 'سماعات', 'كاميرا', 'تابلت', 'طابعة'],
        'price': [3000, 1500, 2500, 500, 200, 1200, 800, 400],
        'stock': [50, 120, 30, 200, 150, 40, 90, 60],
        'sales_qty': [120, 300, 80, 450, 200, 100, 180, 120],
        'profit_margin': [0.25, 0.30, 0.20, 0.40, 0.35, 0.28, 0.32, 0.22]
    })
    
    # بيانات العملاء
    customers = pd.DataFrame({
        'customer_id': range(1, 101),
        'name': [f'عميل {i}' for i in range(1, 101)],
        'city': np.random.choice(['الرياض', 'جدة', 'الدمام', 'مكة', 'المدينة'], 100),
        'total_spent': np.random.uniform(500, 10000, 100),
        'visits': np.random.randint(1, 50, 100),
        'last_visit': pd.date_range(start='2024-01-01', periods=100, freq='D')
    })
    
    return sales_data, products, customers

# ===== الواجهة الرئيسية =====
def main():
    st.title(" نظام MARKO الذكي للتحليل المتقدم")
    st.markdown('<div class="green-gradient">نظام متكامل للتحليل والذكاء الاصطناعي</div>', unsafe_allow_html=True)
    
    # شريط جانبي للتحكم
    with st.sidebar:
        st.markdown("###  لوحة التحكم")
        selected_module = st.selectbox(
            "اختر الوحدة:",
            [" لوحة المعلومات", " تحليل المبيعات", " إدارة العملاء", " إدارة المنتجات", " الذكاء الاصطناعي"]
        )
        
        date_range = st.date_input(
            "اختر الفترة الزمنية:",
            [datetime.now() - timedelta(days=30), datetime.now()]
        )
        
        st.markdown("---")
        st.markdown("###  إجراءات سريعة")
        if st.button(" تحديث البيانات", use_container_width=True):
            st.rerun()
        
        if st.button(" تصدير تقرير", use_container_width=True):
            st.success(" جاري تحضير التقرير للتحميل...")
    
    # تحميل البيانات
    sales_data, products, customers = generate_realistic_data()
    
    if selected_module == " لوحة المعلومات":
        st.header(" لوحة المعلومات الرئيسية")
        
        # مؤشرات رئيسية
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.markdown('<div class="metric-card"><div class="metric-label">إجمالي المبيعات</div><div class="metric-value">1.2M </div></div>', unsafe_allow_html=True)
        with col2:
            st.markdown('<div class="metric-card"><div class="metric-label">العملاء النشطين</div><div class="metric-value">4,856</div></div>', unsafe_allow_html=True)
        with col3:
            st.markdown('<div class="metric-card"><div class="metric-label">نسبة النمو</div><div class="metric-value">+18.5%</div></div>', unsafe_allow_html=True)
        with col4:
            st.markdown('<div class="metric-card"><div class="metric-label">المنتجات المباعة</div><div class="metric-value">12,450</div></div>', unsafe_allow_html=True)
        
        st.markdown("---")
        
        # رسوم بيانية
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader(" تطور المبيعات الشهري")
            monthly_sales = sales_data.groupby(sales_data['date'].dt.to_period('M')).agg({
                'sales': 'sum',
                'revenue': 'sum'
            }).reset_index()
            monthly_sales['date'] = monthly_sales['date'].dt.to_timestamp()
            
            fig1 = px.line(monthly_sales, x='date', y='sales',
                         title="المبيعات الشهرية",
                         labels={'sales': 'عدد المبيعات', 'date': 'الشهر'},
                         color_discrete_sequence=['#00ff88'])
            fig1.update_layout(plot_bgcolor='rgba(0,0,0,0)',
                             paper_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig1, use_container_width=True)
        
        with col2:
            st.subheader(" توزيع المبيعات حسب المنتج")
            fig2 = px.bar(products.nlargest(5, 'sales_qty'), 
                         x='product', y='sales_qty',
                         title="أفضل 5 منتجات مبيعاً",
                         labels={'sales_qty': 'الكمية المباعة', 'product': 'المنتج'},
                         color='sales_qty',
                         color_continuous_scale=['#00cc6a', '#00ff88'])
            fig2.update_layout(plot_bgcolor='rgba(0,0,0,0)',
                             paper_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig2, use_container_width=True)
        
        # جدول بيانات حديث
        st.subheader(" أحدث العمليات")
        recent_sales = sales_data.sort_values('date', ascending=False).head(10)
        st.dataframe(recent_sales[['date', 'sales', 'revenue', 'product_category', 'region']],
                    use_container_width=True)
    
    elif selected_module == " تحليل المبيعات":
        st.header(" تحليل المبيعات المتقدم")
        
        tab1, tab2, tab3 = st.tabs([" تحليل زمني", " تحليل جغرافي", " تحليل متقدم"])
        
        with tab1:
            st.subheader("تحليل المبيعات حسب الفترة")
            
            # تحليل يومي/أسبوعي/شهري
            frequency = st.radio("الفترة:", ["يومي", "أسبوعي", "شهري"], horizontal=True)
            
            if frequency == "يومي":
                agg_data = sales_data.groupby('date').agg({'sales': 'sum'}).reset_index()
                title = "المبيعات اليومية"
            elif frequency == "أسبوعي":
                sales_data['week'] = sales_data['date'].dt.to_period('W')
                agg_data = sales_data.groupby('week').agg({'sales': 'sum'}).reset_index()
                agg_data['week'] = agg_data['week'].dt.to_timestamp()
                title = "المبيعات الأسبوعية"
            else:
                sales_data['month'] = sales_data['date'].dt.to_period('M')
                agg_data = sales_data.groupby('month').agg({'sales': 'sum'}).reset_index()
                agg_data['month'] = agg_data['month'].dt.to_timestamp()
                title = "المبيعات الشهرية"
            
            fig = px.area(agg_data, x=agg_data.columns[0], y='sales',
                         title=title,
                         labels={'sales': 'عدد المبيعات'},
                         color_discrete_sequence=['#00ff88'])
            fig.update_layout(plot_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig, use_container_width=True)
        
        with tab2:
            st.subheader("تحليل المبيعات الجغرافي")
            
            # خريطة حرارية
            region_sales = sales_data.groupby('region').agg({
                'sales': 'sum',
                'revenue': 'sum',
                'customers': 'sum'
            }).reset_index()
            
            fig = px.bar(region_sales, x='region', y='sales',
                        color='revenue',
                        title="المبيعات حسب المنطقة",
                        labels={'sales': 'عدد المبيعات', 'region': 'المنطقة'},
                        color_continuous_scale=['#00cc6a', '#00ff88'])
            st.plotly_chart(fig, use_container_width=True)
            
            st.dataframe(region_sales, use_container_width=True)
        
        with tab3:
            st.subheader("تحليل متقدم للمبيعات")
            
            # اختيار متعدد
            selected_categories = st.multiselect(
                "اختر فئات المنتجات:",
                options=sales_data['product_category'].unique(),
                default=sales_data['product_category'].unique()[:2]
            )
            
            if selected_categories:
                filtered_data = sales_data[sales_data['product_category'].isin(selected_categories)]
                category_sales = filtered_data.groupby('product_category').agg({
                    'sales': 'sum',
                    'revenue': 'sum'
                }).reset_index()
                
                fig = px.pie(category_sales, values='revenue', names='product_category',
                            title="توزيع الإيرادات حسب الفئة",
                            color_discrete_sequence=['#00cc6a', '#00ff88', '#00994d', '#33ffaa'])
                st.plotly_chart(fig, use_container_width=True)
    
    elif selected_module == " إدارة العملاء":
        st.header(" إدارة العملاء والولاء")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("قاعدة بيانات العملاء")
            st.dataframe(customers, use_container_width=True)
        
        with col2:
            st.subheader("تحليل العملاء")
            
            # إحصائيات العملاء
            avg_spent = customers['total_spent'].mean()
            top_customer = customers.nlargest(1, 'total_spent').iloc[0]
            
            st.markdown(f"""
            <div class="card">
            <h4> إحصائيات العملاء</h4>
            <p><strong>متوسط الإنفاق:</strong> {avg_spent:,.0f} </p>
            <p><strong>أفضل عميل:</strong> {top_customer['name']}</p>
            <p><strong>إجمالي إنفاقه:</strong> {top_customer['total_spent']:,.0f} </p>
            <p><strong>عدد الزيارات:</strong> {top_customer['visits']}</p>
            </div>
            """, unsafe_allow_html=True)
            
            # توزيع العملاء حسب المدينة
            city_dist = customers['city'].value_counts()
            st.dataframe(city_dist, use_container_width=True)
    
    elif selected_module == " إدارة المنتجات":
        st.header(" إدارة المخزون والمنتجات")
        
        tab1, tab2 = st.tabs(["قائمة المنتجات", "تحليل المخزون"])
        
        with tab1:
            st.subheader("قائمة المنتجات المتاحة")
            
            # إضافة منتج جديد
            with st.expander(" إضافة منتج جديد"):
                col1, col2, col3 = st.columns(3)
                with col1:
                    new_product = st.text_input("اسم المنتج")
                with col2:
                    new_price = st.number_input("السعر", min_value=0.0)
                with col3:
                    new_stock = st.number_input("الكمية", min_value=0)
                
                if st.button("إضافة المنتج"):
                    st.success(f"تمت إضافة {new_product} بنجاح!")
            
            st.dataframe(products, use_container_width=True)
        
        with tab2:
            st.subheader("تحليل المخزون والأرباح")
            
            # تحليل الربحية
            products['total_revenue'] = products['price'] * products['sales_qty']
            products['total_profit'] = products['total_revenue'] * products['profit_margin']
            
            fig = px.scatter(products, x='total_revenue', y='total_profit',
                            size='stock', color='profit_margin',
                            hover_name='product',
                            title="تحليل ربحية المنتجات",
                            labels={'total_revenue': 'الإيرادات', 'total_profit': 'الأرباح'},
                            color_continuous_scale=['#00cc6a', '#00ff88'])
            st.plotly_chart(fig, use_container_width=True)
            
            # تنبيهات المخزون المنخفض
            low_stock = products[products['stock'] < 50]
            if not low_stock.empty:
                st.warning(" انتباه: بعض المنتجات على وشك النفاد!")
                st.dataframe(low_stock[['product', 'stock']], use_container_width=True)
    
    elif selected_module == " الذكاء الاصطناعي":
        st.header(" الذكاء الاصطناعي للتحليل المتقدم")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            <div class="card">
            <h3> تنبؤات المبيعات</h3>
            <p>استخدم الذكاء الاصطناعي للتنبؤ بالمبيعات المستقبلية بناءً على البيانات التاريخية.</p>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button(" تشغيل التنبؤات", use_container_width=True):
                with st.spinner("جارٍ تحليل البيانات وتوليد التنبؤات..."):
                    # محاكاة تحليل ذكي
                    st.success(" اكتمل التحليل!")
                    
                    # عرض نتائج تنبؤية
                    forecast_data = pd.DataFrame({
                        'الشهر': ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو'],
                        'المبيعات المتوقعة': [15000, 16500, 18000, 19500, 21000],
                        'نمو متوقع %': [8.5, 10.0, 9.1, 8.3, 7.7]
                    })
                    st.dataframe(forecast_data, use_container_width=True)
        
        with col2:
            st.markdown("""
            <div class="card">
            <h3> تحليل المشاعر</h3>
            <p>تحليل آراء العملاء وتقييماتهم لاكتشاف اتجاهات السوق.</p>
            </div>
            """, unsafe_allow_html=True)
            
            review_text = st.text_area("أدخل نص التقييم أو الشكوى:")
            if st.button("تحليل المشاعر", use_container_width=True) and review_text:
                # محاكاة تحليل المشاعر
                sentiment_score = np.random.uniform(0, 1)
                if sentiment_score > 0.7:
                    st.success(f" إيجابي ({sentiment_score:.0%}) - رد فعل جيد!")
                elif sentiment_score > 0.4:
                    st.info(f" محايد ({sentiment_score:.0%}) - يحتاج تحسين")
                else:
                    st.error(f" سلبي ({sentiment_score:.0%}) - انتباه فوري مطلوب")
    
    # تذييل الصفحة
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("** الدعم الفني:** support@marko-system.com")
    with col2:
        st.markdown("** الموقع:** www.marko-system.com")
    with col3:
        st.markdown(f"** آخر تحديث:** {datetime.now().strftime('%Y-%m-%d %H:%M')}")

if __name__ == "__main__":
    main()
