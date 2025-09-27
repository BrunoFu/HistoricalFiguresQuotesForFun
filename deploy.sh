#!/bin/bash

# AWS EC2 部署脚本
# 在 EC2 实例上运行此脚本

echo "开始部署 Quote Generator API..."

# 更新系统
echo "更新系统包..."
sudo apt update && sudo apt upgrade -y

# 安装必要软件
echo "安装 Python, Nginx, Git..."
sudo apt install python3 python3-pip python3-venv git nginx -y

# 安装 Node.js 和 PM2 (用于进程管理)
echo "安装 Node.js 和 PM2..."
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt-get install -y nodejs
sudo npm install -g pm2

# 创建应用目录
echo "设置应用目录..."
cd /home/ubuntu
git clone https://github.com/你的用户名/你的仓库名.git quote-api
cd quote-api

# 设置 Python 虚拟环境
echo "设置 Python 虚拟环境..."
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 使用 PM2 启动应用
echo "启动应用..."
pm2 start main.py --name "quote-api" --interpreter python3
pm2 startup
pm2 save

# 配置 Nginx
echo "配置 Nginx..."
sudo tee /etc/nginx/sites-available/quote-api > /dev/null <<EOF
server {
    listen 80;
    server_name _;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
    }
}
EOF

# 启用 Nginx 配置
sudo ln -sf /etc/nginx/sites-available/quote-api /etc/nginx/sites-enabled/
sudo rm -f /etc/nginx/sites-enabled/default
sudo nginx -t
sudo systemctl restart nginx
sudo systemctl enable nginx

echo "部署完成！"
echo "你的应用现在可以通过 http://你的EC2公网IP 访问"
echo ""
echo "常用命令："
echo "- 查看应用状态: pm2 status"
echo "- 重启应用: pm2 restart quote-api"
echo "- 查看日志: pm2 logs quote-api"
echo "- 更新代码: cd /home/ubuntu/quote-api && git pull && pm2 restart quote-api"
