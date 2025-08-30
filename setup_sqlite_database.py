#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sqlite3
import os
import sys
from datetime import datetime

def log(message):
    """输出日志信息"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] {message}")

def setup_sqlite_database():
    """设置SQLite数据库和表"""
    
    database_path = 'excel_import.db'
    
    try:
        log("正在创建SQLite数据库...")
        
        # 连接到SQLite数据库（如果不存在会自动创建）
        conn = sqlite3.connect(database_path)
        cursor = conn.cursor()
        
        # 检查表是否存在
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='test_table'")
        if cursor.fetchone():
            log("表 'test_table' 已存在")
        else:
            log("正在创建表 'test_table'...")
            # 创建表结构（基于示例数据的列）
            create_table_sql = """
            CREATE TABLE test_table (
                id INTEGER PRIMARY KEY,
                name TEXT,
                age INTEGER,
                email TEXT,
                phone TEXT,
                department TEXT,
                salary REAL,
                hire_date TEXT
            )
            """
            cursor.execute(create_table_sql)
            log("表 'test_table' 创建成功")
        
        conn.commit()
        conn.close()
        
        log("SQLite数据库设置完成！")
        return True
        
    except Exception as e:
        log(f"数据库设置失败: {str(e)}")
        return False

def main():
    """主函数"""
    print("SQLite数据库初始化工具")
    print("=" * 30)
    
    success = setup_sqlite_database()
    
    if success:
        print("\n✅ 数据库设置成功！")
        print("\n数据库信息:")
        print("- 数据库文件: excel_import.db")
        print("- 表名: test_table")
        print("- 数据库类型: SQLite")
        print("\n现在可以运行导入脚本了！")
    else:
        print("\n❌ 数据库设置失败！")
        sys.exit(1)

if __name__ == "__main__":
    main()
