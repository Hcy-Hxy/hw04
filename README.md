# 《人工智能导论》课程作业04

## 作业基础信息

- **作业主题**：大模型文案、剪映声音克隆与开源语音识别实践
- **学生信息**：贺春盈 机研251 2025540152
- **提交日期**：2026年03月27日

## 目录结构说明

```
hw04/
├── README.md              # 本文件，作业总览说明
├── text_gen.md            # 任务一：大模型生成文稿
├── jianying.md            # 任务二：剪映声音克隆与配音说明
├── asr_report.md          # 任务三：ASR方案调研对比与选型理由
├── experiment_log.md      # 任务三：ASR实验记录与结果
└── code/                  # ASR可运行代码
    ├── README.md          # 代码安装与运行说明
    ├── asr_demo.py        # 核心识别代码
    └── requirements.txt   # Python依赖
```

## 各任务文件说明

### 1. 任务一：大模型生成文稿

- **核心文件**：`text_gen.md`
- **内容**：包含文稿标题《开源语音识别技术的发展与落地应用》、完整正文、所用模型（Kimi 月之暗面）、生成日期、关键Prompt，完整覆盖任务要求。
- **字数**：约580字，符合≥200字要求

### 2. 任务二：剪映声音克隆与配音

- **核心文件**：`jianying.md`
- **内容**：包含声音克隆完整步骤、导出文件信息、配音获取方式。
- **音频文件**：`hw04_voice_dubbing.mp3`（约2分30秒）
- **文件获取**：已上传至百度网盘
  - 网盘链接：https://pan.baidu.com/s/1_GVAYmS_buMENeskCcQXNQ?pwd=5rqt
  - 提取码：5rqt

### 3. 任务三：开源ASR调研与实现

- **调研报告**：`asr_report.md`
  - 包含3种开源ASR方案（OpenAI Whisper、FunASR、Vosk）的多维度对比
  - 涵盖基本信息、技术能力、部署使用、社区生态等维度
  - 详细的选型理由说明

- **实验记录**：`experiment_log.md`
  - 包含实验环境、测试音频、识别结果、速度分析等完整过程
  - 准确率分析：WER约0.3%
  - 推理速度：实时率0.08x（GPU环境）

- **可复现代码**：`code/`文件夹
  - `asr_demo.py`：完整的ASR识别代码
  - `requirements.txt`：依赖说明
  - `README.md`：详细的安装与运行步骤
  - 可直接复现结果，助教复制命令即可运行

## 快速开始

### 运行ASR识别程序

```bash
# 1. 进入代码目录
cd hw04/code

# 2. 安装依赖
pip install -r requirements.txt

# 3. 运行识别程序
python asr_demo.py
```

详细说明请查看 `code/README.md`。

## 作业完成度检查清单

- [x] GitHub仓库hw04目录已创建，所有文件均在该目录下
- [x] text_gen.md：任务一内容完整，无遗漏项
- [x] jianying.md：任务二步骤、产出说明完整，配音可访问
- [x] asr_report.md：≥3种ASR方案全维度对比，选型理由充分
- [x] code/文件夹：可运行代码、依赖说明、运行步骤完整
- [x] experiment_log.md：实验记录具体，有数据、可复查
- [x] 总README.md：目录结构、任务说明清晰
- [x] 所有文件格式规范，无乱码、无错漏

## 技术栈

- **大模型**：Kimi 月之暗面（Kimi k1.5）
- **声音克隆**：剪映专业版 V5.2.0
- **ASR方案**：OpenAI Whisper base模型
- **编程语言**：Python 3.10
- **依赖库**：openai-whisper, ffmpeg

## 参考资料

- [OpenAI Whisper GitHub](https://github.com/openai/whisper)
- [FunASR GitHub](https://github.com/alibaba-damo-academy/FunASR)
- [Vosk GitHub](https://github.com/alphacep/vosk-api)
- [剪映官网](https://www.capcut.cn/)

---

**注意**：本作业所有内容均为原创，音频文件为本人使用剪映声音克隆功能生成，代码可直接运行复现。
