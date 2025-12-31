# AI CLI 部署助手文档
# 用于自动化部署 FunASR for Spokenly

## 任务概述
您是一名专业的系统管理员，需要在用户的电脑上部署 FunASR 语音识别服务，以便与 Spokenly 应用配合使用。请按照以下步骤完成部署。

## 系统检查
首先确认系统环境：
1. 操作系统：macOS 或 Linux
2. Python版本：3.7或更高
3. 至少8GB可用内存
4. 至少10GB硬盘空间

## 步骤1：下载部署包
请运行以下命令下载部署包：
```bash
curl -L -o funasr_spokenly_deployment.tar.gz https://github.com/user/funasr-spokenly/releases/latest/download/funasr_spokenly_deployment.tar.gz
```
或者如果上面的URL不存在，请从用户提供的压缩包解压得到部署包。

## 步骤2：解压部署包
```bash
tar -xzf funasr_spokenly_deployment.tar.gz
cd funasr_spokenly_dist
```

## 步骤3：安装依赖
```bash
chmod +x install.sh
./install.sh
```
此脚本将安装所有必要的Python包，包括torch、torchaudio、funasr、flask和requests。

## 步骤4：启动服务
```bash
./start_funasr_service.sh
```
此命令将启动FunASR语音识别服务，默认监听端口7862。

## 步骤5：验证服务启动
运行以下命令检查服务是否正常运行：
```bash
curl http://localhost:7862/health
```
如果返回包含"healthy"的JSON响应，则服务已成功启动。

## 步骤6：Spokenly配置指导
请告知用户在Spokenly应用中进行如下配置：
- API URL: http://localhost:7862
- API Key: 任意值（例如：sk-funasr-local）
- Model Name: funasr-paraformer-zh-punctuated

**重要提醒**：API URL必须是http://localhost:7862，不要包含/v1后缀！

## 故障排除
如果遇到问题，请检查：
1. 端口7862是否被其他程序占用
2. Python依赖是否正确安装
3. 系统是否有足够的内存和存储空间
4. 运行 `./check_funasr_service.sh` 检查服务状态

## 服务管理命令
- 查看服务状态：`./check_funasr_service.sh`
- 停止服务：`./stop_funasr_service.sh`
- 重启服务：先运行`./stop_funasr_service.sh`，再运行`./start_funasr_service.sh`

## 完成
部署已完成。告诉用户现在可以在Spokenly中配置API端点为http://localhost:7862，并开始使用本地语音识别服务了。服务完全在本地运行，保护隐私，无需网络连接即可使用。