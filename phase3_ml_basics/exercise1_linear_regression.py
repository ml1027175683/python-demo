"""
练习1: 线性回归

目标：
1. 理解线性回归的基本原理
2. 学会使用Scikit-learn实现线性回归
3. 掌握模型训练、预测和评估的方法

任务：
1. 创建模拟数据集并进行线性回归分析
2. 评估模型性能
3. 可视化回归结果
"""

import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 1. 生成模拟数据
np.random.seed(42)
X = np.linspace(0, 10, 100).reshape(-1, 1)  # 特征
y = 2 * X.ravel() + 1 + np.random.normal(0, 1, 100)  # 目标变量（带有噪声）

# 2. 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. 创建和训练线性回归模型
model = LinearRegression()
model.fit(X_train, y_train)

# 4. 进行预测
y_train_pred = model.predict(X_train)
y_test_pred = model.predict(X_test)

# 5. 模型评估
train_mse = mean_squared_error(y_train, y_train_pred)
test_mse = mean_squared_error(y_test, y_test_pred)
train_r2 = r2_score(y_train, y_train_pred)
test_r2 = r2_score(y_test, y_test_pred)

print(f"训练集MSE: {train_mse:.2f}")
print(f"测试集MSE: {test_mse:.2f}")
print(f"训练集R²: {train_r2:.2f}")
print(f"测试集R²: {test_r2:.2f}")
print(f"回归系数: {model.coef_[0]:.2f}")
print(f"截距: {model.intercept_:.2f}")

# 6. 可视化结果
plt.figure(figsize=(12, 5))

# 训练集结果
plt.subplot(1, 2, 1)
plt.scatter(X_train, y_train, alpha=0.5, label='实际值')
plt.plot(X_train, y_train_pred, color='red', linewidth=2, label='预测值')
plt.title('训练集结果')
plt.xlabel('X')
plt.ylabel('y')
plt.legend()

# 测试集结果
plt.subplot(1, 2, 2)
plt.scatter(X_test, y_test, alpha=0.5, label='实际值')
plt.plot(X_test, y_test_pred, color='red', linewidth=2, label='预测值')
plt.title('测试集结果')
plt.xlabel('X')
plt.ylabel('y')
plt.legend()

plt.tight_layout()
plt.show()

# 7. 多元线性回归示例
# 生成多元数据
np.random.seed(42)
X_multi = np.random.rand(100, 3) * 10  # 3个特征
y_multi = 2*X_multi[:, 0] + 3*X_multi[:, 1] - 1.5*X_multi[:, 2] + np.random.normal(0, 1, 100)

# 划分数据集
X_train_multi, X_test_multi, y_train_multi, y_test_multi = train_test_split(
    X_multi, y_multi, test_size=0.2, random_state=42)

# 训练模型
model_multi = LinearRegression()
model_multi.fit(X_train_multi, y_train_multi)

# 预测和评估
y_train_pred_multi = model_multi.predict(X_train_multi)
y_test_pred_multi = model_multi.predict(X_test_multi)

train_r2_multi = r2_score(y_train_multi, y_train_pred_multi)
test_r2_multi = r2_score(y_test_multi, y_test_pred_multi)

print(f"\n多元线性回归结果:")
print(f"训练集R²: {train_r2_multi:.2f}")
print(f"测试集R²: {test_r2_multi:.2f}")
print(f"回归系数: {model_multi.coef_}")
print(f"截距: {model_multi.intercept_}")

# 8. 练习任务
print("\n=== 练习任务 ===")
# TODO: 使用真实数据集（如波士顿房价数据）进行线性回归分析
# TODO: 实现多项式回归并与线性回归进行比较
# TODO: 使用交叉验证评估线性回归模型的稳定性

# 在这里完成你的练习代码