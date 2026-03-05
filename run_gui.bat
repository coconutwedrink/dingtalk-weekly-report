@echo off
chcp 65001 >nul
echo ========================================
echo 钉钉周报处理工具
echo ========================================
echo.
echo 正在启动程序...
echo.

python weekly_report_gui.py

if %errorlevel% neq 0 (
    echo.
    echo ========================================
    echo 程序运行出错！
    echo ========================================
    echo.
    echo 可能的原因：
    echo 1. Python 未安装或未添加到 PATH
    echo 2. 依赖包未安装
    echo.
    echo 请先运行 install_dependencies.bat 安装依赖包
    echo.
)

pause
