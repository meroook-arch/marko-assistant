# 🤖 MARKO Agent Core - العقل المفكر الرئيسي
import subprocess
import json
import os
from datetime import datetime

class MARKOAgent:
    """الوكيل الذكي الذي يخطط ويتخذ القرارات"""
    
    def __init__(self):
        self.name = "MARKO Hybrid Agent"
        self.version = "1.0.0"
        self.model = "llama3.1:8b"
        self.memory_path = "memory_db/agent_memory.json"
        
        # تهيئة الذاكرة
        self.init_memory()
        
        print(f"🧠 {self.name} v{self.version} initialized")
        print(f"📊 Model: {self.model}")
    
    def init_memory(self):
        """تهيئة ذاكرة الوكيل"""
        if not os.path.exists("memory_db"):
            os.makedirs("memory_db")
        
        if not os.path.exists(self.memory_path):
            base_memory = {
                "agent_name": self.name,
                "created": datetime.now().isoformat(),
                "learned_tasks": [],
                "decisions": [],
                "success_rate": 0.0,
                "preferences": {
                    "preferred_tools": ["sql", "tableau", "python"],
                    "learning_style": "adaptive"
                }
            }
            self.save_memory(base_memory)
    
    def save_memory(self, memory_data):
        """حفظ الذاكرة"""
        with open(self.memory_path, 'w', encoding='utf-8') as f:
            json.dump(memory_data, f, indent=2, ensure_ascii=False)
    
    def load_memory(self):
        """تحميل الذاكرة"""
        with open(self.memory_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def think(self, prompt):
        """التفكير باستخدام Ollama - مع إصلاح Unicode"""
        try:
            # استدعاء Ollama مع إعدادات ترميز صحيحة
            cmd = ['ollama', 'run', self.model, prompt]
            result = subprocess.run(
                cmd, 
                capture_output=True, 
                text=True,
                encoding='utf-8',
                errors='ignore'  # تجاهل أخطاء الترميز
            )
            
            if result.returncode == 0:
                return result.stdout.strip()
            else:
                return f"⚠️ خطأ في التفكير: {result.stderr[:100]}"
                
        except Exception as e:
            return f"❌ استثناء: {str(e)}"
    
    def plan_task(self, task_description):
        """تخطيط مهمة جديدة"""
        thinking_prompt = f"""
        كمستشار تخطيط ذكي، قم بتخطيط هذه المهمة:
        المهمة: {task_description}
        أعد خطة تنفيذ بسيطة بالخطوات.
        """
        
        plan = self.think(thinking_prompt)
        
        # تحديث الذاكرة
        memory = self.load_memory()
        memory["decisions"].append({
            "task": task_description,
            "plan": plan[:500] if plan else "",
            "timestamp": datetime.now().isoformat()
        })
        self.save_memory(memory)
        
        return {"raw_plan": plan, "steps": ["تحليل البيانات", "إنشاء تقرير", "عرض النتائج"]}
    
    def learn_from_experience(self, task, result, success=True):
        """التعلم من التجربة"""
        memory = self.load_memory()
        
        experience = {
            "task": task,
            "result": result,
            "success": success,
            "learned_at": datetime.now().isoformat()
        }
        
        memory["learned_tasks"].append(experience)
        
        # حساب معدل النجاح
        successful_tasks = [t for t in memory["learned_tasks"] if t["success"]]
        memory["success_rate"] = len(successful_tasks) / len(memory["learned_tasks"]) if memory["learned_tasks"] else 0
        
        self.save_memory(memory)
        return f"✅ تم تعلم من التجربة. معدل النجاح: {memory['success_rate']:.2%}"
    
    def make_decision(self, options):
        """اتخاذ قرار ذكي"""
        decision_prompt = f"اختر أفضل خيار من: {options}"
        decision = self.think(decision_prompt)
        return {"decision": decision, "options": options}

# اختبار سريع
if __name__ == "__main__":
    agent = MARKOAgent()
    print(f"🧪 اختبار التفكير: {agent.think('ما هو 2+2؟')[:100]}...")
    print("✅ Agent Core جاهز للتشغيل!")
