# Quote Generator API

一个基于 FastAPI 的名言生成器应用。

## 本地运行

1. 安装依赖：
```bash
pip install -r requirements.txt
```

2. 运行应用：
```bash
python main.py
```

应用将在 `http://localhost:8000` 运行。

## API 端点

- `GET /` - 主页面
- `GET /api/quotes` - 获取所有名言
- `GET /api/quotes/random` - 获取随机名言
- `POST /api/quotes` - 添加新名言

## 部署到 AWS EC2

### 1. 在 EC2 实例上安装依赖

```bash
# 更新系统
sudo apt update && sudo apt upgrade -y

# 安装 Python 和 pip
sudo apt install python3 python3-pip python3-venv git nginx -y

# 安装 PM2 (可选，用于进程管理)
sudo npm install -g pm2
```

### 2. 克隆项目

```bash
git clone https://github.com/你的用户名/你的仓库名.git
cd 你的仓库名
```

### 3. 设置虚拟环境

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 4. 使用 PM2 运行应用

```bash
pm2 start main.py --name "quote-api" --interpreter python3
pm2 startup
pm2 save
```

### 5. 配置 Nginx

编辑 `/etc/nginx/sites-available/quote-api`：

```nginx
server {
    listen 80;
    server_name 你的域名或IP;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

启用配置：
```bash
sudo ln -s /etc/nginx/sites-available/quote-api /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

## 安全组配置

确保 EC2 安全组开放以下端口：
- 22 (SSH)
- 80 (HTTP)
- 443 (HTTPS，如果使用 SSL)
