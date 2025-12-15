"""
练习2: 分类算法

目标：
1. 理解分类问题的基本概念
2. 学会使用Scikit-learn实现常见的分类算法
3. 掌握分类模型的评估方法

任务：
1. 实现逻辑回归分类
2. 实现决策树分类
3. 比较不同分类算法的性能
"""

import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import seaborn as sns

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 1. 生成模拟分类数据
X, y = make_classification(n_samples=1000, n_features=2, n_redundant=0, 
                           n_informative=2, n_clusters_per_class=1, random_state=42)

# 2. 可视化数据分布
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
scatter = plt.scatter(X[:, 0], X[:, 1], c=y, cmap='viridis')
plt.title('原始数据分布')
plt.xlabel('特征1')
plt.ylabel('特征2')
plt.colorbar(scatter)

# 3. 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. 逻辑回归分类
log_reg = LogisticRegression()
log_reg.fit(X_train, y_train)
y_pred_log = log_reg.predict(X_test)

# 5. 决策树分类
dt_clf = DecisionTreeClassifier(random_state=42)
dt_clf.fit(X_train, y_train)
y_pred_dt = dt_clf.predict(X_test)

# 6. 随机森林分类
rf_clf = RandomForestClassifier(n_estimators=100, random_state=42)
rf_clf.fit(X_train, y_train)
y_pred_rf = rf_clf.predict(X_test)

# 7. 模型评估
print("=== 分类模型评估结果 ===")
print(f"逻辑回归准确率: {accuracy_score(y_test, y_pred_log):.4f}")
print(f"决策树准确率: {accuracy_score(y_test, y_pred_dt):.4f}")
print(f"随机森林准确率: {accuracy_score(y_test, y_pred_rf):.4f}")

print("\n逻辑回归分类报告:")
print(classification_report(y_test, y_pred_log))

print("\n决策树分类报告:")
print(classification_report(y_test, y_pred_dt))

print("\n随机森林分类报告:")
print(classification_report(y_test, y_pred_rf))

# 8. 混淆矩阵可视化
fig, axes = plt.subplots(1, 3, figsize=(15, 4))

# 逻辑回归混淆矩阵
cm_log = confusion_matrix(y_test, y_pred_log)
sns.heatmap(cm_log, annot=True, fmt='d', ax=axes[0], cmap='Blues')
axes[0].set_title('逻辑回归混淆矩阵')
axes[0].set_xlabel('预测标签')
axes[0].set_ylabel('真实标签')

# 决策树混淆矩阵
cm_dt = confusion_matrix(y_test, y_pred_dt)
sns.heatmap(cm_dt, annot=True, fmt='d', ax=axes[1], cmap='Blues')
axes[1].set_title('决策树混淆矩阵')
axes[1].set_xlabel('预测标签')
axes[1].set_ylabel('真实标签')

# 随机森林混淆矩阵
cm_rf = confusion_matrix(y_test, y_pred_rf)
sns.heatmap(cm_rf, annot=True, fmt='d', ax=axes[2], cmap='Blues')
axes[2].set_title('随机森林混淆矩阵')
axes[2].set_xlabel('预测标签')
axes[2].set_ylabel('真实标签')

plt.tight_layout()
plt.show()

# 9. 决策边界可视化
def plot_decision_boundary(X, y, model, title):
    h = 0.02
    x_min, x_max = X[:, 0].min() - 1, X[:, 0].max() + 1
    y_min, y_max = X[:, 1].min() - 1, X[:, 1].max() + 1
    xx, yy = np.meshgrid(np.arange(x_min, x_max, h),
                         np.arange(y_min, y_max, h))
    
    Z = model.predict(np.c_[xx.ravel(), yy.ravel()])
    Z = Z.reshape(xx.shape)
    
    plt.contourf(xx, yy, Z, alpha=0.8, cmap='viridis')
    scatter = plt.scatter(X[:, 0], X[:, 1], c=y, cmap='viridis', edgecolors='k')
    plt.title(title)
    plt.xlabel('特征1')
    plt.ylabel('特征2')

plt.figure(figsize=(15, 5))

# 逻辑回归决策边界
plt.subplot(1, 3, 1)
plot_decision_boundary(X_test, y_test, log_reg, '逻辑回归决策边界')

# 决策树决策边界
plt.subplot(1, 3, 2)
plot_decision_boundary(X_test, y_test, dt_clf, '决策树决策边界')

# 随机森林决策边界
plt.subplot(1, 3, 3)
plot_decision_boundary(X_test, y_test, rf_clf, '随机森林决策边界')

plt.tight_layout()
plt.show()

# 10. 特征重要性（针对决策树和随机森林）
print("\n=== 特征重要性 ===")
print(f"决策树特征重要性: {dt_clf.feature_importances_}")
print(f"随机森林特征重要性: {rf_clf.feature_importances_}")

# 11. 练习任务
print("\n=== 练习任务 ===")
# TODO: 使用鸢尾花数据集进行多分类任务，比较不同算法的性能
# TODO: 实现支持向量机分类并与上述算法比较
# TODO: 使用交叉验证评估分类模型的稳定性

# 在这里完成你的练习代码