import pandas as pd
import numpy as np

def create_sample_excel():
    """创建示例Excel文件用于测试"""
    
    # 创建示例数据
    data = {
        'id': range(1, 101),
        'name': [f'用户{i}' for i in range(1, 101)],
        'age': np.random.randint(18, 65, 100),
        'email': [f'user{i}@example.com' for i in range(1, 101)],
        'phone': [f'138{str(np.random.randint(10000000, 99999999))}' for _ in range(100)],
        'department': np.random.choice(['技术部', '销售部', '人事部', '财务部'], 100),
        'salary': np.random.randint(5000, 20000, 100),
        'hire_date': pd.date_range('2020-01-01', periods=100, freq='D')
    }
    
    # 创建DataFrame
    df = pd.DataFrame(data)
    
    # 保存为Excel文件
    df.to_excel('sample_data.xlsx', index=False)
    
    print("示例Excel文件已创建: sample_data.xlsx")
    print(f"数据包含 {len(df)} 行，{len(df.columns)} 列")
    print("列名:", list(df.columns))

if __name__ == "__main__":
    create_sample_excel()
