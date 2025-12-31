# Spokenly 集成使用指南

## 如何将 FunASR 与 Spokenly 集成

本指南详细介绍如何将本地 FunASR 语音识别服务与 Spokenly 应用集成，实现离线中文语音转文字功能。

## 准备工作

1. **确保 FunASR 服务已启动**
   ```bash
   ./start_funasr_service.sh
   ```
   
2. **验证服务状态**
   ```bash
   ./check_funasr_service.sh
   ```
   
3. **确认服务运行在端口 7862**

## Spokenly 配置步骤

### 第一步：打开 Spokenly 应用

1. 启动 Spokenly 应用
2. 进入设置或偏好设置界面

### 第二步：找到 API 设置选项

在设置中找到以下类似选项之一：
- "AI Model Settings" (AI模型设置)
- "API Configuration" (API配置) 
- "Custom AI Service" (自定义AI服务)
- "OpenAI Compatible API" (OpenAI兼容API)

### 第三步：配置 API 参数

#### API 设置参数

- **API Type/模式**:
  - 选择 "OpenAI Compatible API" 或 "Custom API"
  - 或选择 "OpenAI API Compatible" 选项

- **API URL/服务器地址**:
  - 输入: `http://localhost:7862`
  - **重要**: 请勿添加 `/v1` 后缀，URL 应该是 `http://localhost:7862`

- **API Key/API密钥**:
  - 输入任意值（如 `sk-funasr-local` 或 `anything-you-like`）
  - 由于服务运行在本地，实际密钥不重要

- **Model/模型名称**:
  - 输入: `funasr-paraformer-zh-punctuated`
  - 或输入: `funasr-paraformer-zh`

### 第四步：测试连接

1. 保存设置
2. Spokenly 通常会自动测试连接
3. 确认连接状态显示为"Connected"或"Online"

### 第五步：开始使用

1. 退出设置菜单
2. 开始使用 Spokenly 的录音功能
3. 语音将自动转换为带标点符号的中文文字

## 配置示例

```
API类型: OpenAI Compatible API
API URL: http://localhost:7862
API密钥: sk-funasr-local
模型: funasr-paraformer-zh-punctuated
```

## 常见配置界面

### 在 Spokenly 设置中，您可能看到以下字段：

- **Service Type** → "OpenAI Compatible API"
- **Endpoint/URL** → "http://localhost:7862"  
- **Key/API Key** → "sk-funasr-local"
- **Model** → "funasr-paraformer-zh-punctuated"

### 或者

- **API Provider** → "Custom/OpenAI Compatible"
- **Base URL** → "http://localhost:7862"
- **API Key** → "anything"
- **Transcription Model** → "funasr-paraformer-zh-punctuated"

## 验证配置

配置完成后，进行以下验证：

1. **语音测试**：录制一段中文语音，确认能够成功转录
2. **标点符号**：检查转录结果是否包含标点符号
3. **响应速度**：确认响应时间在可接受范围内

## 故障排除

### 连接问题

**症状**: "Connection Failed" 或 "API Error"

**解决方案**:
1. 确认 FunASR 服务已启动
2. 确认端口 7862 可用
3. 检查 API URL 是否为 `http://localhost:7862`（不含`/v1`）

### 转录问题

**症状**: 录音后没有返回文字

**解决方案**:
1. 检查音频输入是否正常
2. 确认 Spokenly 权限设置正确
3. 验证模型名称拼写正确

## 高级配置

### 启用调试模式

如果遇到问题，可以在 Spokenly 中启用调试模式查看详细日志。

### 性能优化

- **响应速度**: 确保系统资源充足
- **准确性**: 在安静环境下使用效果更佳
- **网络**: 此服务完全离线，无需网络连接

## 使用技巧

1. **最佳实践**: 在安静环境中使用获得最佳效果
2. **音频质量**: 使用高质量麦克风提高识别准确性
3. **语言**: 服务专门针对中文优化

## 注意事项

- 服务完全在本地运行，保护隐私
- 无需互联网连接
- 消耗本地计算资源
- 仅支持中文语音识别

## 支持

如遇问题，请确认：
- 服务正在运行
- Spokenly 配置正确
- 系统资源充足
- 网络连接正常（虽然不需要，但某些应用可能要求）