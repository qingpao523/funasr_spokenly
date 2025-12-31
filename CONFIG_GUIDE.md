# 配置指南

## 用户配置指南

本指南详细介绍如何正确配置 FunASR 与 Spokenly 集成。

## Spokenly 配置详解

### 正确的API URL格式

**重要**：在 Spokenly 中设置 API URL 时：

- ✅ **正确格式**: `http://localhost:7862`
- ❌ **错误格式**: `http://localhost:7862/v1`
- ❌ **错误格式**: `http://localhost:7862/v1/audio/transcriptions`

**API URL 中不要包含 `/v1` 或其他路径后缀**

### 完整配置步骤

#### 1. 启动服务
```bash
./start_funasr_service.sh
```

#### 2. Spokenly 设置路径
在 Spokenly 应用中：

1. 打开 **设置/偏好设置** (Settings/Preferences)
2. 找到 **AI 模型** (AI Models) 或 **API 设置** (API Settings) 选项
3. 选择 **自定义API** 或 **OpenAI 兼容API** (Custom API / OpenAI Compatible API)

#### 3. API 参数配置

**参数名称可能因 Spokenly 版本而异**，但通常包含：

| Spokenly 字段 | 设置值 | 说明 |
|---------------|--------|------|
| **API URL / Base URL** | `http://localhost:7862` | ❗ 不含 /v1 |
| **API Key / Access Key** | `sk-funasr-local` | 可使用任意值 |
| **Model / Transcription Model** | `funasr-paraformer-zh-punctuated` | 启用标点符号 |

#### 4. 具他常见字段

根据 Spokenly 界面，可能需要填写：

- **Endpoint**: `http://localhost:7862`
- **Key**: `sk-funasr-local` 
- **Transcription Model**: `funasr-paraformer-zh-punctuated`
- **Translation Model**: `funasr-paraformer-zh-punctuated` (如需要)

## 配置示例

### 示例 1：标准配置
```
API Type: OpenAI Compatible API
API URL: http://localhost:7862
API Key: sk-funasr-local
Model: funasr-paraformer-zh-punctuated
```

### 示例 2：替代字段名称
```
Service Provider: Custom API
Endpoint: http://localhost:7862
Access Key: anything-goes-here
Transcription: funasr-paraformer-zh-punctuated
```

## 验证配置

### 1. 服务状态检查
```bash
./check_funasr_service.sh
```

应该看到：
```
检查FunASR服务 (端口7862):
  ✓ 运行正常
```

### 2. HTTP 检查
```bash
curl http://localhost:7862/health
```

响应应为：
```json
{
  "status": "healthy",
  "model_loaded": true,
  "punctuation_model_loaded": true,
  "asr_system": "FunASR with Punctuation"
}
```

### 3. Spokenly 测试
1. 保存配置后
2. 在 Spokenly 中进行短暂录音测试
3. 确认能够成功转录为文字

## 常见配置问题

### 问题 1：连接失败
**可能原因**: 
- API URL 格式错误（包含了 `/v1`）
- 服务未启动
- 端口被占用

**解决方案**:
- 检查 API URL 为 `http://localhost:7862`
- 确认服务已启动
- 检查端口 7862 是否被其他程序占用

### 问题 2：返回 404 错误
**可能原因**: API URL 包含了额外路径

**解决方案**:
- 确保只使用 `http://localhost:7862`

### 问题 3：识别无标点符号
**可能原因**: 模型名称错误

**解决方案**:
- 使用 `funasr-paraformer-zh-punctuated`
- 或确认服务已启用标点符号模型

### 问题 4：响应时间过长
**可能原因**: 设备性能不足

**解决方案**:
- 确保有足够内存和CPU资源
- 等待模型完全加载

## 高级配置选项

### 自定义 API Key
在 Spokenly 中，API Key 可以是任意值：
- `sk-funasr-local`
- `my-local-key`
- `anything-you-want`

### 模型名称选项
- `funasr-paraformer-zh-punctuated` (推荐，带标点)
- `funasr-paraformer-zh` (仅语音识别)

## 更新配置

如需重新配置：
1. 停止当前服务: `./stop_funasr_service.sh`
2. 启动新服务: `./start_funasr_service.sh` 
3. 在 Spokenly 中重新保存设置

## 故障排除检查表

使用此检查表验证配置：

- [ ] FunASR 服务正在运行
- [ ] API URL 为 `http://localhost:7862`
- [ ] 未在 URL 中包含 `/v1`
- [ ] Spokenly 设置已保存
- [ ] 模型名称正确
- [ ] 网络连接（本地回环）正常

## 技术支持

配置成功后，您应该能够：
- ✅ 在 Spokenly 中进行录音
- ✅ 语音成功转换为文字
- ✅ 文字结果包含标点符号
- ✅ 完全离线运行