from flask import Flask, render_template, jsonify, request
import matplotlib.pyplot as plt
import numpy as np
import io
import base64
import warnings
import logging
import time

# 禁用警告
warnings.filterwarnings('ignore', category=UserWarning)
logging.getLogger('matplotlib.font_manager').setLevel(logging.ERROR)

app = Flask(__name__)

# 设置中文字体支持
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['figure.dpi'] = 100
plt.rcParams['savefig.dpi'] = 100

def fig_to_base64(fig):
    """将matplotlib图表转换为base64编码的图片"""
    img = io.BytesIO()
    fig.savefig(img, format='png', bbox_inches='tight')
    img.seek(0)
    return base64.b64encode(img.getvalue()).decode()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chart/<int:chart_id>')
def get_chart(chart_id):
    refresh = request.args.get('refresh', False, type=lambda x: x.lower() == 'true')
    fig = None
    
    if chart_id == 1:
        # 题目1：线型与颜色设置
        dates = [3, 8, 13, 17, 25, 31]
        
        if refresh:
            # 生成随机汇率数据
            np.random.seed(int(time.time()))
            rate_2017 = [6.8007 + (np.random.random() - 0.5) * 0.2 for _ in dates]
            rate_2019 = [6.8640 + (np.random.random() - 0.5) * 0.2 for _ in dates]
        else:
            rate_2017 = [6.8007, 6.8060, 6.7835, 6.7700, 6.7511, 6.7265]
            rate_2019 = [6.8640, 6.8881, 6.8662, 6.8827, 6.8737, 6.8841]

        fig, ax = plt.subplots(figsize=(10, 6))
        ax.plot(dates, rate_2017, linestyle='-.', color='g', linewidth=1, label='2017年7月')
        ax.plot(dates, rate_2019, linestyle='--', color=(0.8, 0.2, 0.4), linewidth=3, label='2019年7月')
        ax.set_xlabel('日期')
        ax.set_ylabel('汇率（美元/人民币）')
        title = '2017年7月与2019年7月美元/人民币汇率走势'
        if refresh:
            title += ' (动态生成)'
        ax.set_title(title)
        ax.legend()
        ax.grid(True, alpha=0.3)
        
    elif chart_id == 2:
        # 题目2：填充区域和数据标记
        quarters = ['第1季度', '第2季度', '第3季度', '第4季度']
        
        if refresh:
            # 生成随机销售额数据
            np.random.seed(int(time.time()))
            product_A = [2144 + np.random.randint(-500, 1000) for _ in quarters]
            product_C = [153 + np.random.randint(-100, 500) for _ in quarters]
        else:
            product_A = [2144, 4617, 7674, 4409]
            product_C = [153, 1214, 2414, 680]

        fig, ax = plt.subplots(figsize=(10, 6))
        ax.plot(quarters, product_A, marker='o', label='产品A', linewidth=2)
        ax.plot(quarters, product_C, marker='o', label='产品C', linewidth=2)
        ax.fill_between(range(len(quarters)), product_A, product_C, facecolor='#ADD8E6', alpha=0.3)
        ax.set_xlabel('季度')
        ax.set_ylabel('销售额（万元）')
        title = '产品A和产品C季度销售额对比'
        if refresh:
            title += ' (动态生成)'
        ax.set_title(title)
        ax.legend()
        ax.grid(True, alpha=0.3)
        
    elif chart_id == 3:
        # 题目3：使用颜色映射表
        if refresh:
            np.random.seed(int(time.time()))
        else:
            np.random.seed(42)
            
        x = np.random.rand(50)
        y = np.random.rand(50)
        colors = np.random.rand(50)

        fig, ax = plt.subplots(figsize=(10, 6))
        scatter = ax.scatter(x, y, c=colors, cmap='Blues', s=100, alpha=0.7)
        ax.set_xlabel('X轴')
        ax.set_ylabel('Y轴')
        title = '使用Blues颜色映射表的散点图'
        if refresh:
            title += ' (动态生成)'
        ax.set_title(title)
        plt.colorbar(scatter, ax=ax, label='颜色值')
        ax.grid(True, alpha=0.3)
        
    elif chart_id == 4:
        # 题目4：字体设置与数据标记属性
        days = list(range(4, 19))
        
        if refresh:
            np.random.seed(int(time.time()))
            # 生成随机温度数据
            max_temp = [30 + np.random.randint(-3, 6) for _ in days]
            min_temp = [20 + np.random.randint(-5, 5) for _ in days]
        else:
            max_temp = [32, 33, 34, 34, 33, 34, 33, 32, 31, 30, 29, 30, 29, 26, 25]
            min_temp = [19, 19, 20, 22, 24, 22, 22, 22, 21, 20, 22, 16, 18, 17, 16]

        fig, ax = plt.subplots(figsize=(12, 6))
        ax.plot(days, max_temp, marker='^', mec='red', mfc='white', label='最高温度', linewidth=2, color='blue')
        ax.plot(days, min_temp, marker='o', label='最低温度', linewidth=2, color='orange')
        
        # 只在原始数据中显示标注
        if not refresh:
            ax.annotate('最大气温', xy=(6, 34), xytext=(8, 35), 
                       arrowprops=dict(arrowstyle='->', color='red'), fontsize=12, weight='bold')
        
        ax.set_xlabel('日期')
        ax.set_ylabel('温度 (°C)')
        title = '未来15天最高气温和最低气温的走势'
        if refresh:
            title += ' (动态生成)'
        ax.set_title(title)
        ax.legend()
        ax.grid(True, alpha=0.3)
        
    elif chart_id == 5:
        # 题目5：切换主题风格
        plt.style.use('ggplot')
        x = np.linspace(-4, 4, 100)
        
        if refresh:
            # 生成随机二次函数系数
            np.random.seed(int(time.time()))
            a = 0.5 + np.random.random() * 2
            b = -2 + np.random.random() * 4
            c = -1 + np.random.random() * 2
            y = a * x**2 + b * x + c
            equation = f'y = {a:.2f}x² + {b:.2f}x + {c:.2f}'
        else:
            y = x**2
            equation = 'y = x²'

        fig, ax = plt.subplots(figsize=(10, 6))
        ax.plot(x, y, linewidth=2, color='#2E86AB')
        ax.set_xlabel('X轴')
        ax.set_ylabel('Y轴')
        title = f'使用ggplot主题风格的折线图 ({equation})'
        if refresh:
            title += ' (动态生成)'
        ax.set_title(title)
        plt.style.use('default')
        
    if fig:
        img_base64 = fig_to_base64(fig)
        plt.close(fig)
        return jsonify({'image': img_base64})
    
    return jsonify({'error': '图表不存在'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)