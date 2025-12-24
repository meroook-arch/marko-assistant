import json
import os

class LanguageManager:
    def __init__(self):
        self.config_path = r"C:\MARKO\config.json"
        self.langs_path = r"C:\MARKO\langs"
        self.current_lang = self.load_config()
    
    def load_config(self):
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
                return config.get('language', 'ar')
        return 'ar'
    
    def get_text(self, key):
        lang_file = os.path.join(self.langs_path, f"{self.current_lang}.json")
        if os.path.exists(lang_file):
            with open(lang_file, 'r', encoding='utf-8') as f:
                texts = json.load(f)
                return texts.get(key, key)
        return key
    
    def switch_language(self, new_lang):
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            config['language'] = new_lang
            
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(config, f, ensure_ascii=False, indent=2)
            
            self.current_lang = new_lang
            return True
        return False
