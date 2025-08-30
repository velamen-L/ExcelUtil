#!/bin/bash

echo "Docker MySQL 管理工具"
echo "===================="

case "$1" in
    "start")
        echo "启动MySQL容器..."
        docker-compose up -d
        echo "等待MySQL启动..."
        sleep 10
        echo "MySQL容器已启动，端口: 3307"
        echo "连接信息:"
        echo "- 主机: localhost"
        echo "- 端口: 3307"
        echo "- 用户名: root"
        echo "- 密码: password"
        echo "- 数据库: excel_import_db"
        ;;
    "stop")
        echo "停止MySQL容器..."
        docker-compose down
        echo "MySQL容器已停止"
        ;;
    "restart")
        echo "重启MySQL容器..."
        docker-compose down
        docker-compose up -d
        echo "等待MySQL启动..."
        sleep 10
        echo "MySQL容器已重启"
        ;;
    "status")
        echo "MySQL容器状态:"
        docker ps | grep mysql
        ;;
    "logs")
        echo "MySQL容器日志:"
        docker logs excel_import_mysql
        ;;
    "connect")
        echo "连接到MySQL..."
        docker exec -it excel_import_mysql mysql -u root -ppassword excel_import_db
        ;;
    "test")
        echo "测试MySQL连接..."
        docker exec -it excel_import_mysql mysql -u root -ppassword -e "USE excel_import_db; SELECT COUNT(*) FROM test_table;"
        ;;
    *)
        echo "用法: $0 {start|stop|restart|status|logs|connect|test}"
        echo ""
        echo "命令说明:"
        echo "  start   - 启动MySQL容器"
        echo "  stop    - 停止MySQL容器"
        echo "  restart - 重启MySQL容器"
        echo "  status  - 查看容器状态"
        echo "  logs    - 查看容器日志"
        echo "  connect - 连接到MySQL"
        echo "  test    - 测试数据库连接"
        ;;
esac
