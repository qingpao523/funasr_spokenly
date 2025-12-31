#!/bin/bash
# 检查FunASR服务状态

echo "检查FunASR服务状态..."

# 检查FunASR服务
echo "检查FunASR服务 (端口7862):"
if curl -s http://localhost:7862/health > /dev/null 2>&1; then
    HEALTH=$(curl -s http://localhost:7862/health)
    echo "  ✓ 运行正常 - $HEALTH"
else
    echo "  ✗ 未运行或无响应"
fi

# 检查相关进程
echo ""
echo "相关进程:"
ps aux | grep -E "funasr_punctuated_api.py" | grep -v grep | while read line; do
    echo "  $line"
done

if [ $? -ne 0 ]; then
    echo "  没有相关进程运行"
fi

echo ""
echo "服务信息:"
echo "  本地ASR服务: http://localhost:7862"
echo "  功能: 语音识别 + 标点符号恢复"
echo "  模型: paraformer-zh + ct-punc"
echo "  适用: 中文语音识别"