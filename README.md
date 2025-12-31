# FunASR for Spokenly

[![License](https://img.shields.io/github/license/flyaways/funasr-spokenly)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Platform](https://img.shields.io/badge/platform-macOS%20|%20Linux-lightgrey.svg)](#)

**中文语音识别本地部署解决方案，专为 Spokenly 应用优化**

## 🌟 功能特色

- ✅ **完全离线** - 所有处理在本地完成，保护隐私安全
- ✅ **中文优化** - 专为中文语音识别优化
- ✅ **自动标点** - 自动添加标点符号，提高可读性
- ✅ **Spokenly 兼容** - 完美集成 Spokenly 语音转文字应用
- ✅ **开源免费** - 基于 FunASR 开源项目
- ✅ **快速响应** - 本地处理，低延迟体验

## 📋 系统要求

- **操作系统**: macOS / Linux (通过 WSL 支持 Windows)
- **Python**: 3.7 或更高版本
- **内存**: 至少 8GB RAM (推荐 16GB+)
- **存储**: 10GB 可用空间 (用于模型文件)
- **处理器**: 支持 AVX 指令集的 CPU

## 🚀 快速开始

### 1. 下载并解压部署包

```bash
# 下载最新的发布版本
wget https://github.com/yourusername/funasr-spokenly/releases/download/v1.0/funasr_spokenly_v1.0.tar.gz
# 或者直接从 Releases 页面下载压缩包后解压
tar -xzf funasr_spokenly_v1.0.tar.gz
cd funasr_spokenly_v1.0
```

### 2. 安装依赖

```bash
chmod +x install.sh
./install.sh
```

该脚本将:
- 安装必要的 Python 包
- 下载并初始化 FunASR 模型
- 验证服务可用性

### 3. 启动服务

```bash
./start_funasr_service.sh
```

### 4. 配置 Spokenly

在 Spokenly 应用中配置:

- **API URL**: `http://localhost:7862`
- **API Key**: `sk-funasr-local` (可为任意值)
- **Model**: `funasr-paraformer-zh-punctuated`

**注意**: API URL 中不包含 `/v1` 路径后缀！

## 🔧 详细配置

### Spokenly 设置指南

1. **打开 Spokenly 设置**
   - 进入设置菜单找到 "AI Model" 或 "API Settings"

2. **选择 API 类型**
   - 选择 "OpenAI Compatible API" 或 "Custom API"

3. **配置参数**
   ```
   API URL: http://localhost:7862
   API Key: sk-funasr-local
   Model: funasr-paraformer-zh-punctuated
   ```

4. **保存并测试**
   - 保存配置
   - 进行录音测试

### 服务管理

- **启动服务**: `./start_funasr_service.sh`
- **停止服务**: `./stop_funasr_service.sh`
- **检查状态**: `./check_funasr_service.sh`

## 🏗️ 技术架构

### 核心组件

- **FunASR**: 开源语音识别工具包
- **Paraformer-ZH**: 中文语音识别模型
- **CT-Punc**: 标点符号恢复模型
- **Flask**: API 接口服务
- **OpenAI API 兼容**: 与 Spokenly 无缝对接

### 安全特性

- **本地处理**: 所有数据在本地处理，绝不上传
- **隐私保护**: 无数据泄露风险
- **隔离运行**: 服务仅在本地回环地址运行
- **无外部依赖**: 离线运行，无需外部API

## 📊 性能指标

- **识别准确率**: 中文 ≥ 95% (安静环境下)
- **响应延迟**: 本地处理，通常 < 2秒
- **并发能力**: 支持单用户高并发
- **资源占用**: 启动时约 4-6GB 内存

## 🤝 贡献

欢迎提交 Issue 和 Pull Request 来改进项目。

## 📄 许可证

本项目使用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件。

## 🙏 致谢

- [FunASR](https://github.com/modelscope/FunASR) - 开源语音识别工具包
- [Spokenly](https://www.spokenly.com) - 优秀的语音转文字应用

## 📞 支持

如遇问题，请检查:

1. 服务是否正常运行 (`./check_funasr_service.sh`)
2. Spokenly 配置是否正确
3. 系统资源是否充足
4. 提交 Issue 获取帮助

---

✨ **让您的中文语音识别完全私有化！**