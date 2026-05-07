# 表情包自动发送技能

## 概述

本技能允许 OpenClaw 在用户发送文字消息后，自动判断是否需要发送表情包，并自主决定发送合适的表情包。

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

## 关键词模式

内置支持以下情绪和场景关键词：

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

## 使用方法

### 初始化技能

```python
from meme_skill import MemeSkill

meme_skill = MemeSkill()
```

### 设置表情包目录

```python
success, message = meme_skill.set_meme_directory("C:/Users/User/Pictures/memes")
print(message)
```

### 处理消息

```python
result = meme_skill.process_message("今天真开心")
if result['should_send_meme']:
    print(f"匹配到表情包: {result['meme_path']}")
    print(f"匹配度: {result['confidence']}")
else:
    print("未匹配到合适的表情包")
```

### 手动匹配

```python
meme_path = meme_skill.match_meme("谢谢你的帮助")
if meme_path:
    print(f"发送表情包: {meme_path}")
```

### 获取表情包信息

```python
info = meme_skill.get_meme_info()
print(f"目录: {info['directory']}")
print(f"表情包数量: {info['total_memes']}")
print(f"关键词数量: {info['keyword_count']}")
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

## OpenClaw 集成

### 触发条件

当收到文字消息时自动触发，调用 `process_message` 方法。

### 输出参数

| 参数 | 类型 | 说明 |
|------|------|------|
| should_send_meme | boolean | 是否应该发送表情包 |
| meme_path | string | 匹配到的表情包路径 |
| confidence | number | 匹配置信度 (0-1) |

### 配置项

```json
{
  "meme_directory": "C:/Users/User/Pictures/memes"
}
```

## 文件结构

```
Meme-Skill/
├── meme_skill.py      # 核心技能实现
├── skill.json         # 技能配置文件
├── SKILL.md           # 技能说明文档
└── meme_settings.json # 用户配置（自动生成）
```

## 控制台测试

运行以下命令启动测试控制台：

```bash
python meme_skill.py
```

控制台支持以下操作：
1. 设置表情包目录
2. 查看表情包信息
3. 测试表情包匹配
4. 退出

## 注意事项

1. 表情包目录路径应使用绝对路径
2. 建议定期更新表情包目录以保持关键词索引最新
3. 文件名中包含的中文关键词越多，匹配效果越好
4. 配置文件 `meme_settings.json` 会自动保存用户设置