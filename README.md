# Excel数据导入数据库工具

这是一个用于将Excel文件数据导入到MySQL数据库的桌面应用程序。支持图形用户界面，操作简单直观。

## 功能特点

- ✅ 支持Excel文件(.xlsx, .xls)读取
- ✅ 支持MySQL数据库连接
- ✅ 图形用户界面，操作简单
- ✅ 命令行版本，支持自动化
- ✅ 数据预览功能
- ✅ 实时操作日志
- ✅ 可打包成exe文件
- ✅ 跨平台支持(Windows/macOS/Linux)

## 快速开始

### 方法一：使用启动脚本（推荐）

**Windows用户：**
```bash
install_and_run.bat
```

**macOS/Linux用户：**
```bash
./start.sh
```

### 方法二：手动安装

1. **安装依赖**
```bash
pip install -r requirements.txt
```

2. **运行程序**
```bash
python excel_to_db.py
```

### 方法三：命令行版本

如果图形界面不可用（如macOS缺少tkinter），可以使用命令行版本：

```bash
# 预览Excel文件内容
python excel_to_db_cli.py --file sample_data.xlsx --table test_table --preview

# 导入数据到数据库
python excel_to_db_cli.py --file sample_data.xlsx --table test_table --host localhost --user root --password your_password --database your_database
```

### 方法四：使用Docker MySQL

我们提供了Docker MySQL解决方案，避免本地MySQL配置问题：

```bash
# 启动MySQL容器
./docker_mysql.sh start

# 导入数据到Docker MySQL
python excel_to_db_cli.py --file sample_data.xlsx --table test_table --host localhost --port 3307 --user root --password password --database excel_import_db

# 管理MySQL容器
./docker_mysql.sh status    # 查看状态
./docker_mysql.sh connect   # 连接到MySQL
./docker_mysql.sh test      # 测试连接
./docker_mysql.sh stop      # 停止容器
```

**命令行参数说明：**
- `--file`: Excel文件路径（必需）
- `--table`: 目标表名（必需）
- `--host`: 数据库主机地址（默认localhost）
- `--port`: 数据库端口（默认3306）
- `--user`: 数据库用户名（默认root）
- `--password`: 数据库密码
- `--database`: 数据库名称
- `--preview`: 仅预览数据，不导入
- `--if-exists`: 如果表存在的处理方式（fail/replace/append，默认replace）

## 使用步骤

### 图形界面版本

#### 1. 配置数据库连接

在程序界面中填写数据库连接信息：
- **主机**: 数据库服务器地址（默认localhost）
- **端口**: 数据库端口（默认3306）
- **用户名**: 数据库用户名（默认root）
- **密码**: 数据库密码
- **数据库**: 目标数据库名称

#### 2. 测试连接

点击"测试连接"按钮验证数据库连接是否正常。

#### 3. 选择Excel文件

点击"浏览"按钮选择要导入的Excel文件。

**Excel文件格式要求：**
- 第一行必须是字段名（列名）
- 支持.xlsx和.xls格式
- 数据从第二行开始

#### 4. 设置目标表名

在"目标表名"输入框中输入要创建的表名。

#### 5. 预览数据

点击"预览数据"按钮查看Excel文件的内容，确认数据格式正确。

#### 6. 导入数据

点击"导入数据"按钮将数据导入到数据库中。

### 命令行版本

```bash
# 示例1：预览数据
python excel_to_db_cli.py --file data.xlsx --table employees --preview

# 示例2：导入数据（替换现有表）
python excel_to_db_cli.py --file data.xlsx --table employees --host localhost --user root --password 123456 --database company

# 示例3：导入数据（追加到现有表）
python excel_to_db_cli.py --file data.xlsx --table employees --host localhost --user root --password 123456 --database company --if-exists append
```

## 示例数据

运行以下命令创建示例Excel文件用于测试：

```bash
python create_sample_excel.py
```

这将创建一个包含100行员工数据的示例文件 `sample_data.xlsx`。

## 打包成exe文件

### Windows用户

```bash
build_exe.bat
```

### 手动打包

```bash
# 安装PyInstaller
pip install pyinstaller

# 打包图形界面版本
pyinstaller --onefile --windowed --name="Excel数据导入工具" excel_to_db.py

# 打包命令行版本
pyinstaller --onefile --name="Excel数据导入工具CLI" excel_to_db_cli.py
```

打包后的exe文件将位于 `dist` 目录中。

## 项目结构

```
ExcelUtil/
├── excel_to_db.py          # 主程序文件（图形界面）
├── excel_to_db_cli.py      # 命令行版本
├── requirements.txt        # 依赖包列表
├── README.md              # 项目说明
├── create_sample_excel.py # 创建示例数据
├── test_program.py        # 功能测试脚本
├── build_exe.py           # 打包脚本
├── run.py                 # 启动脚本
├── start.sh               # macOS/Linux启动脚本
├── install_and_run.bat    # Windows安装运行脚本
├── build_exe.bat          # Windows打包脚本
├── venv/                  # Python虚拟环境
└── sample_data.xlsx       # 示例数据文件
```

## 注意事项

1. **Excel文件格式**: 第一行必须是字段名（列名），数据从第二行开始
2. **数据库连接**: 确保数据库连接信息正确，建议先测试连接
3. **表覆盖**: 导入时会覆盖同名表，请谨慎操作
4. **数据类型**: 支持的数据类型会自动转换
5. **大文件处理**: 对于大文件，建议分批导入或使用数据库的批量导入功能
6. **macOS用户**: 如果图形界面不可用，请使用命令行版本

## 系统要求

- Python 3.7+
- MySQL数据库
- Windows/macOS/Linux

## 依赖包

- **pandas**: 数据处理和分析
- **openpyxl**: Excel文件读取
- **sqlalchemy**: 数据库ORM框架
- **pymysql**: MySQL数据库驱动
- **tkinter**: 图形界面（Python内置，可选）

## 故障排除

### 常见问题

1. **数据库连接失败**
   - 检查数据库服务是否启动
   - 确认连接信息正确
   - 检查防火墙设置

2. **Excel文件读取失败**
   - 确认文件格式正确
   - 检查文件是否被其他程序占用
   - 确认文件路径正确

3. **导入数据失败**
   - 检查数据库权限
   - 确认表名合法
   - 检查数据类型兼容性

4. **图形界面无法启动（macOS）**
   - 使用命令行版本：`python excel_to_db_cli.py`
   - 或安装tkinter：`brew install python-tk`

### 获取帮助

如果遇到问题，请检查操作日志中的错误信息，或查看程序输出的详细错误信息。

## 许可证

本项目采用MIT许可证，详见LICENSE文件。
