#!/bin/bash
# Windows 可执行文件打包脚本
# 说明：此脚本在 Linux 上运行，需要 wine 环境来构建 Windows .exe 文件

set -e

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
RELEASES_DIR="${PROJECT_DIR}/releases"

echo "========================================"
echo "Teaching AI System - Windows EXE 打包"
echo "========================================"

# 检查是否安装了 PyInstaller
if ! command -v pyinstaller &> /dev/null; then
    echo "安装 PyInstaller..."
    pip3 install pyinstaller
fi

# 检查是否安装了 wine（用于 Windows 打包）
if ! command -v wine &> /dev/null; then
    echo "警告：未安装 wine，将尝试使用 Linux 方式打包"
    echo "如需打包真正的 Windows .exe，请安装 wine:"
    echo "  Ubuntu/Debian: sudo apt install wine"
    echo "  CentOS/RHEL: sudo yum install wine"
fi

# 进入 releases 目录
cd "${RELEASES_DIR}"

# 运行 Python 打包脚本
echo "运行打包脚本..."
python3 package_app.py

# 检查生成的文件
if [ -d "dist/Teaching AI System" ]; then
    echo ""
    echo "打包成功！"
    echo "生成的文件位置:"
    ls -lh "dist/Teaching AI System/"
else
    echo "打包失败，请查看错误信息"
    exit 1
fi

echo ""
echo "========================================"
echo "提示："
echo "1. 可执行文件位于: dist/Teaching AI System/"
echo "2. 可以将整个文件夹打包成 zip 分发"
echo "3. 如需生成安装程序，安装 Inno Setup 并使用 setup.iss"
echo "========================================"
