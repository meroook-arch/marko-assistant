import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import plotly.express as px
import os
import sys

# إضافة مسار agent_layer للنظام
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

# ===== استيراد نظام الذكاء الاصطناعي =====
try:
    from agent_layer.agent_core import ai_manager, MARKOAgent, AISystemManager
    AI_AVAILABLE = True
except ImportError as e:
    AI_AVAILABLE = False
    st.warning(f"⚠️ AI System: {str(e)}")

# ===== إعداد الصفحة =====
st.set_page_config(
    page_title="MARKO - Smart Data Analysis",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ===== تصميم بسيط =====
st.markdown("""
<style>
.stApp {
    background-color: #0f172a;
    color: #ffffff;
}
h1, h2, h3 {
    color: #38bdf8;
}
.stButton > button {
    background-color: #3b82f6;
    color: white;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# ===== الوظائف المساعدة =====
def safe_read_file(uploaded_file):
    """قراءة الملف بأمان"""
    try:
        if uploaded_file.name.endswith('.csv'):
            return pd.read_csv(uploaded_file)
        elif uploaded_file.name.endswith(('.xlsx', '.xls')):
            return pd.read_excel(uploaded_file)
        else:
            st.error("❌ نوع الملف غير مدعوم")
            return None
    except Exception as e:
        st.error(f"❌ خطأ في قراءة الملف: {str(e)}")
        return None

# ===== الواجهة الرئيسية =====
def main():
    st.title("🤖 MARKO - Smart Data Analysis System")
    st.markdown("### AI-powered data analysis working offline")
    
    # ===== الشريط الجانبي =====
    with st.sidebar:
        st.markdown("### ⚙️ Control Panel")
        
        if AI_AVAILABLE:
            try:
                status = ai_manager.get_status()
                st.success(f"✅ AI Active (v{status['agent_version']})")
            except:
                st.warning("⚠️ AI Status: Checking...")
        
        st.markdown("---")
        
        page = st.radio(
            "Navigation:",
            ["🏠 Home", "📁 Upload Data", "📊 Analysis", "🤖 AI Assistant", "📈 Reports"]
        )
    
    # ===== الصفحات =====
    if page == "🏠 Home":
        show_home()
    
    elif page == "📁 Upload Data":
        show_upload()
    
    elif page == "📊 Analysis":
        show_analysis()
    
    elif page == "🤖 AI Assistant":
        show_assistant()
    
    elif page == "📈 Reports":
        show_reports()

def show_home():
    st.header("🏠 Welcome to MARKO")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### ✨ Features:
        
        **🤖 Smart AI Assistant**
        - Analyzes your data automatically
        - Learns from your usage
        - Works offline
        
        **📊 Data Analysis**
        - Automatic pattern detection
        - Smart insights generation
        - Process optimization
        """)
    
    with col2:
        st.markdown("""
        ### 🚀 Quick Start:
        
        1. **Upload your data** (CSV/Excel)
        2. **Use smart analysis** tools
        3. **Ask AI Assistant** for help
        4. **Get optimized** workflows
        
        ### 📞 Support:
        - AI Assistant available 24/7
        - System learns automatically
        - No internet required
        """)
    
    # Quick buttons
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("📁 Quick Upload", use_container_width=True):
            st.session_state.page = "📁 Upload Data"
            st.rerun()
    
    with col2:
        if st.button("🤖 Talk to Assistant", use_container_width=True):
            st.session_state.page = "🤖 AI Assistant"
            st.rerun()
    
    with col3:
        if st.button("📊 Sample Analysis", use_container_width=True):
            # Create sample data
            sample_data = pd.DataFrame({
                'Sales': np.random.randint(100, 1000, 50),
                'Customers': np.random.randint(10, 100, 50),
                'Month': np.random.choice(['Jan', 'Feb', 'Mar', 'Apr'], 50),
                'Region': np.random.choice(['North', 'South', 'East', 'West'], 50)
            })
            
            st.session_state.current_data = sample_data
            st.session_state.file_name = "Sample Data"
            st.success("✅ Sample data loaded")
            st.dataframe(sample_data.head(10))

def show_upload():
    st.header("📁 Upload Your Data")
    
    uploaded_file = st.file_uploader("Choose a file", type=['csv', 'xlsx', 'xls'])
    
    if uploaded_file is not None:
        with st.spinner("Reading file..."):
            df = safe_read_file(uploaded_file)
            
            if df is not None:
                # Save to session
                st.session_state.current_data = df
                st.session_state.file_name = uploaded_file.name
                
                st.success(f"✅ File uploaded: {uploaded_file.name}")
                st.write(f"**Shape:** {df.shape[0]} rows × {df.shape[1]} columns")
                
                # Show preview
                with st.expander("👁️ Preview Data"):
                    st.dataframe(df.head(10))
                
                # Quick stats
                if st.button("📊 Quick Analysis", use_container_width=True):
                    st.session_state.page = "📊 Analysis"
                    st.rerun()
    
    # Sample data option
    st.markdown("---")
    if st.button("📋 Load Sample Data", use_container_width=True):
        sample_df = pd.DataFrame({
            'Date': pd.date_range('2024-01-01', periods=100),
            'Sales': np.random.randint(100, 1000, 100),
            'Product': np.random.choice(['A', 'B', 'C', 'D'], 100),
            'Region': np.random.choice(['Riyadh', 'Jeddah', 'Dammam'], 100),
            'Cost': np.random.uniform(50, 500, 100)
        })
        
        st.session_state.current_data = sample_df
        st.session_state.file_name = "Sample_Data.csv"
        st.success("✅ Sample data loaded")
        st.dataframe(sample_df.head(10))

def show_analysis():
    st.header("📊 Data Analysis")
    
    if 'current_data' not in st.session_state:
        st.warning("⚠️ Please upload data first from 'Upload Data' page")
        return
    
    df = st.session_state.current_data
    
    # Analysis options
    analysis_type = st.selectbox(
        "Select analysis type:",
        ["Descriptive Statistics", "Pattern Detection", "Data Insights", "Correlation Analysis"]
    )
    
    if st.button("🚀 Run Analysis", use_container_width=True):
        with st.spinner("Analyzing with AI..."):
            if AI_AVAILABLE:
                try:
                    if analysis_type == "Descriptive Statistics":
                        result = ai_manager.process_request('analyze', df, 'descriptive')
                    elif analysis_type == "Pattern Detection":
                        result = ai_manager.process_request('analyze', df, 'patterns')
                    elif analysis_type == "Data Insights":
                        result = ai_manager.process_request('insights', df, 'auto')
                    else:
                        # Basic correlation for non-AI
                        if df.select_dtypes(include=[np.number]).shape[1] >= 2:
                            corr = df.corr()
                            result = {'success': True, 'correlation': corr.to_dict()}
                        else:
                            result = {'success': False, 'error': 'Not enough numeric columns'}
                    
                    if result.get('success'):
                        st.success("✅ Analysis complete!")
                        
                        # Display results
                        if 'summary' in result:
                            st.subheader("📋 Data Summary")
                            st.json(result['summary'])
                        
                        elif 'patterns' in result:
                            st.subheader("🔍 Patterns Found")
                            for pattern in result['patterns'][:5]:
                                st.info(f"**{pattern['type']}**: {pattern}")
                        
                        elif 'insights' in result:
                            st.subheader("💡 Insights")
                            for insight in result['insights']:
                                st.write(f"• {insight}")
                        
                        elif 'correlation' in result:
                            st.subheader("📈 Correlation Matrix")
                            st.dataframe(pd.DataFrame(result['correlation']))
                    
                    else:
                        st.error(f"❌ Analysis failed: {result.get('error', 'Unknown error')}")
                
                except Exception as e:
                    st.error(f"❌ AI Analysis error: {str(e)}")
                    # Fallback to basic analysis
                    st.subheader("📊 Basic Statistics")
                    st.dataframe(df.describe())
            else:
                # Basic analysis without AI
                st.subheader("📊 Basic Statistics")
                st.dataframe(df.describe())
                
                st.subheader("📈 Data Preview")
                st.dataframe(df.head(10))

def show_assistant():
    st.header("🤖 AI Assistant")
    
    if not AI_AVAILABLE:
        st.error("❌ AI System is not available")
        st.info("Please check if the AI system is properly installed")
        return
    
    # Initialize chat history
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    
    # Display chat history
    for chat in st.session_state.chat_history[-5:]:
        if chat['sender'] == 'user':
            st.markdown(f"**You:** {chat['message']}")
        else:
            st.markdown(f"**Assistant:** {chat['message']}")
    
    # Chat input
    col1, col2 = st.columns([4, 1])
    with col1:
        user_input = st.text_input("Your message:", placeholder="Ask about data analysis, optimizations...")
    
    with col2:
        send_button = st.button("Send", use_container_width=True)
    
    if send_button and user_input:
        # Add user message
        st.session_state.chat_history.append({
            'sender': 'user',
            'message': user_input,
            'time': datetime.now().strftime("%H:%M")
        })
        
        # Get AI response
        with st.spinner("Thinking..."):
            try:
                response = ai_manager.process_request('chat', user_input)
                
                # Add assistant response
                st.session_state.chat_history.append({
                    'sender': 'assistant',
                    'message': response['message'],
                    'suggestions': response.get('suggestions', []),
                    'time': datetime.now().strftime("%H:%M")
                })
                
                st.rerun()
            except Exception as e:
                st.error(f"❌ Assistant error: {str(e)}")
    
    # Quick suggestions
    st.markdown("---")
    st.markdown("💡 **Quick Questions:**")
    
    suggestions = [
        "How to analyze sales data?",
        "Best way to clean data?",
        "Create automatic reports",
        "Find patterns in my data"
    ]
    
    cols = st.columns(2)
    for idx, suggestion in enumerate(suggestions):
        with cols[idx % 2]:
            if st.button(suggestion, use_container_width=True):
                st.session_state.chat_history.append({
                    'sender': 'user',
                    'message': suggestion,
                    'time': datetime.now().strftime("%H:%M")
                })
                
                with st.spinner("Thinking..."):
                    response = ai_manager.process_request('chat', suggestion)
                    
                    st.session_state.chat_history.append({
                        'sender': 'assistant',
                        'message': response['message'],
                        'suggestions': response.get('suggestions', []),
                        'time': datetime.now().strftime("%H:%M")
                    })
                
                st.rerun()

def show_reports():
    st.header("📈 Reports & Dashboard")
    
    if 'current_data' not in st.session_state:
        st.warning("⚠️ Please upload data first")
        return
    
    df = st.session_state.current_data
    
    # Report types
    report_type = st.selectbox(
        "Select report type:",
        ["Quick Summary", "Detailed Analysis", "Interactive Dashboard", "Export Data"]
    )
    
    if st.button("📄 Generate Report", use_container_width=True):
        if report_type == "Quick Summary":
            st.subheader("📋 Quick Summary")
            
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Total Rows", len(df))
            col2.metric("Total Columns", len(df.columns))
            col3.metric("Missing Values", df.isnull().sum().sum())
            col4.metric("Data Types", len(df.dtypes.unique()))
            
            st.subheader("📊 Data Types")
            st.write(df.dtypes.value_counts())
        
        elif report_type == "Detailed Analysis":
            st.subheader("📊 Detailed Analysis")
            
            # Numeric columns analysis
            numeric_cols = df.select_dtypes(include=[np.number])
            if not numeric_cols.empty:
                st.write("**Numeric Columns Statistics:**")
                st.dataframe(numeric_cols.describe())
            
            # Categorical columns
            cat_cols = df.select_dtypes(include=['object'])
            if not cat_cols.empty:
                st.write("**Categorical Columns:**")
                for col in cat_cols.columns:
                    st.write(f"{col}: {df[col].nunique()} unique values")
        
        elif report_type == "Interactive Dashboard":
            st.subheader("📈 Interactive Dashboard")
            
            if len(df.columns) >= 2:
                # Column selection for charts
                col1, col2 = st.columns(2)
                
                with col1:
                    x_col = st.selectbox("X-axis:", df.columns)
                with col2:
                    y_col = st.selectbox("Y-axis:", [col for col in df.columns if col != x_col])
                
                # Create chart
                if pd.api.types.is_numeric_dtype(df[x_col]) and pd.api.types.is_numeric_dtype(df[y_col]):
                    fig = px.scatter(df, x=x_col, y=y_col, title=f"{x_col} vs {y_col}")
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    # Bar chart for categorical
                    chart_data = df[x_col].value_counts().head(10)
                    st.bar_chart(chart_data)
        
        elif report_type == "Export Data":
            st.subheader("📤 Export Data")
            
            # Convert dataframe to CSV
            csv = df.to_csv(index=False).encode('utf-8')
            
            st.download_button(
                label="📥 Download as CSV",
                data=csv,
                file_name="marko_export.csv",
                mime="text/csv",
                use_container_width=True
            )
            
            st.info("💡 You can also use this data in Tableau or Power BI")

# Run the app
if __name__ == "__main__":
    if 'page' not in st.session_state:
        st.session_state.page = "🏠 Home"
    
    main()
