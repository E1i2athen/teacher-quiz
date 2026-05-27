# 教学智能生成系统 - Flask Web应用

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

- Python 3.8+
- Flask 2.0+
- PyMuPDF, python-pptx, python-docx
- PyTorch + Transformers

## 📦 项目结构

```
teaching-ai/
├── app/                    # 应用程序核心
├── templates/              # Web模板
├── static/                 # 静态资源
├── uploads/                # 上传文件目录
├── requirements.txt       # Python依赖
└── app.py                 # 主程序入口
```

## 🐛 常见问题

### 端口被占用？
```bash
python app.py --port 8080
```

### 依赖安装失败？
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

**项目地址**: https://gitlab.sigmai.net/hzj2026/teaching-ai
