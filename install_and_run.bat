@echo off
chcp 65001 >nul
echo Excel数据导入数据库工具
echo ================================
echo.

echo 正在检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python环境，请先安装Python 3.7+
    pause
    exit /b 1
)

echo Python环境检查通过
echo.

echo 正在安装依赖包...
pip install -r requirements.txt
if errorlevel 1 (
    echo 依赖安装失败，请检查网络连接或手动安装
    pause
    exit /b 1
)

echo.
echo 依赖安装完成，正在启动程序...
echo.

python excel_to_db.py

pause
