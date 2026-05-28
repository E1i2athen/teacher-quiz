#!/bin/bash
# Teaching AI System - 版本打包脚本
# 用法: ./package.sh [version] [description]
# 示例: ./package.sh v1.0.0 "初始版本"

set -e

# 配置
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
RELEASES_DIR="${PROJECT_DIR}/releases"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)

# 版本信息
VERSION=${1:-"v1.0.0-${TIMESTAMP}"}
DESCRIPTION=${2:-"Auto-generated release"}

# 颜色输出
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# 检查依赖
check_dependencies() {
    log_info "检查依赖..."
    
    if ! command -v python3 &> /dev/null; then
        log_error "未找到 python3"
        exit 1
    fi
    
    if ! command -v zip &> /dev/null; then
        log_error "未找到 zip 命令"
        exit 1
    fi
    
    log_success "依赖检查完成"
}

# 创建打包目录结构
create_package_structure() {
    local pkg_dir="${RELEASES_DIR}/package_${VERSION}"
    
    log_info "创建打包目录: ${pkg_dir}"
    mkdir -p "${pkg_dir}"
    mkdir -p "${pkg_dir}/app"
    mkdir -p "${pkg_dir}/templates"
    mkdir -p "${pkg_dir}/static/css"
    mkdir -p "${pkg_dir}/static/js"
    mkdir -p "${pkg_dir}/uploads"
    mkdir -p "${pkg_dir}/config"
    
    # 复制核心文件
    cp -r "${PROJECT_DIR}/app/." "${pkg_dir}/app/" 2>/dev/null || true
    cp -r "${PROJECT_DIR}/templates/." "${pkg_dir}/templates/" 2>/dev/null || true
    cp -r "${PROJECT_DIR}/static/." "${pkg_dir}/static/" 2>/dev/null || true
    
    # 复制配置文件
    cp "${PROJECT_DIR}/requirements.txt" "${pkg_dir}/"
    cp "${PROJECT_DIR}/config.yaml" "${pkg_dir}/config/" 2>/dev/null || true
    cp "${PROJECT_DIR}/.env.example" "${pkg_dir}/config/" 2>/dev/null || true
    
    # 复制 README
    cp "${PROJECT_DIR}/README.md" "${pkg_dir}/"
    
    # 创建版本信息文件
    cat > "${pkg_dir}/VERSION.txt" << EOF
版本号: ${VERSION}
打包时间: $(date '+%Y-%m-%d %H:%M:%S')
描述: ${DESCRIPTION}
EOF
    
    log_success "打包目录结构创建完成"
}

# 创建一键安装脚本
create_installer() {
    local installer_path="${RELEASES_DIR}/install_${VERSION}.sh"
    
    log_info "创建一键安装脚本: ${installer_path}"
    
    cat > "${installer_path}" << 'INSTALLER_EOF'
#!/bin/bash
# Teaching AI System - 一键安装脚本
# 本脚本将自动安装所有依赖并启动系统

set -e

# 配置
INSTALL_DIR="${HOME}/teaching-ai-system"
SERVICE_NAME="teaching-ai"

# 颜色输出
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

log_info() { echo -e "${BLUE}[INFO]${NC} $1"; }
log_success() { echo -e "${GREEN}[SUCCESS]${NC} $1"; }
log_warning() { echo -e "${YELLOW}[WARNING]${NC} $1"; }
log_error() { echo -e "${RED}[ERROR]${NC} $1"; }

# 检查是否以 root 运行（非必须，但建议）
check_permissions() {
    if [[ $EUID -ne 0 ]]; then
        log_warning "建议使用 root 用户运行此脚本以避免权限问题"
    fi
}

# 安装系统依赖
install_system_deps() {
    log_info "安装系统依赖..."
    
    # 检查 Python 是否安装
    if ! command -v python3 &> /dev/null; then
        log_info "安装 Python 3..."
        if command -v apt &> /dev/null; then
            apt update && apt install -y python3 python3-pip
        elif command -v yum &> /dev/null; then
            yum install -y python3 python3-pip
        elif command -v dnf &> /dev/null; then
            dnf install -y python3 python3-pip
        fi
    fi
    
    log_success "系统依赖安装完成"
}

# 创建安装目录
create_directory() {
    log_info "创建安装目录: ${INSTALL_DIR}"
    mkdir -p "${INSTALL_DIR}"
    mkdir -p "${INSTALL_DIR}/uploads"
    mkdir -p "${INSTALL_DIR}/logs"
    log_success "安装目录创建完成"
}

# 安装 Python 依赖
install_python_deps() {
    log_info "安装 Python 依赖..."
    
    # 升级 pip
    python3 -m pip install --upgrade pip
    
    # 安装依赖
    if [[ -f "${INSTALL_DIR}/requirements.txt" ]]; then
        pip3 install -r "${INSTALL_DIR}/requirements.txt"
    else
        log_warning "未找到 requirements.txt，跳过依赖安装"
    fi
    
    log_success "Python 依赖安装完成"
}

# 启动服务
start_service() {
    log_info "启动服务..."
    
    cd "${INSTALL_DIR}"
    
    # 检查是否已有服务运行
    if pgrep -f "python.*app.py" > /dev/null; then
        log_warning "服务已在运行，正在重启..."
        pkill -f "python.*app.py" || true
        sleep 2
    fi
    
    # 启动服务
    nohup python3 app.py > "${INSTALL_DIR}/logs/app.log" 2>&1 &
    
    # 等待服务启动
    sleep 3
    
    # 检查服务是否正常运行
    if pgrep -f "python.*app.py" > /dev/null; then
        log_success "服务启动成功！"
        log_info "服务日志: ${INSTALL_DIR}/logs/app.log"
        log_info "访问地址: http://localhost:5000"
    else
        log_error "服务启动失败，请查看日志"
        exit 1
    fi
}

# 显示说明信息
show_info() {
    echo ""
    echo "=============================================="
    echo "  Teaching AI System 安装完成"
    echo "=============================================="
    echo ""
    echo "📦 安装目录: ${INSTALL_DIR}"
    echo "🌐 访问地址: http://localhost:5000"
    echo "📝 日志文件: ${INSTALL_DIR}/logs/app.log"
    echo ""
    echo "📖 常用命令:"
    echo "  查看日志:    tail -f ${INSTALL_DIR}/logs/app.log"
    echo "  停止服务:    pkill -f 'python.*app.py'"
    echo "  重启服务:    cd ${INSTALL_DIR} && nohup python3 app.py > logs/app.log 2>&1 &"
    echo ""
}

# 主函数
main() {
    log_info "开始安装 Teaching AI System..."
    check_permissions
    create_directory
    
    if [[ -f "${INSTALL_DIR}/requirements.txt" ]]; then
        install_python_deps
    fi
    
    start_service
    show_info
}

main "$@"
INSTALLER_EOF

    chmod +x "${installer_path}"
    log_success "一键安装脚本创建完成: ${installer_path}"
}

