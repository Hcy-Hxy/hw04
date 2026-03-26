# 人工智能导论课程作业04

## 项目结构

```
hw04/
├── text_gen/            # 任务一：大模型生成文案
│   └── generated_text.md  # 生成的文案内容
├── audio_clone/         # 任务二：剪映声音克隆
│   └── jianying.md       # 操作说明文档
├── asr/                 # 任务三：开源语音识别
│   ├── asr_research.md    # 调研分析报告
│   └── whisper_transcribe.py  # Whisper实现脚本
└── README.md           # 项目说明
```

## 任务完成情况

### 任务一：大模型生成文案
- 使用DeepSeek-R1模型生成了关于人工智能伦理的科普文案
- 生成内容包含模型信息、Prompt和详细文案
- 文案长度约400字，符合要求

### 任务二：剪映声音克隆
- 创建了详细的操作说明文档
- 包含完整的操作步骤和音频文件信息
- 说明了使用剪映软件进行声音克隆的具体流程

### 任务三：开源语音识别调研与实现
- 调研了OpenAI Whisper、Vosk、FunASR三种ASR方案
- 从准确率、模型体量、速度、流式支持等方面进行了对比
- 选择OpenAI Whisper作为实现方案
- 编写了完整的Python实现脚本

## 运行说明

### 语音识别脚本运行
1. 安装依赖：`pip install whisper`
2. 运行命令：`python asr/whisper_transcribe.py <音频文件路径> [--model <模型大小>] [--output <输出文件>]`

## 提交内容
- ✅ text_gen/generated_text.md - 大模型生成文案
- ✅ audio_clone/jianying.md - 剪映操作说明
- ✅ asr/asr_research.md - ASR调研分析报告
- ✅ asr/whisper_transcribe.py - 语音识别实现
- ✅ README.md - 项目说明文档