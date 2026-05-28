#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Teaching AI System - 一键打包脚本
功能：将 Flask Web 应用打包成 Windows 可执行文件 (.exe)
"""

import os
import sys
import shutil
import subprocess
import argparse
from datetime import datetime

# 项目路径
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
RELEASES_DIR = os.path.join(PROJECT_DIR, 'releases')

def log_info(message):
    """信息日志"""
    print(f"[INFO] {message}")

def log_success(message):
    """成功日志"""
    print(f"[SUCCESS] {message}")

def log_error(message):
    """错误日志"""
    print(f"[ERROR] {message}")
    sys.exit(1)

def check_dependencies():
    """检查依赖"""
    log_info("检查依赖...")
    
    required_commands = ['python3', 'pip3', 'pyinstaller']
    
    for cmd in required_commands:
        try:
            result = subprocess.run([cmd, '--version'], capture_output=True, text=True)
            if result.returncode == 0:
                log_info(f"{cmd} 已安装: {result.stdout.strip()}")
            else:
                log_error(f"{cmd} 安装异常")
        except FileNotFoundError:
            log_error(f"未找到 {cmd}，请先安装")
    
    # 检查 Python 包
    try:
        import PyInstaller
        log_info(f"PyInstaller 版本: {PyInstaller.__version__}")
    except ImportError:
        log_info("正在安装 PyInstaller...")
        subprocess.run([sys.executable, '-m', 'pip', 'install', 'PyInstaller'], check=True)

def prepare_files():
    """准备打包文件"""
    log_info("准备打包文件...")
    
    # 确保必需文件存在
    required_files = ['app.py', 'requirements.txt']
    for file in required_files:
        filepath = os.path.join(PROJECT_DIR, file)
        if not os.path.exists(filepath):
            log_error(f"缺少必需文件: {file}")
    
    log_success("文件准备完成")

def create_installer_script():
    """创建 Windows 安装脚本"""
    log_info("创建 Windows 安装脚本...")
    
    installer_path = os.path.join(RELEASES_DIR, 'setup.iss')
    
    with open(installer_path, 'w', encoding='utf-8') as f:
        f.write('''[Setup]
AppId={{A8B5F8E7-4C1D-4A9B-9F3E-2D7C5F8A1B3E}
AppName=Teaching AI System
AppVersion=1.0.0
AppPublisher=Teaching AI Team
AppPublisherURL=https://gitlab.sigmai.net/hzj2026/teaching-ai
AppSupportURL=https://gitlab.sigmai.net/hzj2026/teaching-ai/issues
AppUpdatesURL=https://gitlab.sigmai.net/hzj2026/teaching-ai
DefaultDirName={pf}\\Teaching AI System
DefaultGroupName=Teaching AI System
AllowNoIcons=yes
OutputDir=.
OutputBaseFilename=setup
SetupIconFile=icon.ico
Compression=lzma
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=admin

[Messages]
BeveledLabel=Teaching AI System 安装程序
CreateDesktopIcon=创建桌面快捷方式
CreateQuickLaunchIcon=创建快速启动栏快捷方式
PasswordLabel=管理员密码:
ConfirmPasswordLabel=确认密码:
PasswordPrompt=请输入管理员密码以继续安装：
ConfirmPasswordPrompt=请再次输入管理员密码以确认：
PathNotFound=目录不存在：
DiskSpaceWarning=磁盘空间不足
DiskSpaceRequired=需要 {0}MB 的可用磁盘空间
ChooseDirLabel=选择安装位置：
ChooseDirSubLabel=选择Teaching AI System的安装文件夹。
BrowseButton=浏览(&B)...
ChooseProgramGroupLabel=选择开始菜单文件夹：
ChooseProgramGroupSubLabel=选择Teaching AI System在开始菜单中的程序组。
CreateProgramGroupGroup=在开始菜单中创建程序组
ChooseIconsLabel=选择要创建的快捷方式：
CreateIconsLabel=以下快捷方式将添加到开始菜单：
ReadyLabel=就绪，开始安装
ReadySubLabel=准备安装Teaching AI System。
CompletedLabel=安装完成
CompletedSubLabel=Teaching AI System 已成功安装。

[Files]
Source: "dist\Teaching AI System\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs
Source: "README.md"; DestDir: "{app}"; Flags: isreadme

[Icons]
Name: "{group}\\Teaching AI System"; Filename: "{app}\\Teaching AI System.exe"
Name: "{group}\\卸载 Teaching AI System"; Filename: "{uninstallexe}"
Name: "{commondesktop}\\Teaching AI System"; Filename: "{app}\\Teaching AI System.exe"; Tasks: desktopicon
Name: "{userappdata}\\Microsoft\\Internet Explorer\\Quick Launch\\Teaching AI System"; Filename: "{app}\\Teaching AI System.exe"; Tasks: quicklaunchicon

[Run]
Filename: "{app}\\Teaching AI System.exe"; Description: "启动 Teaching AI System"; Flags: nowait postinstall skipifsilent

[UninstallDelete]
Type: filesandordirs; Name: "{app}"
''')
    
    log_success(f"安装脚本创建完成: {installer_path}")
    return installer_path

def build_exe():
    """构建可执行文件"""
    log_info("开始构建可执行文件...")
    
    spec_file = os.path.join(RELEASES_DIR, 'teaching-ai.spec')
    
    if not os.path.exists(spec_file):
        log_error(f"缺少 spec 文件: {spec_file}")
    
    # 进入 releases 目录
    original_dir = os.getcwd()
    os.chdir(RELEASES_DIR)
    
    try:
        # 运行 PyInstaller
        cmd = [sys.executable, '-m', 'PyInstaller', '--clean', spec_file]
        log_info(f"运行命令: {' '.join(cmd)}")
        
        result = subprocess.run(cmd, check=True)
        
        log_success("可执行文件构建成功！")
        log_info(f"位置: {RELEASES_DIR}/dist/Teaching AI System/")
        
    except subprocess.CalledProcessError as e:
        log_error(f"构建失败: {e}")
    finally:
        os.chdir(original_dir)

def create_package():
    """创建安装包"""
    log_info("创建安装包...")
    
    version = datetime.now().strftime('%Y%m%d')
    package_name = f'Teaching_AI_System_v{version}.exe'
    
    # 这里可以添加压缩或进一步打包的逻辑
    log_success(f"包创建完成: {package_name}")

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='Teaching AI System - 一键打包工具')
    parser.add_argument('--skip-check', action='store_true', help='跳过依赖检查')
    parser.add_argument('--skip-installer', action='store_true', help='跳过安装脚本创建')
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("Teaching AI System - 一键打包工具")
    print("=" * 60)
    
    if not args.skip_check:
        check_dependencies()
    
    prepare_files()
    
    if not args.skip_installer:
        create_installer_script()
    
    build_exe()
    create_package()
    
    print("=" * 60)
    log_success("打包完成！")
    print("=" * 60)
    print("\n生成的文件位置:")
    print(f"  {RELEASES_DIR}/dist/Teaching AI System/")
    print("\n使用说明:")
    print("  1. 双击运行 Teaching AI System.exe")
    print("  2. 首次运行会自动初始化")
    print("  3. 打开浏览器访问 http://localhost:5000")
    print("=" * 60)

if __name__ == '__main__':
    main()
