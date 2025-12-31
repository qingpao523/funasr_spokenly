#!/bin/bash
# 启动FunASR带标点符号服务

# 获取当前脚本所在目录
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# 设置日志文件
FUNASR_LOG="$SCRIPT_DIR/funasr_service.log"

echo "启动FunASR带标点符号服务 (端口7862)..."

# 停止可能存在的旧服务
pkill -f "funasr_punctuated_api.py" > /dev/null 2>&1

sleep 2

# 启动FunASR带标点符号服务 (端口7862)
cd "$SCRIPT_DIR/services"
nohup python3 funasr_punctuated_api.py > "$FUNASR_LOG" 2>&1 &

# 获取进程ID
FUNASR_PID=$!

echo "FunASR服务启动，PID: $FUNASR_PID"

# 等待服务启动
sleep 8

# 检查服务是否正常运行
if kill -0 $FUNASR_PID 2>/dev/null && curl -s http://localhost:7862/health > /dev/null 2>&1; then
    echo "✓ FunASR服务运行正常"
    echo "✓ 服务地址: http://localhost:7862"
    echo "✓ 标点符号功能启用"
    echo "✓ 现可在Spokenly中配置使用"
else
    echo "✗ FunASR服务启动失败"
    echo "✗ 请查看日志: $FUNASR_LOG"
    exit 1
fi

echo ""
echo "=================================="
echo "FunASR服务已准备就绪!"
echo "=================================="
echo "Spokenly配置:"
echo "  API URL: http://localhost:7862"
echo "  API Key: 任意值 (如 sk-funasr-local)"
echo "  Model: funasr-paraformer-zh-punctuated"