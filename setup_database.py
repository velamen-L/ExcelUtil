#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sqlalchemy
from sqlalchemy import create_engine, text
import sys
from datetime import datetime

def log(message):
    """输出日志信息"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] {message}")

def setup_database():
    """设置数据库和表"""
    
    # 数据库连接配置
    host = 'localhost'
    port = 3307  # Docker MySQL端口
    user = 'root'
    password = 'password'  # MySQL root用户密码
    database_name = 'excel_import_db'
    
    try:
        log("正在连接MySQL服务器...")
        
        # 首先连接到MySQL服务器（不指定数据库）
        engine = create_engine(f"mysql+pymysql://{user}:{password}@{host}:{port}")
        
        with engine.connect() as conn:
            # 检查数据库是否存在
            result = conn.execute(text(f"SHOW DATABASES LIKE '{database_name}'"))
            if result.fetchone():
                log(f"数据库 '{database_name}' 已存在")
            else:
                log(f"正在创建数据库 '{database_name}'...")
                conn.execute(text(f"CREATE DATABASE {database_name}"))
                log(f"数据库 '{database_name}' 创建成功")
            
            conn.commit()
        
        # 连接到新创建的数据库
        log(f"正在连接到数据库 '{database_name}'...")
        db_engine = create_engine(f"mysql+pymysql://{user}:{password}@{host}:{port}/{database_name}")
        
        with db_engine.connect() as conn:
            # 检查表是否存在
            result = conn.execute(text("SHOW TABLES LIKE 'test_table'"))
            if result.fetchone():
                log("表 'test_table' 已存在")
            else:
                log("正在创建表 'test_table'...")
                # 创建表结构（基于示例数据的列）
                create_table_sql = """
                CREATE TABLE test_table (
                    id INT PRIMARY KEY,
                    name VARCHAR(100),
                    age INT,
                    email VARCHAR(200),
                    phone VARCHAR(20),
                    department VARCHAR(50),
                    salary DECIMAL(10,2),
                    hire_date DATE
                )
                """
                conn.execute(text(create_table_sql))
                log("表 'test_table' 创建成功")
            
            conn.commit()
        
        log("数据库设置完成！")
        return True
        
    except Exception as e:
        log(f"数据库设置失败: {str(e)}")
        return False

def main():
    """主函数"""
    print("数据库初始化工具")
    print("=" * 30)
    
    success = setup_database()
    
    if success:
        print("\n✅ 数据库设置成功！")
        print("\n数据库信息:")
        print("- 数据库名: excel_import_db")
        print("- 表名: test_table")
        print("- 主机: localhost")
        print("- 端口: 3306")
        print("- 用户名: root")
        print("\n现在可以运行导入脚本了！")
    else:
        print("\n❌ 数据库设置失败！")
        sys.exit(1)

if __name__ == "__main__":
    main()
