import os
import re
import json
import random
from pathlib import Path

class MemeSkill:
    def __init__(self):
        self.meme_directory = None
        self.meme_index = {}
        self.settings_file = os.path.join(os.path.dirname(__file__), 'meme_settings.json')
        self.load_settings()
    
    def load_settings(self):
        if os.path.exists(self.settings_file):
            try:
                with open(self.settings_file, 'r', encoding='utf-8') as f:
                    settings = json.load(f)
                    if 'meme_directory' in settings:
                        self.meme_directory = settings['meme_directory']
                        self.build_index()
            except Exception:
                pass
    
    def save_settings(self):
        settings = {
            'meme_directory': self.meme_directory
        }
        with open(self.settings_file, 'w', encoding='utf-8') as f:
            json.dump(settings, f, ensure_ascii=False, indent=2)
    
    def set_meme_directory(self, directory):
        if os.path.isdir(directory):
            self.meme_directory = directory
            self.build_index()
            self.save_settings()
            return True, f"表情包目录已设置为: {directory}"
        else:
            return False, f"目录不存在或不是有效目录: {directory}"
    
    def build_index(self):
        if not self.meme_directory:
            return
        
        self.meme_index = {}
        valid_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp'}
        
        for filename in os.listdir(self.meme_directory):
            filepath = os.path.join(self.meme_directory, filename)
            if os.path.isfile(filepath):
                ext = os.path.splitext(filename)[1].lower()
                if ext in valid_extensions:
                    name = os.path.splitext(filename)[0]
                    keywords = self.extract_keywords(name)
                    for keyword in keywords:
                        if keyword not in self.meme_index:
                            self.meme_index[keyword] = []
                        self.meme_index[keyword].append(filepath)
    
    def extract_keywords(self, filename):
        keywords = []
        
        filename = filename.replace('_', ' ').replace('-', ' ')
        
        parts = re.split(r'[\s._-]+', filename)
        keywords.extend([p.strip() for p in parts if p.strip()])
        
        patterns = [
            r'(开心|高兴|快乐|笑|哈哈)',
            r'(难过|伤心|哭|流泪)',
            r'(生气|愤怒|火大)',
            r'(惊讶|震惊|哇)',
            r'(害羞|脸红)',
            r'(尴尬|无语)',
            r'(加油|努力|冲)',
            r'(谢谢|感谢)',
            r'(再见|拜拜)',
            r'(喜欢|爱)',
            r'(可爱|萌)',
            r'(搞笑|滑稽)',
            r'(厉害|牛)',
            r'(无语|无奈)',
            r'(困|睡觉|晚安)',
            r'(饿|吃饭)',
            r'(好|棒|赞)',
            r'(坏|讨厌)',
            r'(想|思念)',
            r'(祝福|恭喜)'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, filename)
            if match:
                keywords.append(match.group(1))
        
        return list(set(keywords))
    
    def match_meme(self, text):
        if not self.meme_directory or not self.meme_index:
            return None
        
        matched_memes = set()
        
        for keyword, memes in self.meme_index.items():
            if keyword in text:
                matched_memes.update(memes)
        
        if matched_memes:
            return random.choice(list(matched_memes))
        return None
    
    def get_meme_info(self):
        if not self.meme_directory:
            return "尚未设置表情包目录"
        
        count = sum(len(memes) for memes in self.meme_index.values())
        keywords = list(self.meme_index.keys())
        
        return {
            'directory': self.meme_directory,
            'total_memes': count,
            'keyword_count': len(keywords),
            'keywords': keywords[:20]
        }
    
    def process_message(self, text):
        meme_path = self.match_meme(text)
        if meme_path:
            return {
                'should_send_meme': True,
                'meme_path': meme_path,
                'confidence': self._calculate_confidence(text, meme_path)
            }
        else:
            return {
                'should_send_meme': False,
                'meme_path': None,
                'confidence': 0
            }
    
    def _calculate_confidence(self, text, meme_path):
        filename = os.path.splitext(os.path.basename(meme_path))[0]
        filename_lower = filename.lower()
        text_lower = text.lower()
        
        score = 0
        max_score = 0
        
        keywords = self.extract_keywords(filename)
        for keyword in keywords:
            max_score += 1
            if keyword.lower() in text_lower:
                score += 1
        
        if max_score == 0:
            return 0.0
        
        return round(score / max_score, 2)


if __name__ == '__main__':
    meme_skill = MemeSkill()
    
    while True:
        print("\n表情包技能控制台")
        print("1. 设置表情包目录")
        print("2. 查看表情包信息")
        print("3. 测试表情包匹配")
        print("4. 退出")
        
        choice = input("请选择操作: ")
        
        if choice == '1':
            directory = input("请输入表情包目录路径: ")
            success, message = meme_skill.set_meme_directory(directory)
            print(message)
        
        elif choice == '2':
            info = meme_skill.get_meme_info()
            if isinstance(info, dict):
                print(f"目录: {info['directory']}")
                print(f"表情包数量: {info['total_memes']}")
                print(f"关键词数量: {info['keyword_count']}")
                print(f"关键词示例: {', '.join(info['keywords'])}")
            else:
                print(info)
        
        elif choice == '3':
            text = input("请输入测试文本: ")
            result = meme_skill.process_message(text)
            if result['should_send_meme']:
                print(f"匹配到表情包: {result['meme_path']}")
                print(f"匹配度: {result['confidence']}")
            else:
                print("未匹配到合适的表情包")
        
        elif choice == '4':
            break
        
        else:
            print("无效选项")