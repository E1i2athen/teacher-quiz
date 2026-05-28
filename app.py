#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Teaching AI System - 教学智能生成系统
主程序入口
"""

import os
import sys
import argparse
import webbrowser
import threading
import time
from flask import Flask, render_template, request, jsonify, send_from_directory
from werkzeug.utils import secure_filename

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 应用配置
app = Flask(__name__)
app.config['SECRET_KEY'] = 'teaching-ai-system-secret-key'
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024  # 10MB

# 确保上传目录存在
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# 路由
@app.route('/')
def index():
    """首页"""
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    """上传文件"""
    if 'file' not in request.files:
        return jsonify({'error': '没有文件'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': '未选择文件'}), 400
    
    # 获取文件类型
    file_type = request.form.get('type', 'unknown')
    
    # 保存文件
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)
    
    return jsonify({
        'success': True,
        'filename': filename,
        'filepath': filepath,
        'type': file_type
    })

@app.route('/generate-quiz', methods=['POST'])
def generate_quiz():
    """生成试卷"""
    data = request.get_json()
    
    # 这里可以调用实际的试卷生成逻辑
    # 暂时返回示例数据
    quiz_data = {
        'title': '生成的试卷',
        'questions': [
            {
                'id': 1,
                'type': 'multiple-choice',
                'question': '以下哪个是 Python 的Web框架？',
                'options': ['Django', 'React', 'Vue', 'Angular'],
                'answer': 'A',
                'score': 2
            },
            {
                'id': 2,
                'type': 'fill-in-blank',
                'question': 'Python 中用于创建虚拟环境的命令是 ______。',
                'answer': 'python -m venv',
                'score': 3
            }
        ]
    }
    
    return jsonify({
        'success': True,
        'quiz': quiz_data
    })

@app.route('/generate-ppt', methods=['POST'])
def generate_ppt():
    """生成PPT"""
    data = request.get_json()
    
    # 这里可以调用实际的PPT生成逻辑
    return jsonify({
        'success': True,
        'message': 'PPT生成成功',
        'ppt_filename': 'generated_presentation.pptx'
    })

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    """下载上传的文件"""
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

# 错误处理
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': '页面未找到'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': '内部服务器错误'}), 500

def open_browser():
    """在新线程中打开浏览器"""
    time.sleep(2)  # 等待服务器启动
    url = 'http://localhost:5000'
    webbrowser.open(url)

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='Teaching AI System - 教学智能生成系统')
    parser.add_argument('--port', '-p', type=int, default=5000, help='端口号 (默认: 5000)')
    parser.add_argument('--host', type=str, default='0.0.0.0', help='主机地址 (默认: 0.0.0.0)')
    parser.add_argument('--debug', '-d', action='store_true', help='调试模式')
    parser.add_argument('--no-browser', action='store_true', help='不自动打开浏览器')
    
    args = parser.parse_args()
    
    print("=" * 50)
    print("Teaching AI System - 教学智能生成系统")
    print("=" * 50)
    print(f"启动时间: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"访问地址: http://{args.host}:{args.port}")
    print(f"调试模式: {'开启' if args.debug else '关闭'}")
    print(f"自动打开浏览器: {'否' if args.no_browser else '是'}")
    print("=" * 50)
    
    # 如果不是调试模式且不是无浏览器模式，在后台线程打开浏览器
    if not args.debug and not args.no_browser:
        browser_thread = threading.Thread(target=open_browser, daemon=True)
        browser_thread.start()
    
    app.run(host=args.host, port=args.port, debug=args.debug)

if __name__ == '__main__':
    main()
