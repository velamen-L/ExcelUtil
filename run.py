#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import subprocess
import importlib

def check_dependencies():
    """检查依赖包是否已安装"""
    required_packages = [
        'pandas',
        'openpyxl', 
        'sqlalchemy',
        'pymysql'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            importlib.import_module(package)
            print(f"✓ {package} 已安装")
        except ImportError:
            missing_packages.append(package)
            print(f"✗ {package} 未安装")
    
    if missing_packages:
        print(f"\n缺少依赖包: {', '.join(missing_packages)}")
        print("请运行以下命令安装依赖:")
        print("pip install -r requirements.txt")
        return False
    
    return True

def main():
    """主函数"""
    print("Excel数据导入数据库工具")
    print("=" * 30)
    
    # 检查依赖
    if not check_dependencies():
        input("\n按回车键退出...")
        return
    
    print("\n所有依赖已安装，正在启动程序...")
    
    try:
        # 导入并运行主程序
        from excel_to_db import main as run_app
        run_app()
    except Exception as e:
        print(f"程序启动失败: {e}")
        input("按回车键退出...")

if __name__ == "__main__":
    main()
