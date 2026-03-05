# GitHub 部署指南

本指南说明如何将钉钉周报处理工具上传到 GitHub，以及在另一台电脑上如何通过 Trae IDE 使用。

---

## 📤 上传到 GitHub

### 步骤 1: 创建 GitHub 仓库

1. 登录 [GitHub](https://github.com/)
2. 点击右上角的 "+" → "New repository"
3. 填写仓库信息：
   - **Repository name**: `dingtalk-weekly-report`
   - **Description**: 钉钉周报处理工具
   - **可见性**: 选择 Public（公开）或 Private（私有）
   - **不要勾选** "Add a README file"（我们已经有了）
   - **不要勾选** "Add .gitignore"（我们已经有了）
4. 点击 "Create repository"

### 步骤 2: 初始化 Git 仓库

在项目目录打开命令行，执行：

```bash
# 初始化 Git 仓库
git init

# 添加所有文件
git add .

# 提交更改
git commit -m "初始提交：钉钉周报处理工具"

# 添加远程仓库
git remote add origin https://github.com/your-username/dingtalk-weekly-report.git

# 推送到 GitHub
git branch -M main
git push -u origin main
```

### 步骤 3: 验证上传

访问 `https://github.com/your-username/dingtalk-weekly-report` 确认文件已上传。

---

## 📥 在另一台电脑上使用 Trae 调用

### 方式 1: 克隆仓库（推荐）

#### 步骤 1: 安装 Git

如果新电脑没有 Git：
1. 访问 https://git-scm.com/downloads
2. 下载并安装 Git
3. 验证安装：
   ```bash
   git --version
   ```

#### 步骤 2: 在 Trae IDE 中克隆仓库

1. 打开 Trae IDE
2. 点击 "文件" → "克隆仓库" 或使用命令面板（Ctrl+Shift+P）
3. 输入仓库 URL：
   ```
   https://github.com/your-username/dingtalk-weekly-report.git
   ```
4. 选择保存位置
5. 等待克隆完成

#### 步骤 3: 安装依赖

在 Trae IDE 的终端中运行：

```bash
pip install -r requirements.txt
```

#### 步骤 4: 运行程序

在 Trae IDE 中：

```bash
python weekly_report_gui.py
```

或右键点击 `weekly_report_gui.py` → "在终端中运行"

---

### 方式 2: 直接下载 ZIP

#### 步骤 1: 下载仓库

1. 访问 `https://github.com/your-username/dingtalk-weekly-report`
2. 点击绿色的 "Code" 按钮
3. 选择 "Download ZIP"
4. 解压到任意目录

#### 步骤 2: 在 Trae IDE 中打开

1. 打开 Trae IDE
2. 点击 "文件" → "打开文件夹"
3. 选择解压后的文件夹

#### 步骤 3: 安装依赖并运行

在 Trae IDE 的终端中：

```bash
pip install -r requirements.txt
python weekly_report_gui.py
```

---

### 方式 3: 使用 Trae 的 Git 集成

#### 步骤 1: 在 Trae 中打开 Git 视图

1. 打开 Trae IDE
2. 点击左侧的 "源代码管理" 图标（或按 Ctrl+Shift+G）
3. 点击 "克隆仓库"

#### 步骤 2: 输入仓库信息

1. 输入仓库 URL：`https://github.com/your-username/dingtalk-weekly-report.git`
2. 选择保存位置
3. 点击 "克隆"

#### 步骤 3: 安装依赖并运行

克隆完成后，在 Trae 终端中：

```bash
pip install -r requirements.txt
python weekly_report_gui.py
```

---

## 🔄 更新代码

### 在原电脑更新代码

修改代码后，提交并推送到 GitHub：

```bash
# 查看修改
git status

# 添加修改的文件
git add .

# 提交更改
git commit -m "更新说明"

# 推送到 GitHub
git push
```

### 在另一台电脑拉取更新

在 Trae IDE 中：

1. 点击 "源代码管理" 图标
2. 点击 "拉取" 按钮
3. 或在终端中运行：
   ```bash
   git pull
   ```

---

## 📋 需要上传到 GitHub 的文件

### ✅ 必须上传

- `process_weekly_reports.py` - 核心处理脚本
- `weekly_report_gui.py` - GUI 界面程序
- `dingtalk_uploader.py` - 钉钉上传模块
- `requirements.txt` - 依赖包列表
- `README.md` - 项目说明（重命名自 README_GITHUB.md）
- `.gitignore` - Git 忽略文件

### ✅ 推荐上传

- `run_gui.bat` - Windows 启动脚本
- `install_dependencies.bat` - 依赖安装脚本
- `build_exe.bat` - 打包脚本
- `部署指南.md` - 部署说明
- `钉钉自动更新指南.md` - 钉钉配置说明
- `文件清单.md` - 文件清单

### ❌ 不要上传

- `*.xlsx` - Excel 数据文件（包含敏感数据）
- `dingtalk_config.txt` - 钉钉配置（包含敏感信息）
- `周报/` - PPT 周报文件夹
- `__pycache__/` - Python 缓存
- `test_*.py` - 测试文件
- `example_report.pptx` - 示例文件

这些文件已在 `.gitignore` 中配置，不会被上传。

---

## 🔐 安全建议

### 敏感信息处理

1. **不要上传敏感数据**：
   - Excel 文件（包含业务数据）
   - 钉钉配置文件（包含 API 密钥）
   - PPT 周报文件

2. **使用环境变量**：
   - 在新电脑上配置钉钉凭证时，使用环境变量或 GUI 配置
   - 不要将凭证硬编码在代码中

3. **私有仓库**：
   - 如果包含敏感信息，建议使用私有仓库
   - 只有授权用户才能访问

---

## 🛠️ 故障排查

### 问题 1: Git 克隆失败

**原因**: 网络问题或权限问题

**解决方法**:
1. 检查网络连接
2. 如果是私有仓库，确保有访问权限
3. 尝试使用 SSH 克隆：
   ```bash
   git clone git@github.com:your-username/dingtalk-weekly-report.git
   ```

### 问题 2: 推送失败

**原因**: 权限问题或冲突

**解决方法**:
1. 确保有仓库写入权限
2. 先拉取最新代码：
   ```bash
   git pull
   ```
3. 解决冲突后重新推送

### 问题 3: Trae 无法识别 Python

**原因**: Python 未安装或未配置

**解决方法**:
1. 安装 Python 3.8+
2. 在 Trae 中选择正确的 Python 解释器
3. 重启 Trae IDE

---

## 📚 相关链接

- [GitHub 官方文档](https://docs.github.com/)
- [Git 官方文档](https://git-scm.com/doc)
- [Trae IDE 文档](https://trae.ai/docs)

---

## ✅ 检查清单

上传到 GitHub 前：

- [ ] 已创建 GitHub 仓库
- [ ] 已初始化 Git 仓库
- [ ] 已添加所有必需文件
- [ ] 已配置 `.gitignore`
- [ ] 已提交并推送到 GitHub
- [ ] 已验证文件在 GitHub 上可见

在新电脑上使用前：

- [ ] 已安装 Git
- [ ] 已安装 Python 3.8+
- [ ] 已克隆仓库到本地
- [ ] 已安装依赖包
- [ ] 已测试程序运行

---

## 💡 提示

1. **定期更新**：修改代码后及时推送到 GitHub
2. **版本标签**：使用 Git 标签标记重要版本
3. **分支管理**：使用分支进行功能开发和测试
4. **文档更新**：更新 README 和文档，保持同步

完成以上步骤后，您就可以在任何电脑上通过 Trae IDE 轻松使用这个工具了！🎉
