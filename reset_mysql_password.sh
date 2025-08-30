#!/bin/bash

echo "MySQL密码重置工具"
echo "=================="

# 停止MySQL服务
echo "1. 停止MySQL服务..."
brew services stop mysql@8.0

# 等待服务完全停止
sleep 3

# 以安全模式启动MySQL
echo "2. 以安全模式启动MySQL..."
mysqld_safe --skip-grant-tables --skip-networking &
MYSQL_PID=$!

# 等待MySQL启动
echo "3. 等待MySQL启动..."
sleep 10

# 重置密码
echo "4. 重置root密码为'password'..."
mysql -u root << EOF
FLUSH PRIVILEGES;
ALTER USER 'root'@'localhost' IDENTIFIED BY 'password';
FLUSH PRIVILEGES;
EOF

# 停止安全模式的MySQL
echo "5. 停止安全模式MySQL..."
kill $MYSQL_PID

# 等待进程结束
sleep 5

# 启动正常的MySQL服务
echo "6. 启动正常MySQL服务..."
brew services start mysql@8.0

# 测试新密码
echo "7. 测试新密码..."
sleep 5
mysql -u root -ppassword -e "SELECT 'Password reset successful!' as message;"

echo "密码重置完成！"
