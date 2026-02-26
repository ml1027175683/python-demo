"""
练习3: Matplotlib基础

目标：
1. 学会使用Matplotlib绘制基本图表
2. 掌握图表美化和定制技巧
3. 理解多种图表类型的适用场景

任务：
1. 绘制折线图、柱状图、散点图等基本图表
2. 定制图表标题、标签、图例等元素
3. 创建复合图表和子图
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# 设置中文字体支持
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False    # 用来正常显示负号

# 1. 基本折线图
x = np.linspace(0, 10, 100)
y = np.sin(x)
plt.figure(figsize=(10, 6))
plt.plot(x, y)
plt.title('正弦函数图像')
plt.xlabel('X轴')
plt.ylabel('Y轴')
plt.grid(True)
plt.show()

# 2. 多条折线图
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

plt.figure(figsize=(10, 6))
plt.plot(x, y1, label='sin(x)')
plt.plot(x, y2, label='cos(x)')
plt.title('三角函数对比')
plt.xlabel('X轴')
plt.ylabel('Y轴')
plt.legend()
plt.grid(True)
plt.show()

# 3. 柱状图
categories = ['A', 'B', 'C', 'D', 'E']
values = [23, 45, 56, 78, 32]

plt.figure(figsize=(10, 6))
bars = plt.bar(categories, values, color=['#600080', 'blue', 'green', 'orange', 'purple'])
plt.title('各类别数值对比')
plt.xlabel('类别')
plt.ylabel('数值')

# 在柱状图上添加数值标签
for bar, value in zip(bars, values):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
             str(value), ha='center', va='bottom')

plt.show()

# 4. 散点图
x = np.random.randn(100)
y = np.random.randn(100)
colors = np.random.rand(100)
sizes = 1000 * np.random.rand(100)

plt.figure(figsize=(10, 6))
plt.scatter(x, y, c=colors, s=sizes, alpha=0.5, cmap='viridis')
plt.title('散点图示例')
plt.xlabel('X轴')
plt.ylabel('Y轴')
plt.colorbar()
plt.show()

# 5. 直方图
data = np.random.normal(100, 15, 1000)

plt.figure(figsize=(10, 6))
plt.hist(data, bins=30, color='skyblue', edgecolor='black')
plt.title('数据分布直方图')
plt.xlabel('数值')
plt.ylabel('频次')
plt.show()

# 6. 饼图
labels = ['类别A', '类别B', '类别C', '类别D']
sizes = [15, 30, 45, 10]
colors = ['gold', 'yellowgreen', 'lightcoral', 'lightskyblue']
explode = (0, 0.1, 0, 0)  # 突出显示第二个部分

plt.figure(figsize=(8, 8))
plt.pie(sizes, explode=explode, labels=labels, colors=colors,
        autopct='%1.1f%%', shadow=True, startangle=140)
plt.title('各类别占比')
plt.axis('equal')  # 确保饼图是圆形的
plt.show()

# 7. 子图
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# 子图1: 折线图
x = np.linspace(0, 10, 100)
axes[0, 0].plot(x, np.sin(x))
axes[0, 0].set_title('正弦函数')
axes[0, 0].grid(True)

# 子图2: 柱状图
categories = ['A', 'B', 'C', 'D']
values = [3, 7, 5, 9]
axes[0, 1].bar(categories, values, color='orange')
axes[0, 1].set_title('柱状图')

# 子图3: 散点图
x = np.random.randn(50)
y = np.random.randn(50)
axes[1, 0].scatter(x, y)
axes[1, 0].set_title('散点图')

# 子图4: 直方图
data = np.random.randn(1000)
axes[1, 1].hist(data, bins=20, color='green', alpha=0.7)
axes[1, 1].set_title('直方图')

plt.tight_layout()
plt.show()

# 8. 使用Pandas绘图
# 创建示例数据
dates = pd.date_range('2023-01-01', periods=100, freq='D')
sales = np.cumsum(np.random.randn(100)) + 100

df = pd.DataFrame({
    '日期': dates,
    '销售额': sales
})

plt.figure(figsize=(12, 6))
plt.plot(df['日期'], df['销售额'])
plt.title('销售额趋势')
plt.xlabel('日期')
plt.ylabel('销售额')
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()

# 9. 练习任务
print("=== 练习任务 ===")
# TODO: 创建一个显示学生成绩分布的图表，包括各科成绩的对比
# TODO: 绘制气温变化趋势图，包含最高温和最低温两条线
# TODO: 创建一个复合图表，展示产品销售情况（柱状图）和增长率（折线图）

# 在这里完成你的练习代码