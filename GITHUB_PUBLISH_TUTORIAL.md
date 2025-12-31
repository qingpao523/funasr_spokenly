# GitHub 发布完整教程

## 🎯 目标
将 FunASR for Spokenly 项目发布到 GitHub，让其他人可以访问和使用。

## 📋 上传前检查清单

- [ ] GitHub 账户已注册
- [ ] 本地 Git 已安装
- [ ] 项目文件已准备就绪（位于 `/Users/flyaways/funasr-spokenly`）
- [ ] 已备份重要数据

## 🧰 环境检查

在开始前，让我们验证您的系统：

```bash
# 检查 Git 是否安装
git --version

# 检查 Python 环境
python3 --version

# 了解当前项目结构
ls -la /Users/flyaways/funasr-spokenly/
```

## 🚀 第一步：创建 GitHub 仓库

1. 访问 GitHub 网站：https://github.com/
2. 登录您的账户
3. 点击右上角的 "+" 号号，选择 "New repository"
4. 填写仓库信息：
   - **Repository name**: `funasr-spokenly`
   - **Description**: "本地中文语音识别解决方案，专为 Spokenly 应用优化"
   - **Public**: 选择此项使项目公开
   - **Initialize this repository with**: 不勾选任何选项
5. 点击 "Create repository"

创建仓库后，您将看到一个页面，上面有用于连接本地仓库的 URL，形如：`https://github.com/你的用户名/funasr-spokenly.git`

## 🔧 第二步：配置 Git

在终端中运行以下命令（请替换为您的信息）：

```bash
# 配置 Git 用户信息（只需设置一次）
git config --global user.name "你的GitHub用户名"
git config --global user.email "你在GitHub注册的邮箱@example.com"
```

## 📤 第三步：本地仓库初始化与推送

```bash
# 1. 进入项目目录
cd /Users/flyaways/funasr-spokenly

# 2. 初始化本地 Git 仓库
git init

# 3. 添加所有文件到暂存区
git add .

# 4. 创建第一笔提交
git commit -m "Initial commit: FunASR for Spokenly deployment package with punctuation support"

# 5. 连接本地仓库与 GitHub 远程仓库
# (将下方链接替换为您的仓库 URL，您可以在 GitHub 仓库页面点击 "Code" 按钮获得)
git remote add origin https://github.com/你的用户名/funasr-spokenly.git

# 6. 推送代码到 GitHub
git branch -M main
git push -u origin main
```

如果在推送时遇到认证问题，您可能需要使用 Personal Access Token 或设置 SSH 密钥。如果是首次使用，推荐使用 HTTPS + Token 方式。

## 🏷️ 第四步：创建版本发布 (Release)

在 GitHub 网站上创建发布版本，让其他人可以下载预构建的包：

1. 访问您的仓库页面：`https://github.com/你的用户名/funasr-spokenly`
2. 点击 "Releases" 标签 (在仓库页面右侧)
3. 点击 "Draft a new release" 按钮
4. 填写发布信息：
   - **Choose a tag**: `v1.0.0` (创建新的标签)
   - **Release title**: `v1.0.0 - FunASR for Spokenly Initial Release`
   - **Describe this release**: 
     ```
     ## FunASR for Spokenly v1.0.0
     
     这是 FunASR for Spokenly 的初始发布版本，提供以下功能：
     
     ### 特色功能
     - 完全离线中文语音识别
     - 自动标点符号恢复
     - Spokenly 应用完美兼容
     - 隐私保护优先
     - 一键安装部署
     - AI CLI 部署助手支持
     
     ### 部署方法
     请参考项目根目录下的 `AI_CLI_Deployment_Guide.md` 文档，AI 助手可直接执行其中的指令完成自动化部署。
     
     ### 系统要求
     - macOS / Linux
     - Python 3.7+
     - 至少 8GB 内存
     - 10GB 存储空间
     ```
5. (可选) 点击 "Attach binaries by dropping them here or selecting them." 添加预构建的压缩包
6. 点击 "Publish release"

## 🔍 第五步：验证上传结果

1. 刷新 GitHub 仓库页面，确认所有文件已正确上传
2. 检查 README.md 是否正确渲染
3. 确认各个 `.md` 文档都显示正常
4. 确认 `services/` 目录中的 Python 文件已上传
5. 验证创建的 Release 是否可用

## 🔐 可能的认证问题解决

如果遇到 "Authentication failed" 问题：

### 方法 1: 使用 Personal Access Token (推荐)
1. 访问 https://github.com/settings/tokens
2. 点击 "Generate new token" → "Fine-grained personal access tokens"
3. 设置过期时间和权限（至少需要 repo 权限）
4. 复下生成的 token
5. 在执行 `git push` 时，使用 token 代替密码

### 方法 2: 设置 SSH 密钥 (长期间使用推荐)
1. 生成 SSH 密钥：
   ```bash
   ssh-keygen -t ed25519 -C "你的邮箱@example.com"
   ```
2. 复制公钥：
   ```bash
   cat ~/.ssh/id_ed25519.pub
   ```
3. 添加到 GitHub: 访问 https://github.com/settings/keys → "New SSH key"
4. 修改远程仓库 URL：
   ```bash
   git remote set-url origin git@github.com:你的用户名/funasr-spokenly.git
   ```

## 📦 创建项目压缩包用于发布 (可选)

如果希望为用户提供完整的打包文件：

```bash
# 从项目根目录创建压缩包
cd /Users/flyaways/funasr-spokenly
tar -czf funasr-spokenly-v1.0.0.tar.gz --exclude='.git' .
```

然后可以将这个压缩包作为 Release 的附件上传。

## ✅ 完成检查

发布完成后，请确认：

- [ ] 代码已成功推送到 GitHub
- [ ] README.md 正确显示
- [ ] 所有脚本文件(.sh)和Python文件(.py)已上传
- [ ] 已创建初始版本发布(Release)
- [ ] AI CLI 部署指南可正常访问
- [ ] 项目已符合开源项目基本要求

## 💡 额外提示

1. **定期更新**: 可以通过 `git add .`, `git commit -m "更新说明"`, `git push` 来更新代码
2. **版本管理**: 为重要更新创建新的 Release
3. **文档维护**: 随着功能更新维护 README.md 和其他文档
4. **Issue 管理**: 回复用户的 Issue 和反馈

## 🔚 恭喜！

您的 FunASR for Spokenly 项目现在已成功发布到 GitHub！其他人可以通过 `https://github.com/你的用户名/funasr-spokenly` 访问和使用您的项目。

用户可按照 `AI_CLI_Deployment_Guide.md` 中的说明，让 AI 助手自动化完成部署。