#!/bin/bash
# FunASR 服务安装脚本

echo "=================================="
echo "FunASR 语音识别服务安装程序"
echo "=================================="

# 检查Python
echo "检查Python环境..."
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到python3"
    exit 1
else
    echo "✓ Python3 已找到: $(python3 --version)"
fi

# 检查pip
echo "检查pip..."
if ! command -v pip3 &> /dev/null; then
    echo "错误: 未找到pip3"
    exit 1
else
    echo "✓ pip3 已找到"
fi

# 安装依赖
echo "安装Python依赖..."
pip3 install torch torchaudio funasr flask requests

if [ $? -eq 0 ]; then
    echo "✓ 依赖安装成功"
else
    echo "✗ 依赖安装失败"
    exit 1
fi

echo "=================================="
echo "安装完成!"
echo "=================================="
echo "请运行: ./start_funasr_service.sh 启动服务"
echo "然后在Spokenly中配置API端点"
echo ""
echo "Spokenly配置:"
echo "  API URL: http://localhost:7862"
echo "  API Key: 任意值 (如 sk-funasr-local)"
echo "  Model: funasr-paraformer-zh-punctuated"