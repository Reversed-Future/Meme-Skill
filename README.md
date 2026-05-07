# Meme-Skill

表情包自动发送技能 - 为 OpenClaw 设计的智能表情包匹配系统

## 功能特性

- 📁 **目录配置**：支持用户指定表情包存放目录
- 🔍 **智能匹配**：根据文字内容自动匹配合适的表情包
- 🎯 **关键词提取**：从文件名中自动提取描述性关键词
- 📊 **置信度计算**：评估表情包与文本的匹配程度
- 🎲 **随机选择**：支持从多个匹配结果中随机选择

## 支持的表情包格式

- JPG / JPEG
- PNG
- GIF
- BMP
- WebP

## 快速开始

### 安装

```bash
git clone https://github.com/Reversed-Future/Meme-Skill.git
cd Meme-Skill
```

### 使用示例

```python
from meme_skill import MemeSkill

# 初始化技能
meme_skill = MemeSkill()

# 设置表情包目录
meme_skill.set_meme_directory("/path/to/your/memes")

# 处理消息
result = meme_skill.process_message("今天真开心")
if result['should_send_meme']:
    print(f"匹配到表情包: {result['meme_path']}")
    print(f"匹配度: {result['confidence']}")
```

### 控制台测试

```bash
python meme_skill.py
```

## 文件名命名规范

为了获得最佳匹配效果，请按照以下规范命名表情包文件：

```
关键词1_关键词2.ext
关键词1-关键词2.ext
关键词1关键词2.ext
```

**示例：**
- `开心_大笑.png`
- `谢谢-感谢.gif`
- `加油努力冲.jpg`
- `可爱萌猫.webp`

## 项目结构

```
Meme-Skill/
├── meme_skill.py      # 核心技能实现
├── skill.json         # OpenClaw 技能配置
├── SKILL.md           # 技能详细说明
├── README.md          # 项目说明
├── .gitignore         # Git 忽略配置
├── evals/             # 测试用例
│   └── evals.json     # 测试配置
├── run_evals.py       # 测试运行脚本
└── test_memes/        # 测试表情包目录
```

## 内置关键词模式

支持以下情绪和场景关键词：

| 类别 | 关键词 |
|------|--------|
| 开心 | 开心、高兴、快乐、笑、哈哈 |
| 难过 | 难过、伤心、哭、流泪 |
| 生气 | 生气、愤怒、火大 |
| 惊讶 | 惊讶、震惊、哇 |
| 害羞 | 害羞、脸红 |
| 尴尬 | 尴尬、无语 |
| 鼓励 | 加油、努力、冲 |
| 感谢 | 谢谢、感谢 |
| 告别 | 再见、拜拜 |
| 情感 | 喜欢、爱 |
| 可爱 | 可爱、萌 |
| 搞笑 | 搞笑、滑稽 |
| 赞美 | 厉害、牛、好、棒、赞 |
| 无奈 | 无语、无奈 |
| 状态 | 困、睡觉、晚安、饿、吃饭 |
| 负面 | 坏、讨厌 |
| 思念 | 想、思念 |
| 祝福 | 祝福、恭喜 |

## 运行测试

```bash
python run_evals.py
```

## License

MIT