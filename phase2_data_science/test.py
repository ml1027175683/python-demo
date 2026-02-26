import matplotlib.pyplot as plt

# 配置中文字体支持
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 数据定义
students = ['张三', '李四', '王五', '赵六']
subjects_scores = {
    '数学': [80, 95, 70, 85],
    '英语': [85, 90, 75, 80],
    '物理': [78, 88, 82, 90],  # 示例新增科目
}

# 动态生成子图
num_subjects = len(subjects_scores)
fig, axes = plt.subplots(1, num_subjects, figsize=(4 * num_subjects, 5))

# 绘制每个科目的柱状图
for idx, (subject, scores) in enumerate(subjects_scores.items()):
    ax = axes[idx] if num_subjects > 1 else axes  # 单科目时 axes 不是数组
    bars = ax.bar(students, scores, color=plt.cm.Set3(idx))  # 使用渐变色
    ax.set_title(f'{subject}成绩')
    ax.set_xlabel('学生')
    ax.set_ylabel('成绩')

    # 在柱状图上添加数值标签
    for bar, score in zip(bars, scores):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1,
                str(score), ha='center', va='bottom')

# 调整布局并显示图表
plt.tight_layout()
plt.show()
