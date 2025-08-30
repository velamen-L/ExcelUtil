import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import sqlalchemy
from sqlalchemy import create_engine, text
import threading
from datetime import datetime

class ExcelToDatabaseApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Excel数据导入数据库工具")
        self.root.geometry("600x500")
        
        self.excel_file_path = ""
        self.engine = None
        
        self.create_widgets()
        
    def create_widgets(self):
        # 数据库配置
        db_frame = ttk.LabelFrame(self.root, text="数据库连接", padding="10")
        db_frame.pack(fill="x", padx=10, pady=5)
        
        ttk.Label(db_frame, text="主机:").grid(row=0, column=0, sticky="w")
        self.host_entry = ttk.Entry(db_frame, width=15)
        self.host_entry.insert(0, "localhost")
        self.host_entry.grid(row=0, column=1, padx=5)
        
        ttk.Label(db_frame, text="端口:").grid(row=0, column=2, sticky="w")
        self.port_entry = ttk.Entry(db_frame, width=8)
        self.port_entry.insert(0, "3306")
        self.port_entry.grid(row=0, column=3, padx=5)
        
        ttk.Label(db_frame, text="用户名:").grid(row=1, column=0, sticky="w")
        self.user_entry = ttk.Entry(db_frame, width=15)
        self.user_entry.insert(0, "root")
        self.user_entry.grid(row=1, column=1, padx=5)
        
        ttk.Label(db_frame, text="密码:").grid(row=1, column=2, sticky="w")
        self.password_entry = ttk.Entry(db_frame, width=15, show="*")
        self.password_entry.grid(row=1, column=3, padx=5)
        
        ttk.Label(db_frame, text="数据库:").grid(row=2, column=0, sticky="w")
        self.database_entry = ttk.Entry(db_frame, width=15)
        self.database_entry.grid(row=2, column=1, padx=5)
        
        ttk.Button(db_frame, text="测试连接", command=self.test_connection).grid(row=2, column=2, columnspan=2, pady=5)
        
        # Excel文件选择
        file_frame = ttk.LabelFrame(self.root, text="Excel文件", padding="10")
        file_frame.pack(fill="x", padx=10, pady=5)
        
        self.file_path_var = tk.StringVar()
        ttk.Entry(file_frame, textvariable=self.file_path_var, state="readonly").pack(side="left", fill="x", expand=True)
        ttk.Button(file_frame, text="浏览", command=self.browse_file).pack(side="right", padx=(5, 0))
        
        # 表名输入
        table_frame = ttk.LabelFrame(self.root, text="目标表名", padding="10")
        table_frame.pack(fill="x", padx=10, pady=5)
        
        self.table_entry = ttk.Entry(table_frame)
        self.table_entry.pack(fill="x")
        
        # 操作按钮
        button_frame = ttk.Frame(self.root)
        button_frame.pack(fill="x", padx=10, pady=5)
        
        ttk.Button(button_frame, text="预览数据", command=self.preview_data).pack(side="left", padx=(0, 5))
        ttk.Button(button_frame, text="导入数据", command=self.import_data).pack(side="left")
        
        # 日志区域
        log_frame = ttk.LabelFrame(self.root, text="操作日志", padding="10")
        log_frame.pack(fill="both", expand=True, padx=10, pady=5)
        
        self.log_text = tk.Text(log_frame, height=15)
        self.log_text.pack(fill="both", expand=True)
        
        self.log("Excel数据导入数据库工具已启动")
        
    def log(self, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.insert("end", f"[{timestamp}] {message}\n")
        self.log_text.see("end")
        
    def browse_file(self):
        file_path = filedialog.askopenfilename(
            title="选择Excel文件",
            filetypes=[("Excel文件", "*.xlsx *.xls"), ("所有文件", "*.*")]
        )
        if file_path:
            self.excel_file_path = file_path
            self.file_path_var.set(file_path)
            self.log(f"已选择文件: {file_path}")
            
    def test_connection(self):
        def test():
            try:
                host = self.host_entry.get()
                port = int(self.port_entry.get())
                user = self.user_entry.get()
                password = self.password_entry.get()
                database = self.database_entry.get()
                
                if database:
                    conn_str = f"mysql+pymysql://{user}:{password}@{host}:{port}/{database}"
                else:
                    conn_str = f"mysql+pymysql://{user}:{password}@{host}:{port}"
                
                engine = create_engine(conn_str)
                with engine.connect() as conn:
                    conn.execute(text("SELECT 1"))
                
                self.engine = engine
                self.log("数据库连接测试成功！")
                messagebox.showinfo("成功", "数据库连接测试成功！")
                
            except Exception as e:
                self.log(f"数据库连接测试失败: {str(e)}")
                messagebox.showerror("错误", f"数据库连接测试失败:\n{str(e)}")
        
        threading.Thread(target=test, daemon=True).start()
        
    def preview_data(self):
        if not self.excel_file_path:
            messagebox.showwarning("警告", "请先选择Excel文件！")
            return
            
        try:
            df = pd.read_excel(self.excel_file_path)
            self.log(f"Excel文件读取成功，共{len(df)}行数据")
            self.log(f"列名: {list(df.columns)}")
            self.log(f"前5行数据预览:")
            for i, row in df.head().iterrows():
                self.log(f"  行{i+1}: {list(row.values)}")
                
        except Exception as e:
            self.log(f"读取Excel文件失败: {str(e)}")
            messagebox.showerror("错误", f"读取Excel文件失败:\n{str(e)}")
            
    def import_data(self):
        if not self.excel_file_path:
            messagebox.showwarning("警告", "请先选择Excel文件！")
            return
            
        if not self.table_entry.get():
            messagebox.showwarning("警告", "请输入目标表名！")
            return
            
        if not self.engine:
            messagebox.showwarning("警告", "请先测试数据库连接！")
            return
            
        def import_thread():
            try:
                self.log("开始导入数据...")
                
                df = pd.read_excel(self.excel_file_path)
                table_name = self.table_entry.get().strip()
                
                df.to_sql(
                    name=table_name,
                    con=self.engine,
                    if_exists='replace',
                    index=False
                )
                
                self.log(f"数据导入成功！共导入{len(df)}行数据到表 '{table_name}'")
                messagebox.showinfo("成功", f"数据导入成功！\n共导入{len(df)}行数据到表 '{table_name}'")
                
            except Exception as e:
                self.log(f"数据导入失败: {str(e)}")
                messagebox.showerror("错误", f"数据导入失败:\n{str(e)}")
        
        threading.Thread(target=import_thread, daemon=True).start()

def main():
    root = tk.Tk()
    app = ExcelToDatabaseApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
