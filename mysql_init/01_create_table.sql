-- 创建test_table表
USE excel_import_db;

CREATE TABLE IF NOT EXISTS test_table (
    id INT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    email VARCHAR(200),
    phone VARCHAR(20),
    department VARCHAR(50),
    salary DECIMAL(10,2),
    hire_date DATE
);

-- 创建索引
CREATE INDEX idx_name ON test_table(name);
CREATE INDEX idx_department ON test_table(department);
CREATE INDEX idx_hire_date ON test_table(hire_date);
