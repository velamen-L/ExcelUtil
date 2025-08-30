import PyInstaller.__main__
import os

def build_exe():
    """打包程序为exe文件"""
    print("开始打包程序...")
    
    PyInstaller.__main__.run([
        'excel_to_db.py',
        '--onefile',
        '--windowed',
        '--name=Excel数据导入工具',
        '--icon=icon.ico',  # 如果有图标文件的话
        '--add-data=requirements.txt;.',
        '--hidden-import=pandas',
        '--hidden-import=sqlalchemy',
        '--hidden-import=pymysql',
        '--hidden-import=openpyxl',
    ])
    
    print("打包完成！exe文件位于 dist 目录中")

if __name__ == "__main__":
    build_exe()
