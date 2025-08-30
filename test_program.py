#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os

def test_imports():
    """测试所有必要的包是否能正常导入"""
    print("测试包导入...")
    
    try:
        import pandas as pd
        print("✓ pandas 导入成功")
    except ImportError as e:
        print(f"✗ pandas 导入失败: {e}")
        return False
    
    try:
        import openpyxl
        print("✓ openpyxl 导入成功")
    except ImportError as e:
        print(f"✗ openpyxl 导入失败: {e}")
        return False
    
    try:
        import sqlalchemy
        print("✓ sqlalchemy 导入成功")
    except ImportError as e:
        print(f"✗ sqlalchemy 导入失败: {e}")
        return False
    
    try:
        import pymysql
        print("✓ pymysql 导入成功")
    except ImportError as e:
        print(f"✗ pymysql 导入失败: {e}")
        return False
    
    try:
        import tkinter
        print("✓ tkinter 导入成功")
    except ImportError as e:
        print(f"✗ tkinter 导入失败: {e}")
        return False
    
    return True

def test_excel_reading():
    """测试Excel文件读取功能"""
    print("\n测试Excel文件读取...")
    
    if not os.path.exists('sample_data.xlsx'):
        print("✗ 示例Excel文件不存在，请先运行 create_sample_excel.py")
        return False
    
    try:
        import pandas as pd
        df = pd.read_excel('sample_data.xlsx')
        print(f"✓ Excel文件读取成功，共{len(df)}行数据")
        print(f"  列名: {list(df.columns)}")
        return True
    except Exception as e:
        print(f"✗ Excel文件读取失败: {e}")
        return False

def test_main_program():
    """测试主程序是否能正常导入"""
    print("\n测试主程序...")
    
    try:
        from excel_to_db import ExcelToDatabaseApp
        print("✓ 主程序导入成功")
        return True
    except Exception as e:
        print(f"✗ 主程序导入失败: {e}")
        return False

def main():
    """主测试函数"""
    print("Excel数据导入工具 - 功能测试")
    print("=" * 40)
    
    # 测试包导入
    if not test_imports():
        print("\n❌ 包导入测试失败，请检查依赖安装")
        return False
    
    # 测试Excel读取
    if not test_excel_reading():
        print("\n❌ Excel读取测试失败")
        return False
    
    # 测试主程序
    if not test_main_program():
        print("\n❌ 主程序测试失败")
        return False
    
    print("\n✅ 所有测试通过！程序可以正常运行")
    print("\n使用方法:")
    print("1. 运行 python excel_to_db.py 启动程序")
    print("2. 或者运行 ./start.sh (macOS/Linux)")
    print("3. 或者运行 install_and_run.bat (Windows)")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
