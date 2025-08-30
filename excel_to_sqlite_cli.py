#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pandas as pd
import sqlite3
import argparse
import sys
import os
from datetime import datetime

def log(message):
    """输出日志信息"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] {message}")

def setup_sqlite_database(database_path):
    """设置SQLite数据库和表"""
    try:
        log(f"正在创建SQLite数据库: {database_path}")
        
        conn = sqlite3.connect(database_path)
        cursor = conn.cursor()
        
        # 检查表是否存在
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='test_table'")
        if cursor.fetchone():
            log("表 'test_table' 已存在")
        else:
            log("正在创建表 'test_table'...")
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
        return True
        
    except Exception as e:
        log(f"数据库设置失败: {str(e)}")
        return False

def preview_excel(file_path):
    """预览Excel文件内容"""
    try:
        log(f"正在读取Excel文件: {file_path}")
        
        df = pd.read_excel(file_path)
        log(f"Excel文件读取成功，共{len(df)}行数据")
        log(f"列名: {list(df.columns)}")
        
        print("\n前5行数据预览:")
        print(df.head().to_string(index=False))
        
        return df
    except Exception as e:
        log(f"读取Excel文件失败: {str(e)}")
        return None

def import_to_sqlite(database_path, df, table_name, if_exists='replace'):
    """导入数据到SQLite数据库"""
    try:
        log(f"开始导入数据到表 '{table_name}'...")
        
        # 连接到SQLite数据库
        conn = sqlite3.connect(database_path)
        
        # 导入数据
        df.to_sql(
            name=table_name,
            con=conn,
            if_exists=if_exists,
            index=False
        )
        
        conn.close()
        
        log(f"数据导入成功！共导入{len(df)}行数据到表 '{table_name}'")
        return True
    except Exception as e:
        log(f"数据导入失败: {str(e)}")
        return False

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='Excel数据导入SQLite数据库工具')
    parser.add_argument('--file', required=True, help='Excel文件路径')
    parser.add_argument('--table', default='test_table', help='目标表名')
    parser.add_argument('--database', default='excel_import.db', help='SQLite数据库文件路径')
    parser.add_argument('--preview', action='store_true', help='仅预览数据，不导入')
    parser.add_argument('--if-exists', choices=['fail', 'replace', 'append'], 
                       default='replace', help='如果表存在的处理方式')
    
    args = parser.parse_args()
    
    print("Excel数据导入SQLite数据库工具")
    print("=" * 50)
    
    # 检查文件是否存在
    if not os.path.exists(args.file):
        log(f"错误: 文件不存在 - {args.file}")
        sys.exit(1)
    
    # 设置数据库
    if not setup_sqlite_database(args.database):
        sys.exit(1)
    
    # 预览数据
    df = preview_excel(args.file)
    if df is None:
        sys.exit(1)
    
    if args.preview:
        log("仅预览模式，不进行导入")
        return
    
    # 导入数据
    success = import_to_sqlite(args.database, df, args.table, args.if_exists)
    
    if success:
        log("操作完成！")
        print(f"\n数据库文件位置: {os.path.abspath(args.database)}")
        print(f"表名: {args.table}")
        print(f"导入数据行数: {len(df)}")
    else:
        log("操作失败！")
        sys.exit(1)

if __name__ == "__main__":
    main()
