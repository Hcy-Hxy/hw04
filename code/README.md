# ASR程序运行说明

## 环境要求

- **Python版本**：3.8 ~ 3.11（推荐3.10）
- **操作系统**：Windows 10+ / MacOS / Linux
- **必须依赖**：ffmpeg（提前安装）
- **可选**：NVIDIA GPU + CUDA，用于加速推理，CPU可正常运行

## 安装步骤

### 1. 安装 ffmpeg

ffmpeg是Whisper的核心依赖，用于音频文件处理。

**Windows:**
```powershell
winget install ffmpeg
```

**Mac:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt update
sudo apt install ffmpeg
```

**验证安装：**
```bash
ffmpeg -version
```

### 2. 安装Python依赖

```bash
pip install -r requirements.txt
```

### 3. 验证安装

```bash
whisper --help
```

如果显示帮助信息，说明安装成功。

## 运行说明

### 方式一：使用Python代码（推荐）

1. **准备测试音频文件**
   - 将音频文件（如 `hw04_voice_dubbing.mp3`）放在 `../assets/` 目录下
   - 或修改 `asr_demo.py` 中的 `audio_path` 变量为你的音频文件路径

2. **运行代码**
   ```bash
   python asr_demo.py
   ```

3. **查看结果**
   - 终端会输出识别结果
   - 同时保存到 `asr_result.txt` 文件

### 方式二：使用命令行（零代码快速运行）

直接在终端执行以下命令，即可完成音频识别：

```bash
whisper ../assets/hw04_voice_dubbing.mp3 --model base --language zh
```

**参数说明：**
- `--model`：模型选择，可选 `tiny/base/small/medium/large`
- `--language`：语言设置，`zh`为中文，`en`为英文，不设置则自动检测
- `--output_format`：输出格式，可选 `txt/vtt/srt/tsv/json/all`

## 模型选择建议

| 模型 | 大小 | 速度 | 准确率 | 适用场景 |
|------|------|------|--------|----------|
| tiny | 39 MB | 最快 | 一般 | 快速测试、资源受限 |
| base | 74 MB | 快 | 良好 | **推荐，平衡速度与准确率** |
| small | 244 MB | 中等 | 好 | 对准确率要求较高 |
| medium | 769 MB | 慢 | 很好 | 高质量要求 |
| large | 1550 MB | 最慢 | 最好 | 最高质量要求 |

## 常见问题

### Q1: 提示"ffmpeg not found"
**解决**：确保ffmpeg已正确安装，并将其bin目录添加到系统环境变量PATH中，重启终端。

### Q2: 模型下载速度慢
**解决**：
1. 设置国内镜像源：`pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple`
2. 手动下载模型文件放到 `~/.cache/whisper/` 目录下

### Q3: 中文标点识别为英文标点
**解决**：这是Whisper模型的已知特性，不影响语义理解。可通过后处理脚本将英文标点转换为中文标点。

### Q4: GPU加速不生效
**解决**：确保已安装CUDA和cuDNN，并安装GPU版本的PyTorch：
```bash
pip install torch torchaudio --index-url https://download.pytorch.org/whl/cu118
```

## 文件说明

- `asr_demo.py`：核心识别代码，包含完整的识别流程
- `requirements.txt`：Python依赖列表
- `asr_result.txt`：识别结果输出文件（运行后生成）
