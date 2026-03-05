# 钉钉周报处理工具

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-Internal-green.svg)](LICENSE)

一个用于自动化处理钉钉周报的 Python 工具，支持 PPT 解析、Excel 生成和钉钉自动上传。

## ✨ 功能特点

- 🎯 **自动解析 PPT** - 智能识别 PPT 中的表格内容
- 📊 **生成 Excel** - 自动汇总多周数据，支持时间维度对比
- 🚀 **钉钉集成** - 支持自动上传到钉钉文档或群聊
- 🎨 **友好界面** - 现代化 GUI，操作简单直观
- 📱 **自适应布局** - 支持滚动，适应不同屏幕尺寸
- 💾 **历史数据** - 自动保存历史数据，支持增量更新

## 🚀 快速开始

### 方式 1: 使用 Trae IDE（推荐）

```bash
# 1. 在 Trae IDE 中克隆此仓库
# 2. 安装依赖
pip install -r requirements.txt

# 3. 运行程序
python weekly_report_gui.py
```

### 方式 2: 传统方式

```bash
# 克隆仓库
git clone https://github.com/your-username/dingtalk-weekly-report.git
cd dingtalk-weekly-report

# 安装依赖
pip install -r requirements.txt

# 运行程序
python weekly_report_gui.py
```

### 方式 3: Windows 一键启动

双击运行 `run_gui.bat`

## 📖 使用说明

### 基本使用

1. **选择文件夹** - 选择包含 PPT 周报的文件夹
2. **处理文件** - 点击"处理文件夹"按钮
3. **查看结果** - 生成的 Excel 文件 `weekly_reports_summary.xlsx`

### 钉钉自动上传（可选）

1. 勾选"启用钉钉自动上传"
2. 配置钉钉凭证（AppKey、AppSecret 等）
3. 选择上传模式（更新文档/发送到群聊）
4. 点击"保存配置"

详细配置请参考 [钉钉自动更新指南.md](钉钉自动更新指南.md)

### PPT 文件格式要求

- **文件格式**: `.pptx`
- **文件命名**: `YYYYMMDD周报名称.pptx`（如 `20260306解决方案中心周报.pptx`）
- **表格表头**: `KA客户/解决方案 | 本周进展 | 下周计划 | 负责人`

## 📁 项目结构

```
dingtalk-weekly-report/
├── weekly_report_gui.py           # GUI 主程序
├── process_weekly_reports.py      # 核心处理逻辑
├── dingtalk_uploader.py           # 钉钉上传模块
├── requirements.txt               # 依赖包列表
├── run_gui.bat                    # Windows 启动脚本
├── install_dependencies.bat       # 依赖安装脚本
├── README.md                      # 项目说明
├── 快速开始.md                    # 快速开始指南
├── 部署指南.md                    # 详细部署说明
├── GitHub部署指南.md              # GitHub 使用说明
└── 钉钉自动更新指南.md            # 钉钉配置说明
```

## 💻 系统要求

- **操作系统**: Windows 10/11
- **Python**: 3.8 或更高版本
- **网络**: 如需钉钉上传功能，需要网络连接

## 📦 依赖包

```
python-pptx==0.6.21    # PPT 解析
openpyxl==3.1.2        # Excel 处理
requests==2.31.0       # HTTP 请求
```

## 🔧 部署到其他电脑

### 使用 Trae IDE（推荐）

详细步骤请参考 [快速开始.md](快速开始.md)

简要步骤：
1. 安装 Python 3.8+ 和 Git
2. 在 Trae IDE 中克隆此仓库
3. 安装依赖：`pip install -r requirements.txt`
4. 运行程序：`python weekly_report_gui.py`

### 打包为可执行文件

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name="钉钉周报处理工具" weekly_report_gui.py
```

## ❓ 常见问题

<details>
<summary><b>Q: 提示"python 不是内部或外部命令"</b></summary>

**A**: Python 未安装或未添加到 PATH
- 重新安装 Python 并勾选 "Add Python to PATH"
- 或手动添加 Python 到环境变量

</details>

<details>
<summary><b>Q: 提示"ModuleNotFoundError"</b></summary>

**A**: 依赖包未安装
```bash
pip install -r requirements.txt
```

</details>

<details>
<summary><b>Q: PPT 解析失败</b></summary>

**A**: 确保 PPT 文件是 `.pptx` 格式且包含表格
- 检查文件格式（不是 `.ppt`）
- 确认 PPT 中包含表格
- 检查表格表头是否正确

</details>

<details>
<summary><b>Q: Excel 未更新</b></summary>

**A**: 检查以下几点：
- 文件夹路径是否正确
- PPT 文件格式是否符合要求
- 是否有文件读写权限

</details>

## 📚 文档

- [快速开始](快速开始.md) - 5 分钟快速上手
- [部署指南](部署指南.md) - 详细部署说明
- [GitHub 部署指南](GitHub部署指南.md) - GitHub 使用说明
- [钉钉配置指南](钉钉自动更新指南.md) - 钉钉自动上传配置

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📝 更新日志

### v1.0.0 (2026-03-06)
- ✨ 初始版本发布
- ✅ 支持 PPT 解析和 Excel 生成
- ✅ 支持钉钉自动上传
- ✅ GUI 界面优化
- ✅ 支持滚动布局

## 📄 许可证

本项目仅供内部使用。

## 📧 联系方式

如有问题，请联系开发团队。

---

**Made with ❤️ by Your Team**
