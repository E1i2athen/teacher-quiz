# Teaching AI System - 发布说明

## 📦 项目结构

```
teaching-ai-system/
├── releases/                 # ← 版本安装包目录
│   ├── README.md            # 安装包使用说明
│   ├── package.sh           # Linux/Mac 打包脚本
│   ├── simple_package.py    # 简化版打包脚本
│   ├── package_app.py       # 完整版打包脚本
│   └── build_windows.sh     # Windows EXE 构建脚本
│
├── app.py                   # Flask 主程序
├── requirements.txt         # Python 依赖
├── templates/               # Web 模板
│   └── index.html          # 首页界面
├── static/                  # 静态资源
│   ├── css/                # 样式文件
│   └── js/                 # JavaScript 文件
├── uploads/                 # 上传文件目录
├── logs/                    # 日志目录
└── config/                  # 配置文件目录
```

## 🚀 如何打包发布

### 方法一：使用简化版打包脚本（推荐）

```bash
# 1. 进入 releases 目录
cd /home/luckycat/teaching-ai-system/releases

# 2. 运行打包脚本
python3 simple_package.py

# 或指定输出目录
python3 simple_package.py --output ./releases
```

### 方法二：使用完整版打包脚本

```bash
# 1. 进入 releases 目录
cd /home/luckycat/teaching-ai-system/releases

# 2. 运行完整打包脚本
python3 package_app.py
```

### 方法三：使用 Shell 脚本

```bash
# 1. 进入 releases 目录
cd /home/luckycat/teaching-ai-system/releases

# 2. 运行构建脚本
chmod +x build_windows.sh
./build_windows.sh
```

## 📦 生成的文件

打包完成后，会在 `releases/` 目录生成：

- `Teaching AI System.exe` - Windows 可执行文件
- `setup.iss` - Inno Setup 安装脚本（可用于创建安装程序）
- `teaching-ai.spec` - PyInstaller 配置文件

## 🎯 用户安装和使用

### 方式一：直接运行 (.exe)

1. 用户下载 `Teaching AI System.exe`
2. 双击运行即可使用
3. 打开浏览器访问 `http://localhost:5000`

### 方式二：使用安装程序

1. 用户下载 `setup.exe`
2. 双击运行安装程序
3. 按提示完成安装
4. 在开始菜单找到 "Teaching AI System" 并启动

## 🔧 技术栈

- **后端**: Python 3.8+, Flask 2.0+
- **AI 模型**: PyTorch, Transformers
- **文档解析**: PyMuPDF, python-pptx, python-docx
- **打包工具**: PyInstaller

## 📝 更新日志

### v1.0.0 (2026-05-27)
- 初始版本发布
- 支持上传教学大纲 (.docx) 和PPT (.pptx)
- 支持自动生成试卷和课件
- 一键安装，无需配置环境
- 支持多题型配置（选择题、填空题、简答题、应用题）

## ⚙️ 系统要求

- Windows 10/11 (64位)
- 至少 2GB 可用内存
- 至少 500MB 可用磁盘空间
- Python 3.8+ (如使用源码版)

## 🐛 常见问题

### Q: 程序无法启动？
A: 请确保以管理员权限运行，或关闭杀毒软件后重试。

### Q: 端口被占用？
A: 默认使用5000端口，如被占用可修改配置文件中的端口。

### Q: PDF/PPT解析失败？
A: 请确保文件格式正确，文件大小不超过10MB。

## 📞 支持

- 项目地址: https://gitlab.sigmai.net/hzj2026/teaching-ai
- 问题反馈: 在 GitLab Issues 中提交

## 📄 许可证

MIT License

---

**注意**: 本软件仅供教学使用，请勿用于商业用途。
