#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Teaching AI System - 简化版打包脚本
直接使用 PyInstaller 打包成单个 .exe 文件
"""

import os
import sys
import subprocess
import argparse

def log_info(message):
    print(f"[INFO] {message}")

def log_success(message):
    print(f"[SUCCESS] {message}")

def log_error(message):
    print(f"[ERROR] {message}")
    sys.exit(1)

def check_pyinstaller():
    """检查 PyInstaller"""
    try:
        import PyInstaller
        log_info(f"PyInstaller 版本: {PyInstaller.__version__}")
        return True
    except ImportError:
        log_info("正在安装 PyInstaller...")
        subprocess.run([sys.executable, '-m', 'pip', 'install', 'PyInstaller'], check=True)
        return True

def package_app(output_dir='releases'):
    """打包应用"""
    log_info("开始打包 Teaching AI System...")
    
    # 检查必要的文件
    if not os.path.exists('app.py'):
        log_error("未找到 app.py 文件")
    
    if not os.path.exists('templates'):
        log_error("未找到 templates 文件夹")
    
    # 确保输出目录存在
    os.makedirs(output_dir, exist_ok=True)
    
    # 构建 PyInstaller 命令
    cmd = [
        sys.executable, '-m', 'PyInstaller',
        '--onefile',           # 打包成单个文件
        '--windowed',          # 无控制台窗口
        '--name=Teaching AI System',
        '--add-data=templates;templates',
        '--add-data=uploads;uploads',
        '--hidden-import=flask',
        '--hidden-import=flask_cors',
        '--hidden-import=fitz',
        '--hidden-import=pptx',
        '--hidden-import=docx',
        '--hidden-import=numpy',
        '--hidden-import=pandas',
        '--hidden-import=torch',
        '--hidden-import=transformers',
        '--hidden-import=nltk',
        '--hidden-import=sklearn',
        '--clean',
        '--distpath', output_dir,
        'app.py'
    ]
    
    log_info(f"运行 PyInstaller: {' '.join(cmd)}")
    
    try:
        result = subprocess.run(cmd, check=True)
        log_success("打包成功！")
        
        # 显示生成的文件
        exe_path = os.path.join(output_dir, 'Teaching AI System.exe')
        if os.path.exists(exe_path):
            size = os.path.getsize(exe_path) / (1024 * 1024)  # MB
            log_info(f"生成的文件: {exe_path}")
            log_info(f"文件大小: {size:.2f} MB")
        else:
            # 检查 dist 目录
            dist_dir = os.path.join(output_dir, 'dist')
            if os.path.exists(dist_dir):
                files = os.listdir(dist_dir)
                for f in files:
                    log_info(f"生成的文件: {os.path.join(dist_dir, f)}")
        
    except subprocess.CalledProcessError as e:
        log_error(f"打包失败: {e}")

def main():
    parser = argparse.ArgumentParser(description='Teaching AI System - 一键打包')
    parser.add_argument('--output', '-o', default='releases', help='输出目录')
    parser.add_argument('--skip-check', action='store_true', help='跳过依赖检查')
    
    args = parser.parse_args()
    
    print("=" * 50)
    print("Teaching AI System - 一键打包工具")
    print("=" * 50)
    
    if not args.skip_check:
        check_pyinstaller()
    
    package_app(args.output)
    
    print("=" * 50)
    print("\n使用说明:")
    print("1. 直接双击运行 'Teaching AI System.exe'")
    print("2. 程序会自动在 5000 端口启动 Web 服务")
    print("3. 打开浏览器访问 http://localhost:5000")
    print("=" * 50)

if __name__ == '__main__':
    main()
