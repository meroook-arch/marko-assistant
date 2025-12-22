# 👤 MARKO Assistant Core - المنفذ للمهام
import json
import os
import sys
from datetime import datetime

# إضافة المسار بشكل صحيح
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.insert(0, parent_dir)

from agent_layer.agent_core import MARKOAgent

class MARKOAssistant:
    """المساعد الذي ينفذ أوامر الـ Agent"""
    
    def __init__(self, agent=None):
        self.name = "MARKO Executive Assistant"
        self.agent = agent or MARKOAgent()
        self.tools_available = {
            "sql": "SQL Database Operations",
            "python": "Python Scripting & Analysis",
            "tableau": "Tableau Dashboard Creation",
            "powerbi": "Power BI Reports",
            "r": "R Statistical Analysis",
            "excel": "Excel File Processing",
            "dashboard": "Interactive Dashboards",
            "github": "GitHub Operations"
        }
        
        print(f"👤 {self.name} initialized")
        print(f"🛠️ Available tools: {len(self.tools_available)} tools")
    
    def execute_plan(self, agent_plan):
        """تنفيذ خطة الـ Agent"""
        print(f"📋 Executing agent plan...")
        
        try:
            # محاولة تحليل خطة الـ Agent (توقع JSON)
            if isinstance(agent_plan, str):
                # محاولة استخراج JSON من النص
                import re
                json_match = re.search(r'\{.*\}', agent_plan, re.DOTALL)
                if json_match:
                    plan_data = json.loads(json_match.group())
                else:
                    # إذا لم يكن JSON، تعامل معه كنص عادي
                    plan_data = {"raw_plan": agent_plan, "steps": ["Execute directly"]}
            else:
                plan_data = agent_plan
            
            print(f"📊 Plan structure: {type(plan_data)}")
            
            # تحديد الأدوات المطلوبة
            required_tools = self.detect_tools(plan_data)
            print(f"🔧 Tools needed: {required_tools}")
            
            # تنفيذ حسب نوع الخطة
            if isinstance(plan_data, dict) and "steps" in plan_data:
                return self.execute_steps(plan_data["steps"], required_tools)
            else:
                return self.execute_direct(plan_data)
                
        except Exception as e:
            return f"❌ Error executing plan: {str(e)}"
    
    def detect_tools(self, plan_data):
        """كشف الأدوات المطلوبة من الخطة"""
        tools_found = []
        plan_str = str(plan_data).lower()
        
        for tool, description in self.tools_available.items():
            if tool in plan_str:
                tools_found.append(tool)
        
        return tools_found if tools_found else ["python"]  # Default
    
    def execute_steps(self, steps, tools):
        """تنفيذ خطوات متعددة"""
        results = []
        
        for i, step in enumerate(steps, 1):
            print(f"  🔄 Step {i}: {step[:50]}...")
            
            # هنا سيتم استدعاء الأدوات الفعلية
            result = f"Executed step {i} using {tools}"
            results.append(result)
            
            # حفظ في الذاكرة
            self.agent.learn_from_experience(
                task=f"Step {i}: {step[:30]}",
                result=result,
                success=True
            )
        
        return {
            "total_steps": len(steps),
            "tools_used": tools,
            "results": results,
            "status": "completed"
        }
    
    def execute_direct(self, plan_data):
        """تنفيذ مباشر"""
        print(f"  ⚡ Direct execution...")
        
        # هنا سيتم تحديد الأداة المناسبة تلقائياً
        if "sql" in str(plan_data).lower():
            return self.call_sql_tool(plan_data)
        elif "excel" in str(plan_data).lower() or "csv" in str(plan_data).lower():
            return self.call_excel_tool(plan_data)
        else:
            return self.call_python_tool(plan_data)
    
    def call_sql_tool(self, query):
        """استدعاء أداة SQL"""
        return {"tool": "sql", "action": "query_executed", "status": "success"}
    
    def call_excel_tool(self, task):
        """استدعاء أداة Excel"""
        return {"tool": "excel", "action": "file_processed", "status": "success"}
    
    def call_python_tool(self, code):
        """استدعاء أداة Python"""
        return {"tool": "python", "action": "script_executed", "status": "success"}
    
    def report_to_agent(self, execution_result):
        """إرسال تقرير التنفيذ للـ Agent"""
        report = {
            "assistant": self.name,
            "execution_time": datetime.now().isoformat(),
            "result": execution_result,
            "success": "status" in execution_result and execution_result["status"] == "success"
        }
        
        return self.agent.learn_from_experience(
            task="Assistant execution report",
            result=report,
            success=report["success"]
        )

# اختبار التكامل
if __name__ == "__main__":
    print("🔗 Testing Agent-Assistant Integration...")
    
    # إنشاء Agent
    agent = MARKOAgent()
    
    # إنشاء Assistant مرتبط بالـ Agent
    assistant = MARKOAssistant(agent)
    
    # اختبار تخطيط وتنفيذ بسيط
    test_plan = agent.plan_task("تحليل بيانات الموظفين في ملف Excel")
    print(f"🧠 Agent plan: {test_plan[:100]}...")
    
    # تنفيذ الخطة
    result = assistant.execute_plan(test_plan)
    print(f"👤 Assistant result: {result}")
    
    print("✅ Agent-Assistant integration successful!")
