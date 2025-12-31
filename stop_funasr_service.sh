#!/bin/bash
# 停止FunASR服务

echo "停止FunASR语音识别服务..."

# 停止服务
pkill -f "funasr_punctuated_api.py" > /dev/null 2>&1

# 等待停止完成
sleep 3

# 检查是否还有相关进程
FUNASR_PS=$(ps aux | grep "funasr_punctuated_api.py" | grep -v grep)

if [ -z "$FUNASR_PS" ]; then
    echo "✓ FunASR服务已停止"
else
    echo "⚠ FunASR服务可能仍在运行:"
    echo "$FUNASR_PS"
fi

echo "服务停止完成"