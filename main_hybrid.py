# 🌟 MARKO Hybrid System - النظام الرئيسي المتكامل
import os
import sys
import json
from datetime import datetime

# إضافة المسارات
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agent_layer.agent_core import MARKOAgent
from assistant_layer.assistant_core import MARKOAssistant
from tools_layer.multilingual_system import BilingualSystem, MarketingAgent

class MARKOHybridSystem:
    """النظام الهجين المتكامل (Agent + Assistant + Tools)"""
    
    def __init__(self):
        self.name = "MARKO Hybrid Intelligence System"
        self.version = "2.0.0"
        self.created = datetime.now().isoformat()
        
        print(f"🌟 {self.name} v{self.version}")
        print("="*50)
        
        # تهيئة المكونات
        self.agent = None
        self.assistant = None
        self.tools_status = {}
        
        self.initialize_components()
        self.show_system_status()
    
    def initialize_components(self):
        """تهيئة جميع مكونات النظام"""
        print("🔄 Initializing system components...")
        
        # 1. تهيئة الـ Agent (العقل المفكر)
        print("  🤖 Loading Agent...")
        self.agent = MARKOAgent()
        
        # 2. تهيئة الـ Assistant (المنفذ)
        print("  👤 Loading Assistant...")
        self.assistant = MARKOAssistant(self.agent)
        
        # 3. التحقق من الأدوات المتاحة
        print("  🛠️  Checking available tools...")
        self.check_tools()
        
        print("✅ All components initialized")

        # 4. نظام اللغات المزدوجة والتسويق
        print("  🌍 Loading Multilingual System...")
        from tools_layer.multilingual_system import BilingualSystem, MarketingAgent
        self.language_system = BilingualSystem()
        self.marketing_agent = MarketingAgent(self.language_system)
    
    def check_tools(self):
        """التحقق من الأدوات المتاحة"""
        self.tools_status = {
            "sql": self.check_sql(),
            "python": self.check_python(),
            "tableau": self.check_tableau(),
            "powerbi": self.check_powerbi(),
            "r": self.check_r(),
            "excel": self.check_excel(),
            "ollama": self.check_ollama(),
            "github": self.check_github()
        }
    
    def check_sql(self):
        """التحقق من SQL"""
        try:
            import sqlite3
            return {"status": "available", "version": "SQLite3"}
        except:
            return {"status": "unavailable", "reason": "sqlite3 not installed"}
    
    def check_python(self):
        """التحقق من Python"""
        import platform
        return {"status": "available", "version": platform.python_version()}
    
    def check_tableau(self):
        """التحقق من Tableau"""
        # هذا افتراضي - يمكن التحقق من التثبيت الفعلي
        return {"status": "simulated", "note": "Tableau integration available"}
    
    def check_powerbi(self):
        """التحقق من Power BI"""
        return {"status": "simulated", "note": "Power BI integration available"}
    
    def check_r(self):
        """التحقق من R"""
        try:
            import subprocess
            result = subprocess.run(["R", "--version"], capture_output=True, text=True)
            if result.returncode == 0:
                return {"status": "available", "version": result.stdout.split('\n')[0]}
            else:
                return {"status": "unavailable", "reason": "R not found"}
        except:
            return {"status": "simulated", "note": "R integration simulated"}
    
    def check_excel(self):
        """التحقق من Excel processing"""
        try:
            import pandas as pd
            return {"status": "available", "version": pd.__version__}
        except:
            return {"status": "unavailable", "reason": "pandas not installed"}
    
    def check_ollama(self):
        """التحقق من Ollama"""
        try:
            import subprocess
            result = subprocess.run(["ollama", "--version"], capture_output=True, text=True)
            if result.returncode == 0:
                return {"status": "available", "version": result.stdout.strip()}
            else:
                return {"status": "unavailable", "reason": "Ollama not running"}
        except:
            return {"status": "unavailable", "reason": "Ollama not installed"}
    
    def check_github(self):
        """التحقق من GitHub connection"""
        try:
            import subprocess
            result = subprocess.run(["git", "--version"], capture_output=True, text=True)
            if result.returncode == 0:
                return {"status": "available", "version": result.stdout.strip()}
            else:
                return {"status": "unavailable", "reason": "Git not installed"}
        except:
            return {"status": "unavailable", "reason": "Git not found"}
    
        # 4. نظام اللغات المزدوجة والتسويق
        print("  🌍 Loading Multilingual System...")
        self.language_system = BilingualSystem()
        self.marketing_agent = MarketingAgent(self.language_system)
        print("  🎯 Marketing Agent ready")
        
    def show_system_status(self):
        """عرض حالة النظام"""
        print("\n📊 SYSTEM STATUS:")
        print("-"*40)
        
        available_tools = []
        unavailable_tools = []
        
        for tool, status in self.tools_status.items():
            if status["status"] in ["available", "simulated"]:
                available_tools.append(tool)
            else:
                unavailable_tools.append(tool)
            
            status_icon = "✅" if status["status"] in ["available", "simulated"] else "❌"
            print(f"  {status_icon} {tool.upper():10} : {status['status']}")
            if "version" in status:
                print(f"      Version: {status['version']}")
        
        print("-"*40)
        print(f"📈 Available tools: {len(available_tools)}/{len(self.tools_status)}")
        
        if unavailable_tools:
            print(f"⚠️  Missing tools: {', '.join(unavailable_tools)}")
    
    def process_request(self, user_request):
        """معالجة طلب المستخدم"""
        print(f"\n👤 USER REQUEST: {user_request}")
        print("-"*40)
        
        # 1. الـ Agent يخطط
        print("🧠 Agent is thinking and planning...")
        agent_plan = self.agent.plan_task(user_request)
        
        # 2. الـ Assistant ينفذ
        print("👤 Assistant is executing the plan...")
        execution_result = self.assistant.execute_plan(agent_plan)
        
        # 3. الـ Agent يتعلم من النتيجة
        print("📚 Agent is learning from the experience...")
        learning_result = self.agent.learn_from_experience(
            task=user_request,
            result=execution_result,
            success=execution_result.get("status") == "completed"
        )
        
        # 4. إرجاع النتيجة الكاملة
        final_result = {
            "user_request": user_request,
            "agent_plan": agent_plan,
            "execution_result": execution_result,
            "learning_result": learning_result,
            "timestamp": datetime.now().isoformat(),
            "system_status": {
                "agent": self.agent.name,
                "assistant": self.assistant.name,
                "tools_used": execution_result.get("tools_used", []),
                "success": execution_result.get("status") == "completed"
            }
        }
        
        print(f"\n🎉 REQUEST COMPLETED!")
        print(f"📊 Success: {final_result['system_status']['success']}")
        print(f"🛠️  Tools used: {', '.join(final_result['system_status']['tools_used'])}")
        
        return final_result
    
    def interactive_mode(self):
        """وضع التفاعل مع المستخدم"""
        print("\n" + "="*50)
        print("💬 MARKO INTERACTIVE MODE")
        print("="*50)
        print("Type your requests (or 'exit' to quit, 'status' for system status)")
        
        while True:
            try:
                user_input = input("\n📝 You: ").strip()
                
                if user_input.lower() == 'exit':
                    print("👋 Goodbye! Shutting down MARKO Hybrid System...")
                    break
                elif user_input.lower() == 'status':
                    self.show_system_status()
                    continue
                elif user_input.lower() == '':
                    continue
                
                # معالجة الطلب
                result = self.process_request(user_input)
                
                # عرض ملخص النتيجة
                print(f"\n📋 Result summary saved to memory")
                print(f"📁 Memory file: {self.agent.memory_path}")
                
            except KeyboardInterrupt:
                print("\n\n⚠️  Interrupted by user")
                break
            except Exception as e:
                print(f"❌ Error: {str(e)}")
    
    def save_system_report(self):
        """حفظ تقرير النظام"""
        report = {
            "system_name": self.name,
            "version": self.version,
            "created": self.created,
            "last_updated": datetime.now().isoformat(),
            "components": {
                "agent": self.agent.name if self.agent else "Not initialized",
                "assistant": self.assistant.name if self.assistant else "Not initialized"
            },
            "tools_status": self.tools_status,
            "memory_file": self.agent.memory_path if self.agent else None,
            "ollama_model": self.agent.model if self.agent else None
        }
        
        report_file = f"system_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        
        return report_file

# التشغيل الرئيسي
if __name__ == "__main__":
    print("🚀 Starting MARKO Hybrid Intelligence System...")
    
    try:
        # إنشاء النظام
        marko_system = MARKOHybridSystem()
        
        # حفظ تقرير النظام
        report_file = marko_system.save_system_report()
        print(f"\n📄 System report saved: {report_file}")
        
        # بدء الوضع التفاعلي
        marko_system.interactive_mode()
        
    except Exception as e:
        print(f"❌ FATAL ERROR: {str(e)}")
        print("Please check your installation and try again.")
    
    print("\n🌟 MARKO Hybrid System shutdown complete.")

# ========== إضافة نظام اللغات المزدوجة ==========
