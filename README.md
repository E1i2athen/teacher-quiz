# 教学智能生成系统 - Flask Web应用

## 📖 项目简介

Teaching AI System 是一个智能化的教学辅助系统，能够根据教师提供的教学大纲（Word）和PPT，自动生成个性化试卷和课件。

## 🚀 快速安装

### 1. 克隆项目

```bash
git clone https://gitlab.sigmai.net/hzj2026/teaching-ai.git
cd teaching-ai
```

### 2. 安装依赖

```bash
# 创建虚拟环境（推荐）
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装Python依赖
pip install -r requirements.txt
```

### 3. 启动应用

```bash
# 启动Web服务（默认端口5000）
python app.py

# 或指定端口
python app.py --port 8080

# 后台运行
nohup python app.py > app.log 2>&1 &
```

### 4. 访问系统

打开浏览器访问：`http://localhost:5000`

## 📝 使用流程

1. **上传教学材料**
   - 上传教学大纲 (.docx)
   - 上传PPT课件 (.pptx)

2. **解析知识点**
   - 系统自动提取知识点
   - 计算知识点权重

3. **配置试卷**
   - 设置题型数量和分值
   - 配置混合出题策略

4. **生成试卷和课件**
   - 点击"生成"按钮
   - 下载生成的Word和PPT文件

## 🔧 技术栈

### 后端
- Python 3.8+
- Flask 2.0+
- PyMuPDF (PDF解析)
- python-pptx (PPT解析)
- python-docx (Word解析)
- PyTorch + Transformers (AI模型)

### 前端
- HTML5
- CSS3
- JavaScript (ES6+)

## 📦 项目结构

```
teaching-ai/
├── app/                    # 应用程序核心
│   ├── __init__.py         # Flask应用初始化
│   ├── models/             # 数据库模型
│   ├── routes/             # Web路由
│   └── utils/              # 工具函数
├── templates/              # Web模板
├── static/                 # 静态资源（CSS, JS）
├── uploads/                # 上传文件目录
├── requirements.txt       # Python依赖
├── app.py                 # 主程序入口
└── README.md              # 本文件
```

## 🐛 常见问题

### Q1: 端口被占用？
```bash
python app.py --port 8080
```

### Q2: Python依赖安装失败？
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Q3: 如何后台运行？
```bash
nohup python app.py > app.log 2>&1 &
```

## 📞 联系方式

- 项目地址: https://gitlab.sigmai.net/hzj2026/teaching-ai
- 问题反馈: 在 GitLab Issues 中提交

## 📄 许可证

MIT License

---

**版本**: v1.0.0  
**最后更新**: 2026年5月
