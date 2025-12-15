"""
练习3: 聚类算法

目标：
1. 理解无监督学习和聚类的基本概念
2. 学会使用Scikit-learn实现K-means聚类
3. 掌握聚类结果的评估方法

任务：
1. 实现K-means聚类算法
2. 使用肘部法则确定最优聚类数
3. 可视化聚类结果
"""

import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import seaborn as sns

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 1. 生成模拟聚类数据
X, y_true = make_blobs(n_samples=300, centers=4, cluster_std=0.60, random_state=0)

# 2. 可视化原始数据
plt.figure(figsize=(12, 4))

plt.subplot(1, 3, 1)
plt.scatter(X[:, 0], X[:, 1], c=y_true, cmap='viridis')
plt.title('原始数据（真实标签）')
plt.xlabel('特征1')
plt.ylabel('特征2')

# 3. K-means聚类
kmeans = KMeans(n_clusters=4, random_state=0)
y_pred = kmeans.fit_predict(X)

# 4. 可视化聚类结果
plt.subplot(1, 3, 2)
plt.scatter(X[:, 0], X[:, 1], c=y_pred, cmap='viridis')
centers = kmeans.cluster_centers_
plt.scatter(centers[:, 0], centers[:, 1], c='red', marker='x', s=200, linewidths=3)
plt.title('K-means聚类结果')
plt.xlabel('特征1')
plt.ylabel('特征2')

# 5. 不同聚类数的效果比较
plt.subplot(1, 3, 3)
kmeans_3 = KMeans(n_clusters=3, random_state=0)
y_pred_3 = kmeans_3.fit_predict(X)
plt.scatter(X[:, 0], X[:, 1], c=y_pred_3, cmap='viridis')
plt.title('K=3的聚类结果')
plt.xlabel('特征1')
plt.ylabel('特征2')

plt.tight_layout()
plt.show()

# 6. 使用肘部法则确定最优聚类数
inertias = []
silhouette_scores = []
K_range = range(1, 11)

for k in K_range:
    if k == 1:
        inertias.append(np.var(X) * len(X))
        silhouette_scores.append(0)
    else:
        kmeans_temp = KMeans(n_clusters=k, random_state=0)
        kmeans_temp.fit(X)
        inertias.append(kmeans_temp.inertia_)
        sil_score = silhouette_score(X, kmeans_temp.labels_)
        silhouette_scores.append(sil_score)

# 7. 可视化肘部法则和轮廓系数
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot(K_range, inertias, 'bo-')
plt.xlabel('聚类数 K')
plt.ylabel('簇内误差平方和 (WCSS)')
plt.title('肘部法则')
plt.grid(True)

plt.subplot(1, 2, 2)
plt.plot(K_range[1:], silhouette_scores[1:], 'ro-')
plt.xlabel('聚类数 K')
plt.ylabel('轮廓系数')
plt.title('轮廓系数分析')
plt.grid(True)

plt.tight_layout()
plt.show()

# 8. 输出不同K值下的评估指标
print("=== 不同聚类数的评估结果 ===")
for k in range(2, 11):
    kmeans_temp = KMeans(n_clusters=k, random_state=0)
    labels = kmeans_temp.fit_predict(X)
    sil_score = silhouette_score(X, labels)
    inertia = kmeans_temp.inertia_
    print(f"K={k}: 轮廓系数={sil_score:.4f}, WCSS={inertia:.2f}")

# 9. 最优聚类数的结果
optimal_k = np.argmax(silhouette_scores[1:]) + 2  # +2因为从K=2开始且argmax从0开始
print(f"\n最优聚类数: {optimal_k} (基于轮廓系数)")

# 10. 使用最优K值重新聚类
kmeans_optimal = KMeans(n_clusters=optimal_k, random_state=0)
y_pred_optimal = kmeans_optimal.fit_predict(X)

plt.figure(figsize=(8, 6))
plt.scatter(X[:, 0], X[:, 1], c=y_pred_optimal, cmap='viridis')
centers = kmeans_optimal.cluster_centers_
plt.scatter(centers[:, 0], centers[:, 1], c='red', marker='x', s=200, linewidths=3)
plt.title(f'最优K值({optimal_k})的聚类结果')
plt.xlabel('特征1')
plt.ylabel('特征2')
plt.show()

# 11. 聚类质量评估
sil_score_optimal = silhouette_score(X, y_pred_optimal)
print(f"最优K值下的轮廓系数: {sil_score_optimal:.4f}")

# 12. 练习任务
print("\n=== 练习任务 ===")
# TODO: 使用真实数据集（如鸢尾花数据）进行聚类分析，与真实标签比较
# TODO: 实现层次聚类并与K-means比较
# TODO: 对图像数据进行聚类，观察聚类效果

# 在这里完成你的练习代码