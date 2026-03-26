import whisper
import argparse
import os

# 解析命令行参数
parser = argparse.ArgumentParser(description='使用OpenAI Whisper进行语音识别')
parser.add_argument('audio_file', type=str, help='音频文件路径')
parser.add_argument('--model', type=str, default='base', help='模型大小: tiny, base, small, medium, large')
parser.add_argument('--output', type=str, default='transcription.txt', help='输出文件路径')
args = parser.parse_args()

# 检查音频文件是否存在
if not os.path.exists(args.audio_file):
    print(f"错误: 音频文件 {args.audio_file} 不存在")
    exit(1)

print(f"加载 Whisper {args.model} 模型...")
model = whisper.load_model(args.model)

print(f"正在识别音频文件: {args.audio_file}")
result = model.transcribe(args.audio_file)

# 保存转录结果
with open(args.output, 'w', encoding='utf-8') as f:
    f.write("# 语音识别结果\n\n")
    f.write(f"## 音频文件: {args.audio_file}\n")
    f.write(f"## 使用模型: {args.model}\n\n")
    f.write("### 识别文本:\n")
    f.write(result['text'])

print(f"识别完成，结果已保存到: {args.output}")
print("\n识别结果:")
print(result['text'])

# 打印模型信息
print("\n模型信息:")
print(f"- 模型大小: {args.model}")
print(f"- 语言: {result['language']}")
print(f"- 识别时间: 约 {result.get('duration', 'N/A')} 秒")