# 创建配置文件模板
create_config_template() {
    local config_path="${RELEASES_DIR}/config_${VERSION}.yaml"
    
    log_info "创建配置模板: ${config_path}"
    
    cat > "${config_path}" << 'CONFIG_EOF'
# Teaching AI System 配置文件
# 注意: 此文件为模板，请根据实际情况修改

# 服务器配置
server:
  host: "0.0.0.0"
  port: 5000
  debug: false

# 数据库配置
database:
  type: "sqlite"
  path: "data/teaching_ai.db"

# 文件上传配置
upload:
  max_size: 10485760  # 10MB
  allowed_extensions:
    - ".docx"
    - ".pptx"
    - ".pdf"

# AI 配置
ai:
  # 模型路径或 API 配置
  model_path: "models/"
  temperature: 0.7
  max_tokens: 2048

# 题型配置
quiz:
  question_types:
    multiple-choice:
      default_count: 10
      default_score: 2
    fill-in-blank:
      default_count: 5
      default_score: 3
    short-answer:
      default_count: 3
      default_score: 10
    application:
      default_count: 2
      default_score: 15
    programming:
      default_count: 2
      default_score: 15

# 知识点权重
knowledge_points:
  weight:
    key: 1.5      # 重点
    need_master: 1.2  # 需要掌握
    understand: 1.0   # 了解

# 混合出题配置
mixing:
  ai_percentage: 50  # AI出题比例（%）
CONFIG_EOF

    log_success "配置模板创建完成"
}

# 生成发布说明
generate_release_notes() {
    local notes_path="${RELEASES_DIR}/RELEASE_NOTES_${VERSION}.md"
    
    log_info "生成发布说明: ${notes_path}"
    
    cat > "${notes_path}" << RELEASE_NOTES_EOF
# Teaching AI System v${VERSION} - 发布说明

## 📦 包含文件

- \`\`\`install_${VERSION}.sh\`\`\` - 一键安装脚本
- \`\`\`config_${VERSION}.yaml\`\`\` - 配置模板
- \`\`\`VERSION.txt\`\`\` - 版本信息
- \`\`\`README.md\`\`\` - 使用文档

## ✨ 主要特性

- 自动化安装和部署
- 配置文件模板
- 完整的使用文档

## 🚀 快速开始

\`\`\`bash
# 下载安装脚本
wget https://your-domain.com/releases/install_${VERSION}.sh

# 添加执行权限
chmod +x install_${VERSION}.sh

# 运行安装
./install_${VERSION}.sh
\`\`\`

## 📝 更新日志

- 初始版本发布

## 🔧 系统要求

- Python 3.8+
- Linux/Unix 系统
- 至少 2GB 内存

## 📞 支持

如有问题，请在 GitLab Issues 中提交：
https://gitlab.sigmai.net/hzj2026/teaching-ai/issues
RELEASE_NOTES_EOF

    log_success "发布说明生成完成"
}

# 主函数
main() {
    log_info "========================================"
    log_info "Teaching AI System 版本打包"
    log_info "版本: ${VERSION}"
    log_info "描述: ${DESCRIPTION}"
    log_info "========================================"
    
    check_dependencies
    create_package_structure
    create_installer
    create_config_template
    generate_release_notes
    
    log_success "========================================"
    log_success "打包完成！"
    log_success "释放目录: ${RELEASES_DIR}"
    log_success "========================================"
    
    # 显示生成的文件列表
    echo ""
    log_info "生成的文件:"
    ls -lh "${RELEASES_DIR}/" | grep -E "(install_|config_|RELEASE_NOTES|VERSION)" || echo "无文件"
}

main "$@"
