# 🌍 MARKO Multilingual System - نظام اللغات المزدوجة
import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Tuple
import re

class BilingualSystem:
    """نظام يدعم العربية والإنجليزية مع التبديل التلقائي"""
    
    def __init__(self, default_lang='auto'):
        self.supported_languages = ['ar', 'en']
        self.current_language = default_lang
        self.translations = self._load_translations()
        
        print(f"🌍 نظام اللغات المزدوجة: {len(self.translations)} ترجمة جاهزة")
    
    def _load_translations(self) -> Dict:
        """تحميل قاعدة الترجمات"""
        base_translations = {
            # واجهة النظام
            "system_title": {
                "ar": "🤖 ماركو - المساعد الذكي المتكامل",
                "en": "🤖 MARKO - Smart Integrated Assistant"
            },
            "welcome_message": {
                "ar": "مرحباً! أنا ماركو، مساعدك الذكي. كيف يمكنني مساعدتك اليوم؟",
                "en": "Hello! I'm MARKO, your smart assistant. How can I help you today?"
            },
            "analyze_data": {
                "ar": "تحليل البيانات",
                "en": "Analyze Data"
            },
            "generate_report": {
                "ar": "إنشاء تقرير",
                "en": "Generate Report"
            },
            "create_dashboard": {
                "ar": "صنع لوحة تحكم",
                "en": "Create Dashboard"
            },
            "ai_assistant": {
                "ar": "المساعد الذكي",
                "en": "AI Assistant"
            },
            
            # رسائل العمليات
            "processing": {
                "ar": "🔍 جاري المعالجة...",
                "en": "🔍 Processing..."
            },
            "completed": {
                "ar": "✅ تم الإكمال بنجاح",
                "en": "✅ Completed successfully"
            },
            "error": {
                "ar": "❌ حدث خطأ",
                "en": "❌ An error occurred"
            },
            
            # Business Intelligence
            "kpi_report": {
                "ar": "تقرير مؤشرات الأداء",
                "en": "KPI Report"
            },
            "sales_analysis": {
                "ar": "تحليل المبيعات",
                "en": "Sales Analysis"
            },
            "customer_insights": {
                "ar": "رؤى العملاء",
                "en": "Customer Insights"
            },
            
            # التسويق
            "special_offer": {
                "ar": "عرض خاص",
                "en": "Special Offer"
            },
            "limited_time": {
                "ar": "لفترة محدودة",
                "en": "Limited Time"
            },
            "contact_us": {
                "ar": "تواصل معنا",
                "en": "Contact Us"
            }
        }
        
        return base_translations
    
    def detect_language(self, text: str) -> str:
        """اكتشاف لغة النص تلقائياً"""
        if not text or not isinstance(text, str):
            return 'en'  # Default
        
        # تحليل النص لاكتشاف العربية
        arabic_pattern = re.compile(r'[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]+')
        english_pattern = re.compile(r'[A-Za-z]+')
        
        arabic_chars = len(arabic_pattern.findall(text))
        english_chars = len(english_pattern.findall(text))
        
        if arabic_chars > english_chars:
            return 'ar'
        else:
            return 'en'
    
    def translate(self, key: str, target_lang: str = None) -> str:
        """ترجمة مفتاح إلى اللغة المطلوبة"""
        if target_lang is None:
            target_lang = self.current_language
        
        if target_lang == 'auto':
            target_lang = 'en'  # Default
        
        if key in self.translations:
            return self.translations[key].get(target_lang, key)
        return key
    
    def set_language(self, lang: str):
        """تغيير لغة النظام"""
        if lang in self.supported_languages or lang == 'auto':
            self.current_language = lang
            return True
        return False
    
    def get_greeting(self, time_of_day=None) -> str:
        """تحية ذكية حسب الوقت واللغة"""
        if time_of_day is None:
            hour = datetime.now().hour
            if hour < 12:
                time_of_day = 'morning'
            elif hour < 17:
                time_of_day = 'afternoon'
            else:
                time_of_day = 'evening'
        
        greetings = {
            'morning': {
                'ar': 'صباح الخير! يوم سعيد 🌅',
                'en': 'Good morning! Have a great day 🌅'
            },
            'afternoon': {
                'ar': 'مساء النور! كيف يمكنني مساعدتك 🌤️',
                'en': 'Good afternoon! How can I help you 🌤️'
            },
            'evening': {
                'ar': 'مساء الخير! أتمنى لك مساءً سعيداً 🌙',
                'en': 'Good evening! Wishing you a pleasant evening 🌙'
            }
        }
        
        return greetings[time_of_day].get(self.current_language, 
                                         greetings[time_of_day]['en'])
    
    def create_bilingual_report(self, data: Dict, title: str) -> Dict:
        """إنشاء تقرير بلغتين"""
        report = {
            'title': {
                'ar': f'تقرير: {title}',
                'en': f'Report: {title}'
            },
            'generated_at': datetime.now().isoformat(),
            'language': self.current_language,
            'content': {}
        }
        
        # إضافة محتوى بلغتين
        for section, content in data.items():
            if isinstance(content, dict) and 'ar' in content and 'en' in content:
                report['content'][section] = content
            else:
                # إذا كان المحتوى نصاً عادياً، نضعه في كلا اللغتين
                report['content'][section] = {
                    'ar': str(content),
                    'en': str(content)
                }
        
        return report
    
    def smart_response(self, user_input: str) -> str:
        """رد ذكي يكتشف لغة المستخدم"""
        detected_lang = self.detect_language(user_input)
        self.set_language(detected_lang)
        
        responses = {
            'ar': {
                'greeting': 'أهلاً وسهلاً! تشرفنا بخدمتك.',
                'help': 'يمكنني مساعدتك في تحليل البيانات، إنشاء التقارير، وصنع لوحات التحكم.',
                'thanks': 'العفو! سعيد لخدمتك.',
                'unknown': 'آسف، لم أفهم السؤال. هل يمكنك إعادة صياغته؟'
            },
            'en': {
                'greeting': 'Welcome! Happy to serve you.',
                'help': 'I can help you with data analysis, report generation, and dashboard creation.',
                'thanks': 'You\'re welcome! Happy to help.',
                'unknown': 'Sorry, I didn\'t understand. Can you rephrase?'
            }
        }
        
        # تحليل المدخلات البسيطة
        user_input_lower = user_input.lower()
        
        if any(word in user_input_lower for word in ['مرحبا', 'اهلا', 'السلام', 'hello', 'hi']):
            return responses[detected_lang]['greeting']
        elif any(word in user_input_lower for word in ['مساعدة', 'help', 'مساعده']):
            return responses[detected_lang]['help']
        elif any(word in user_input_lower for word in ['شكر', 'thanks', 'thank']):
            return responses[detected_lang]['thanks']
        else:
            return responses[detected_lang]['unknown']

