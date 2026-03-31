"""
ASR语音识别演示程序
使用OpenAI Whisper模型进行音频文件识别
"""

import whisper
import os
import sys

# 模型选择：tiny/base/small/medium/large，新手推荐base，平衡速度与准确率
model_name = "base"

# 测试音频路径：替换为你的音频文件路径
audio_path = "../assets/hw04_voice_dubbing.mp3"

# 语言设置：中文为zh，英文为en，不设置则自动检测
language = "zh"


def main():
    """主函数：加载模型并执行语音识别"""
    
    print("=" * 50)
    print("OpenAI Whisper 语音识别演示")
    print("=" * 50)
    
    # 加载模型
    print(f"\n[1/4] 正在加载 {model_name} 模型...")
    print("(首次运行会自动下载模型，请耐心等待)")
    try:
        model = whisper.load_model(model_name)
        print(f"✓ 模型加载成功！")
    except Exception as e:
        print(f"✗ 模型加载失败: {e}")
        sys.exit(1)
    
    # 校验音频文件
    print(f"\n[2/4] 检查音频文件...")
    if not os.path.exists(audio_path):
        print(f"✗ 错误：音频文件 {audio_path} 不存在，请检查路径")
        print(f"  提示：请将音频文件放在 ../assets/ 目录下，或修改 audio_path 变量")
        sys.exit(1)
    print(f"✓ 音频文件存在: {audio_path}")
    
    # 执行识别
    print(f"\n[3/4] 正在识别音频...")
    print(f"  使用语言: {'中文' if language == 'zh' else '英文' if language == 'en' else '自动检测'}")
    try:
        result = model.transcribe(
            audio_path, 
            language=language, 
            verbose=True,
            fp16=False  # CPU环境建议关闭fp16
        )
        print(f"✓ 识别完成！")
    except Exception as e:
        print(f"✗ 识别失败: {e}")
        sys.exit(1)
    
    # 输出与保存结果
    print(f"\n[4/4] 处理识别结果...")
    print("\n" + "=" * 50)
    print("识别完整结果")
    print("=" * 50)
    print(result["text"])
    print("=" * 50)
    
    # 保存结果到文件
    output_file = "asr_result.txt"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(f"音频文件：{audio_path}\n")
        f.write(f"使用模型：Whisper {model_name}\n")
        f.write(f"识别语言：{'中文' if language == 'zh' else '英文' if language == 'en' else '自动检测'}\n")
        f.write("=" * 50 + "\n")
        f.write("识别结果：\n")
        f.write(result["text"])
    
    print(f"\n✓ 识别结果已保存到: {output_file}")
    print("\n程序执行完毕！")


if __name__ == "__main__":
    main()
