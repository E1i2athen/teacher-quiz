#!/bin/bash
# 启动脚本 - 适配 Render 环境
# 在 Render 上会自动设置 PORT 环境变量

cd /home/luckycat/teaching-ai-system

# 确保上传目录存在（Render 的磁盘挂载）
mkdir -p uploads

# 使用 gunicorn 启动（Render 推荐的 WSGI 服务器）
exec gunicorn --bind 0.0.0.0:$PORT --workers 2 --threads 2 app:app
