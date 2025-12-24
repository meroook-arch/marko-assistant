# MARKO AI Assistant - مساعد الذكاء الاصطناعي
import subprocess
import json
import os
import pandas as pd
from datetime import datetime

class AIAssistant:
    def __init__(self, model="llama2"):
        """تهيئة المساعد AI"""
        self.model = model
        self.conversation_history = []
        
        print(f"🤖 مساعد AI جاهز (النموذج: {model})")
    
    def ask_ollama(self, prompt):
        """استعلام Ollama المحلي"""
        try:
            # بناء أمر Ollama
            cmd = ["ollama", "run", self.model, prompt]
            
            # تنفيذ الأمر
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                encoding='utf-8',
                timeout=30
            )
            
            if result.returncode == 0:
                response = result.stdout.strip()
                return response
            else:
                return f"خطأ في Ollama: {result.stderr}"
                
        except FileNotFoundError:
            return "❌ Ollama غير مثبت. يرجى تثبيته من https://ollama.ai"
        except Exception as e:
            return f"❌ خطأ: {str(e)}"
    
    def analyze_data(self, file_path, question):
        """تحليل البيانات باستخدام AI"""
        print(f"📊 تحليل البيانات: {os.path.basename(file_path)}")
        
        try:
            # قراءة عينة من البيانات
            if file_path.endswith('.csv'):
                df = pd.read_csv(file_path, encoding='utf-8')
            else:
                df = pd.read_excel(file_path)
            
            # الحصول على معلومات أساسية
            data_info = {
                'rows': len(df),
                'columns': len(df.columns),
                'column_names': list(df.columns),
                'sample_data': df.head(3).to_dict()
            }
            
            # بناء prompt للتحليل
            prompt = f"""
            تحليل البيانات التالية:
            - الملف: {os.path.basename(file_path)}
            - الأسطر: {data_info['rows']}
            - الأعمدة: {data_info['columns']}
            - أسماء الأعمدة: {', '.join(data_info['column_names'][:5])}
            
            السؤال: {question}
            
            قدم تحليلاً مفيداً بناءً على هذه البيانات.
            """
            
            # استدعاء Ollama
            print("🧠 جاري التحليل باستخدام AI...")
            analysis = self.ask_ollama(prompt)
            
            # حفظ في السجل
            conversation_entry = {
                'timestamp': datetime.now().isoformat(),
                'file': os.path.basename(file_path),
                'question': question,
                'analysis': analysis
            }
            
            self.conversation_history.append(conversation_entry)
            
            return analysis
            
        except Exception as e:
            return f"❌ خطأ في تحليل البيانات: {str(e)}"
    
    def get_marketing_insights(self, file_path):
        """الحصول على رؤى تسويقية"""
        prompt = f"""
        قدم رؤى تسويقية لملف البيانات: {os.path.basename(file_path)}
        
        ابحث عن:
        1. أنماط الشراء
        2. سلوك العملاء
        3. فرص النمو
        4. توصيات استراتيجية
        
        أجب بلغة عربية واضحة.
        """
        
        return self.ask_ollama(prompt)
    
    def predict_trends(self, file_path, column_name):
        """التنبؤ بالاتجاهات"""
        try:
            # قراءة البيانات
            if file_path.endswith('.csv'):
                df = pd.read_csv(file_path, encoding='utf-8')
            else:
                df = pd.read_excel(file_path)
            
            if column_name not in df.columns:
                return f"❌ العمود '{column_name}' غير موجود"
            
            # تحضير البيانات للتنبؤ
            data_series = df[column_name].dropna()
            
            if len(data_series) < 5:
                return "❌ بيانات غير كافية للتنبؤ"
            
            # بناء prompt للتنبؤ
            prompt = f"""
            تحليل سلاسل زمنية:
            العمود: {column_name}
            عدد النقاط: {len(data_series)}
            
            القيم الأخيرة: {data_series.tail(5).tolist()}
            
            قدم تنبؤاً للقيم التالية مع تفسير الاتجاه.
            """
            
            return self.ask_ollama(prompt)
            
        except Exception as e:
            return f"❌ خطأ في التنبؤ: {str(e)}"
    
    def save_conversation(self):
        """حفظ محادثة"""
        export_dir = r"C:\MARKO\exports\ai_conversations"
        os.makedirs(export_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        save_path = os.path.join(export_dir, f"ai_conversation_{timestamp}.json")
        
        with open(save_path, 'w', encoding='utf-8') as f:
            json.dump(self.conversation_history, f, ensure_ascii=False, indent=2)
        
        print(f"💾 تم حفظ المحادثة في: {save_path}")
        return save_path
    
    def chat(self):
        """وضع الدردشة التفاعلي"""
        print("\n💬 وضع الدردشة التفاعلي")
        print("اكتب 'خروج' للإنهاء")
        print("-" * 40)
        
        while True:
            user_input = input("👤 أنت: ")
            
            if user_input.lower() in ['خروج', 'exit', 'quit']:
                print("مع السلامة!")
                break
            
            if user_input.lower() in ['مساعدة', 'help']:
                print("""
                الأوامر المتاحة:
                - تحليل [مسار الملف] [سؤال]
                - تسويق [مسار الملف]
                - تنبؤ [مسار الملف] [اسم العمود]
                - حفظ: حفظ المحادثة
                - خروج: إنهاء الدردشة
                """)
                continue
            
            # معالجة الأوامر
            if user_input.startswith('تحليل'):
                parts = user_input.split(' ', 2)
                if len(parts) >= 3:
                    file_path = parts[1]
                    question = parts[2]
                    
                    if os.path.exists(file_path):
                        response = self.analyze_data(file_path, question)
                        print(f"🤖 AI: {response}")
                    else:
                        print("❌ الملف غير موجود")
                else:
                    print("❌ صيغة غير صحيحة. استخدم: تحليل [مسار] [سؤال]")
            
            elif user_input.startswith('تسويق'):
                parts = user_input.split(' ', 1)
                if len(parts) >= 2:
                    file_path = parts[1]
                    
                    if os.path.exists(file_path):
                        response = self.get_marketing_insights(file_path)
                        print(f"🤖 AI: {response}")
                    else:
                        print("❌ الملف غير موجود")
                else:
                    print("❌ صيغة غير صحيحة. استخدم: تسويق [مسار]")
            
            elif user_input.startswith('تنبؤ'):
                parts = user_input.split(' ', 2)
                if len(parts) >= 3:
                    file_path = parts[1]
                    column_name = parts[2]
                    
                    if os.path.exists(file_path):
                        response = self.predict_trends(file_path, column_name)
                        print(f"🤖 AI: {response}")
                    else:
                        print("❌ الملف غير موجود")
                else:
                    print("❌ صيغة غير صحيحة. استخدم: تنبؤ [مسار] [عمود]")
            
            elif user_input == 'حفظ':
                save_path = self.save_conversation()
                print(f"✅ تم الحفظ في: {save_path}")
            
            else:
                # رد عام
                response = self.ask_ollama(user_input)
                print(f"🤖 AI: {response}")

# وظيفة مساعدة للاستخدام
def create_ai_assistant():
    """إنشاء مثيل AI Assistant"""
    return AIAssistant()

# اختبار
if __name__ == "__main__":
    print("=== MARKO AI Assistant ===")
    
    ai = AIAssistant()
    
    # اختبار بسيط
    test_file = r"C:\MARKO\data"
    if os.path.exists(test_file):
        files = [f for f in os.listdir(test_file) if f.endswith('.csv')]
        if files:
            sample_file = os.path.join(test_file, files[0])
            print(f"✅ جاهز للاستخدام مع الملف: {files[0]}")
        else:
            print("⚠️ لا توجد ملفات CSV في مجلد البيانات")
    else:
        print("⚠️ مجلد البيانات غير موجود")
    
    print("\nلبدء الدردشة التفاعلية، استخدم: ai.chat()")