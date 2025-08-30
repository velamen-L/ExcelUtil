@echo off
chcp 65001 >nul
echo Excel数据导入工具 - 打包exe文件
echo ================================
echo.

echo 正在检查依赖...
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo 正在安装PyInstaller...
    pip install pyinstaller
)

echo.
echo 开始打包程序...
echo.

pyinstaller --onefile --windowed --name="Excel数据导入工具" excel_to_db.py

if errorlevel 1 (
    echo 打包失败！
    pause
    exit /b 1
)

echo.
echo 打包完成！
echo exe文件位置: dist\Excel数据导入工具.exe
echo.

pause
