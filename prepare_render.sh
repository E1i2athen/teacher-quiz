# Render 部署准备脚本
cd /home/luckycat/teaching-ai-system

# 添加所有文件
git add -A

# 提交更改
git commit -m "Add Render deployment support"

# 推送到远程仓库
git push origin main

echo "部署准备完成！接下来：
1. 访问 https://render.com
2. 创建 New Web Service
3. 连接 GitLab 仓库 https://gitlab.sigmai.net/hzj2026/test.git
4. 配置服务设置（见 DEPLOY_RENDER.md）
"
