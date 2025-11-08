#!/usr/bin/env python3
"""
图表可视化网站启动脚本
作者: 022340507 徐秋莲
"""

import os
import sys
from app import app

def main():
    print("=" * 60)
    print("📊 图表可视化网站")
    print("作者: 022340507 徐秋莲")
    print("=" * 60)
    
    # 检查依赖
    try:
        import flask
        import matplotlib
        import numpy
        print("✅ 依赖检查通过")
    except ImportError as e:
        print(f"❌ 缺少依赖: {e}")
        print("请运行: pip install -r requirements.txt")
        sys.exit(1)
    
    # 启动服务器
    print("🚀 启动服务器...")
    print("📍 网站地址: http://localhost:5000")
    print("⏹️  按 Ctrl+C 停止服务器")
    print("-" * 60)
    
    try:
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n👋 服务器已停止")
    except Exception as e:
        print(f"❌ 启动失败: {e}")

if __name__ == '__main__':
    main()