@echo off
chcp 65001 >nul
echo ========================================
echo 钉钉周报处理工具 - 打包为可执行文件
echo ========================================
echo.
echo 此脚本将把程序打包为独立的 .exe 文件
echo 打包后的文件可以在没有 Python 的电脑上运行
echo.
pause

echo.
echo 正在安装 PyInstaller...
pip install pyinstaller

echo.
echo 正在打包程序...
echo 这可能需要几分钟时间，请耐心等待...
echo.

pyinstaller --onefile --windowed --name="钉钉周报处理工具" --icon=NONE weekly_report_gui.py

echo.
if exist "dist\钉钉周报处理工具.exe" (
    echo ========================================
    echo 打包成功！
    echo ========================================
    echo.
    echo 可执行文件位置：dist\钉钉周报处理工具.exe
    echo.
    echo 注意：使用时需要将以下文件放在同一目录：
    echo - 钉钉周报处理工具.exe
    echo - process_weekly_reports.py
    echo - dingtalk_uploader.py
    echo.
) else (
    echo ========================================
    echo 打包失败！
    echo ========================================
    echo.
    echo 请检查错误信息并重试
    echo.
)

pause