class MarketingAgent:
    """وكيل التسويق الذكي الذي يولد عروض حسب العميل"""
    
    def __init__(self, bilingual_system=None):
        self.bilingual = bilingual_system or BilingualSystem()
        self.offers_db = self._load_offers()
        print(f"🎯 وكيل التسويق جاهز: {len(self.offers_db)} عرض متاح")
    
    def _load_offers(self) -> Dict:
        """تحميل قاعدة العروض"""
        return {
            'data_analysis': {
                'ar': {
                    'title': 'تحليل بيانات شامل',
                    'description': 'تحليل متقدم لبياناتك مع تقارير ذكية وتوصيات عملية',
                    'features': ['تحليل إحصائي', 'توصيات ذكية', 'تقارير PDF', 'دعم فني'],
                    'price_range': '500-2000 ريال',
                    'timeframe': '2-5 أيام'
                },
                'en': {
                    'title': 'Comprehensive Data Analysis',
                    'description': 'Advanced analysis of your data with smart reports and actionable insights',
                    'features': ['Statistical Analysis', 'Smart Recommendations', 'PDF Reports', 'Technical Support'],
                    'price_range': '500-2000 SAR',
                    'timeframe': '2-5 days'
                }
            },
            'dashboard': {
                'ar': {
                    'title': 'لوحة تحكم تفاعلية',
                    'description': 'لوحة تحكم حية تظهر مؤشرات أداء مؤسستك في الوقت الفعلي',
                    'features': ['لوحة تفاعلية', 'تحديث تلقائي', 'تصدير بيانات', 'تخصيص كامل'],
                    'price_range': '1000-5000 ريال',
                    'timeframe': '1-2 أسبوع'
                },
                'en': {
                    'title': 'Interactive Dashboard',
                    'description': 'Live dashboard showing your organization KPIs in real-time',
                    'features': ['Interactive Interface', 'Auto-update', 'Data Export', 'Full Customization'],
                    'price_range': '1000-5000 SAR',
                    'timeframe': '1-2 weeks'
                }
            },
            'ai_assistant': {
                'ar': {
                    'title': 'مساعد ذكي مخصص',
                    'description': 'مساعد ذكي يتعلم من مؤسستك ويجيب على أسئلة فريقك',
                    'features': ['تدريب مخصص', 'تكامل مع أنظمتك', 'دعم 24/7', 'تحديثات مستمرة'],
                    'price_range': '2000-10000 ريال',
                    'timeframe': '3-4 أسابيع'
                },
                'en': {
                    'title': 'Custom AI Assistant',
                    'description': 'Smart assistant that learns from your organization and answers your team\'s questions',
                    'features': ['Custom Training', 'System Integration', '24/7 Support', 'Continuous Updates'],
                    'price_range': '2000-10000 SAR',
                    'timeframe': '3-4 weeks'
                }
            }
        }
    
    def generate_offer(self, service_type: str, client_lang='auto') -> Dict:
        """توليد عرض خدمة حسب نوع الخدمة واللغة"""
        if service_type not in self.offers_db:
            service_type = 'data_analysis'  # Default
        
        self.bilingual.set_language(client_lang)
        lang = self.bilingual.current_language
        
        offer = self.offers_db[service_type][lang]
        
        return {
            'service': service_type,
            'language': lang,
            'offer': offer,
            'generated_at': datetime.now().isoformat(),
            'valid_until': (datetime.now() + timedelta(days=30)).isoformat()
        }
    
    def create_proposal(self, client_name: str, services: List[str], budget: str = None) -> Dict:
        """إنشاء عرض أسعار متكامل"""
        proposal = {
            'client': client_name,
            'date': datetime.now().strftime('%Y-%m-%d'),
            'proposal_id': f'PROP{datetime.now().strftime("%Y%m%d%H%M")}',
            'services': [],
            'total_estimate': 0,
            'timeline': '2-4 أسابيع'
        }
        
        for service in services:
            if service in self.offers_db:
                proposal['services'].append(self.offers_db[service]['ar'])
        
        return proposal
    
    def time_based_offer(self) -> Dict:
        """عرض حسب الوقت الحالي"""
        hour = datetime.now().hour
        day = datetime.now().weekday()  # 0 = Monday
        
        # عروص حسب الوقت
        if hour < 12:
            time_offer = "خصم 10% للطلبات الصباحية"
        elif hour < 17:
            time_offer = "عرض وقت العمل"
        else:
            time_offer = "خصم المساء 15%"
        
        # عروض نهاية الأسبوع
        if day >= 4:  # Thursday or Friday
            time_offer += " + خصم نهاية الأسبوع إضافي 5%"
        
        return {
            'time_based_offer': time_offer,
            'valid_hours': 24,
            'generated_at': datetime.now().isoformat()
        }

# اختبار النظام
if __name__ == "__main__":
    print("🧪 اختبار نظام اللغات المزدوجة...")
    
    # 1. اختبار النظام اللغوي
    lang_system = BilingualSystem()
    
    # اكتشاف اللغة
    test_text_ar = "مرحبا كيف الحال"
    test_text_en = "Hello how are you"
    
    print(f"📝 اكتشاف عربي: {lang_system.detect_language(test_text_ar)}")
    print(f"📝 اكتشاف إنجليزي: {lang_system.detect_language(test_text_en)}")
    
    # 2. اختبار وكيل التسويق
    marketing = MarketingAgent(lang_system)
    
    # توليد عرض
    offer = marketing.generate_offer('data_analysis', 'ar')
    print(f"🎯 عرض بالعربية: {offer['offer']['title']}")
    
    offer_en = marketing.generate_offer('dashboard', 'en')
    print(f"🎯 Offer in English: {offer_en['offer']['title']}")
    
    print("✅ نظام اللغات والتسويق جاهز!")
