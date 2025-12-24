# 🔌 MARKO Flask API - واجهة برمجية بسيطة
from flask import Flask, request, jsonify
import pandas as pd
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "name": "MARKO API",
        "version": "1.0.0",
        "status": "active",
        "endpoints": {
            "/api/analyze": "تحليل بيانات (POST ملف)",
            "/api/query": "استعلام قاعدة بيانات (POST)",
            "/api/marketing/offer": "إنشاء عرض تسويقي (GET)",
            "/api/system/status": "حالة النظام (GET)"
        }
    })

@app.route('/api/analyze', methods=['POST'])
def analyze_data():
    """تحليل ملف بيانات"""
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400
    
    try:
        if file.filename.endswith('.csv'):
            df = pd.read_csv(file)
        elif file.filename.endswith(('.xlsx', '.xls')):
            df = pd.read_excel(file)
        else:
            return jsonify({"error": "Unsupported file type"}), 400
        
        analysis = {
            "filename": file.filename,
            "rows": len(df),
            "columns": len(df.columns),
            "columns_list": df.columns.tolist(),
            "data_types": df.dtypes.astype(str).to_dict(),
            "missing_values": df.isnull().sum().to_dict()
        }
        
        return jsonify(analysis), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/marketing/offer', methods=['GET'])
def get_marketing_offer():
    """إنشاء عرض تسويقي"""
    service_type = request.args.get('service', 'data_analysis')
    language = request.args.get('lang', 'ar')
    
    try:
        from tools_layer.multilingual_system import MarketingAgent, BilingualSystem
        lang_system = BilingualSystem()
        marketing = MarketingAgent(lang_system)
        
        offer = marketing.generate_offer(service_type, language)
        return jsonify(offer), 200
    except ImportError:
        return jsonify({
            "error": "Marketing system not available",
            "offer": {
                "title": "تحليل بيانات شامل",
                "description": "تحليل متقدم لبياناتك مع تقارير ذكية",
                "price_range": "500-2000 ريال"
            }
        }), 200

@app.route('/api/system/status', methods=['GET'])
def system_status():
    """حالة النظام"""
    import platform
    import datetime
    
    return jsonify({
        "system": "MARKO Assistant",
        "python_version": platform.python_version(),
        "platform": platform.system(),
        "timestamp": datetime.datetime.now().isoformat(),
        "endpoints_available": 4,
        "status": "operational"
    }), 200

if __name__ == '__main__':
    print("🚀 MARKO Flask API starting on http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
