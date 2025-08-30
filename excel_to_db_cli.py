#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pandas as pd
import sqlalchemy
from sqlalchemy import create_engine, text
import argparse
import sys
import os
from datetime import datetime

def log(message):
    """输出日志信息"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] {message}")

def test_connection(host, port, user, password, database):
    """测试数据库连接"""
    try:
        log("正在测试数据库连接...")
        
        if database:
            conn_str = f"mysql+pymysql://{user}:{password}@{host}:{port}/{database}"
        else:
            conn_str = f"mysql+pymysql://{user}:{password}@{host}:{port}"
        
        engine = create_engine(conn_str)
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        
        log("数据库连接测试成功！")
        return engine
    except Exception as e:
        log(f"数据库连接测试失败: {str(e)}")
        return None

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

def import_to_database(engine, df, table_name, if_exists='replace'):
    """导入数据到数据库"""
    try:
        log(f"开始导入数据到表 '{table_name}'...")
        
        df.to_sql(
            name=table_name,
            con=engine,
            if_exists=if_exists,
            index=False,
            method='multi',
            chunksize=1000
        )
        
        log(f"数据导入成功！共导入{len(df)}行数据到表 '{table_name}'")
        return True
    except Exception as e:
        log(f"数据导入失败: {str(e)}")
        return False

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='Excel数据导入数据库工具')
    parser.add_argument('--host', default='localhost', help='数据库主机地址')
    parser.add_argument('--port', type=int, default=3306, help='数据库端口')
    parser.add_argument('--user', default='root', help='数据库用户名')
    parser.add_argument('--password', default='', help='数据库密码')
    parser.add_argument('--database', default='', help='数据库名称')
    parser.add_argument('--file', required=True, help='Excel文件路径')
    parser.add_argument('--table', required=True, help='目标表名')
    parser.add_argument('--preview', action='store_true', help='仅预览数据，不导入')
    parser.add_argument('--if-exists', choices=['fail', 'replace', 'append'], 
                       default='replace', help='如果表存在的处理方式')
    
    args = parser.parse_args()
    
    print("Excel数据导入数据库工具 (命令行版本)")
    print("=" * 50)
    
    # 检查文件是否存在
    if not os.path.exists(args.file):
        log(f"错误: 文件不存在 - {args.file}")
        sys.exit(1)
    
    # 预览数据
    df = preview_excel(args.file)
    if df is None:
        sys.exit(1)
    
    if args.preview:
        log("仅预览模式，不进行导入")
        return
    
    # 测试数据库连接
    engine = test_connection(args.host, args.port, args.user, args.password, args.database)
    if engine is None:
        sys.exit(1)
    
    # 导入数据
    success = import_to_database(engine, df, args.table, args.if_exists)
    
    if success:
        log("操作完成！")
    else:
        log("操作失败！")
        sys.exit(1)

if __name__ == "__main__":
    main()
