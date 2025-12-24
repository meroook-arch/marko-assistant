import pickle
import json
import os
from datetime import datetime

def fix_memory_issue():
    """إصلاح مشكلة الذاكرة"""
    memory_path = "memory_db/agent_memory.pkl"
    learned_path = "memory_db/learned_patterns.json"
    
    # إعادة إنشاء الذاكرة إذا كانت تالفة
    clean_memory = {
        'user_preferences': {},
        'data_patterns': {},
        'task_history': [],
        'optimizations': {},
        'learned_skills': [],
        'conversations': [],
        'solutions': {},
        'last_saved': datetime.now().isoformat()
    }
    
    clean_learned = {
        'data_cleaning_patterns': [],
        'analysis_patterns': [],
        'user_habits': [],
        'optimization_tips': [],
        'common_errors': [],
        'best_practices': []
    }
    
    # حفظ الذاكرة الجديدة
    with open(memory_path, 'wb') as f:
        pickle.dump(clean_memory, f)
    
    with open(learned_path, 'w', encoding='utf-8') as f:
        json.dump(clean_learned, f, ensure_ascii=False, indent=2)
    
    print("✅ تم إصلاح مشكلة الذاكرة")

if __name__ == "__main__":
    fix_memory_issue()
