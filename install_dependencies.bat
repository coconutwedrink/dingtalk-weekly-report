@echo off
chcp 65001 >nul
echo ========================================
echo 钉钉周报处理工具 - 依赖包安装
echo ========================================
echo.
echo 正在安装所需的 Python 包...
echo.

pip install python-pptx==0.6.21
pip install openpyxl==3.1.2
pip install requests==2.31.0

echo.
echo ========================================
echo 安装完成！
echo ========================================
echo.
echo 现在可以运行 run_gui.bat 启动程序了
echo.
pause
