# Teaching AI System - 一键安装包

本目录存放教学辅助系统的所有版本安装包。

## 📦 当前版本

- **版本**: v1.0.0
- **日期**: 2026年5月27日
- **文件**: `Teaching_AI_System_v20260527.exe`

## 🚀 使用方法

### 方式一：直接运行 (.exe)

1. 下载 `Teaching AI System.exe`
2. 双击运行
3. 程序会自动在 5000 端口启动 Web 服务
4. 打开浏览器访问 `http://localhost:5000`

### 方式二：安装程序安装

1. 下载 `setup.exe`
2. 双击运行安装程序
3. 按提示完成安装
4. 在开始菜单找到 "Teaching AI System" 并启动

## 📋 系统要求

- Windows 10/11 (64位)
- 至少 2GB 可用内存
- 至少 500MB 可用磁盘空间
- Python 3.8+ (如使用源码版)

## 🔧 技术栈

- Python 3.8+
- Flask 2.0+
- PyInstaller (打包工具)
- PyMuPDF (PDF解析)
- python-pptx (PPT解析)
- python-docx (Word解析)
- PyTorch + Transformers (AI模型)

## 📝 更新日志

### v1.0.0 (2026-05-27)
- 初始版本发布
- 支持上传教学大纲和PPT
- 支持自动生成试卷
- 支持生成课件
- 一键安装，无需配置环境

## 🐛 常见问题

### Q: 程序无法启动？
A: 请确保以管理员权限运行，或关闭杀毒软件后重试。

### Q: 端口被占用？
A: 默认使用5000端口，如被占用可修改 `config.yaml` 中的端口配置。

### Q: PDF/PPT解析失败？
A: 请确保文件格式正确，文件大小不超过10MB。

## 📞 支持

- 项目地址: https://gitlab.sigmai.net/hzj2026/teaching-ai
- 问题反馈: 在 GitLab Issues 中提交
- 邮箱: support@teachingai.com

## 📄 许可证

MIT License

---

**注意**: 本软件仅供教学使用，请勿用于商业用途。
