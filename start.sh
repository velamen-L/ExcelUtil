#!/bin/bash

echo "Excel数据导入数据库工具"
echo "========================"
echo

# 检查虚拟环境是否存在
if [ ! -d "venv" ]; then
    echo "正在创建虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境
echo "激活虚拟环境..."
source venv/bin/activate

# 检查依赖是否已安装
echo "检查依赖包..."
python3 -c "import pandas, openpyxl, sqlalchemy, pymysql" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "正在安装依赖包..."
    pip install pandas openpyxl sqlalchemy pymysql
fi

echo
echo "启动程序..."
python3 excel_to_db.py
