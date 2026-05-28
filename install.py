#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
一键安装脚本 - Teaching AI System
此脚本会自动安装所有依赖并启动系统
"""

import os
import sys
import subprocess
import shutil
from datetime import datetime

def log_info(message):
    print(f"[INFO] {message}")

def log_success(message):
    print(f"[SUCCESS] {message}")

def log_error(message):
    print(f"[ERROR] {message}")

def check_python_version():
    """检查Python版本"""
    log_info("检查Python版本...")
    if sys.version_info < (3, 8):
        log_error("需要 Python 3.8 或更高版本")
        return False
    log_success(f"Python 版本: {sys.version}")
    return True

def create_virtual_environment():
    """创建虚拟环境"""
    log_info("检查虚拟环境...")
    
    venv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'venv')
    
    if not os.path.exists(venv_path):
        log_info("创建虚拟环境...")
        try:
            subprocess.run([sys.executable, '-m', 'venv', venv_path], check=True)
            log_success("虚拟环境创建成功")
        except subprocess.CalledProcessError as e:
            log_error(f"虚拟环境创建失败: {e}")
            return False
    
    return True

def get_python_executable():
    """获取虚拟环境中的Python执行文件路径"""
    venv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'venv')
    
    if sys.platform == 'win32':
        return os.path.join(venv_path, 'Scripts', 'python.exe')
    else:
        return os.path.join(venv_path, 'bin', 'python')

def install_dependencies():
    """安装依赖"""
    log_info("安装依赖...")
    
    python_exec = get_python_executable()
    requirements_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'requirements.txt')
    
    if not os.path.exists(requirements_file):
        log_error(f"未找到 requirements.txt: {requirements_file}")
        return False
    
    try:
        subprocess.run([python_exec, '-m', 'pip', 'install', '--upgrade', 'pip'], check=True)
        subprocess.run([python_exec, '-m', 'pip', 'install', '-r', requirements_file], check=True)
        log_success("依赖安装完成")
        return True
    except subprocess.CalledProcessError as e:
        log_error(f"依赖安装失败: {e}")
        return False

def start_app():
    """启动应用"""
    log_info("启动应用...")
    
    python_exec = get_python_executable()
    app_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'app.py')
    
    try:
        # 启动服务
        subprocess.Popen([python_exec, app_path])
        log_success("应用已启动！")
        log_info("请在浏览器中访问: http://localhost:5000")
        return True
    except subprocess.CalledProcessError as e:
        log_error(f"启动应用失败: {e}")
        return False

def main():
    """主函数"""
    print("=" * 50)
    print("Teaching AI System - 一键安装")
    print("=" * 50)
    
    # 检查Python版本
    if not check_python_version():
        sys.exit(1)
    
    # 创建虚拟环境
    if not create_virtual_environment():
        sys.exit(1)
    
    # 安装依赖
    if not install_dependencies():
        sys.exit(1)
    
    # 启动应用
    if not start_app():
        sys.exit(1)
    
    print("=" * 50)
    log_success("安装完成！")
    print("=" * 50)
    print("\n常用命令:")
    print("  查看日志: tail -f logs/app.log")
    print("  停止服务: pkill -f 'python.*app.py'")
    print("=" * 50)

if __name__ == '__main__':
    main()
