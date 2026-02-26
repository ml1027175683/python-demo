"""
练习1: NumPy基础

目标：
1. 熟悉NumPy数组的创建和基本操作
2. 掌握数组的索引和切片
3. 学会数组的形状操作和基本运算

任务：
1. 创建不同类型的NumPy数组
2. 执行数组索引和切片操作
3. 进行数组间的运算
"""

import numpy as np

print("NumPy version:", np.__version__)
# 1. 创建数组
# 从列表创建数组
arr1 = np.array([1, 2, 3, 4, 5])
print("从列表创建的数组:", arr1)

# 创建特殊数组
zeros_arr = np.zeros(5)
print("全零数组:", zeros_arr)

ones_arr = np.ones((3, 4))
print("全一数组:")
print(ones_arr)

# 创建等差数组
range_arr = np.arange(0, 10, 2)
print("等差数组:", range_arr)

# 创建等间距数组
linspace_arr = np.linspace(0, 1, 5)
print("等间距数组:", linspace_arr)

# 创建随机数组
random_arr = np.random.random((2, 3))
print("随机数组:")
print(random_arr)

# 2. 数组属性
arr2 = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(f"\n数组形状: {arr2.shape}")
print(f"数组维度: {arr2.ndim}")
print(f"数组大小: {arr2.size}")
print(f"数组数据类型: {arr2.dtype}")

# 3. 数组索引和切片
arr3 = np.array([10, 20, 30, 40, 50])
print(f"\n数组: {arr3}")
print(f"第一个元素: {arr3[0]}")
print(f"最后一个元素: {arr3[-1]}")
print(f"第2到第4个元素: {arr3[1:4]}")

# 二维数组索引
arr4 = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(f"\n二维数组:")
print(arr4)
print(f"第1行: {arr4[0]}")
print(f"第2行第3列元素: {arr4[1, 2]}")
print(f"所有行的第2列: {arr4[:, 1]}")

# 4. 数组运算
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(f"\n数组a: {a}")
print(f"数组b: {b}")
print(f"a + b = {a + b}")
print(f"a - b = {a - b}")
print(f"a * b = {a * b}")
print(f"a / b = {a / b}")
print(f"a的平方 = {a ** 2}")
print(f"a和b的点积 = {np.dot(a, b)}")

# 5. 数组形状操作
arr5 = np.arange(12)
print(f"\n原始一维数组: {arr5}")
reshaped_arr = arr5.reshape(3, 4)
print("重塑为3x4数组:")
print(reshaped_arr)

# 6. 数组统计运算
arr6 = np.array([1, 5, 2, 8, 3, 9, 4])
print(f"\n数组: {arr6}")
print(f"最大值: {np.max(arr6)}")
print(f"最小值: {np.min(arr6)}")
print(f"平均值: {np.mean(arr6)}")
print(f"标准差: {np.std(arr6)}")
print(f"求和: {np.sum(arr6)}")

# 7. 布尔索引
arr7 = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print(f"\n数组: {arr7}")
print(f"大于5的元素: {arr7[arr7 > 5]}")
print(f"偶数元素: {arr7[arr7 % 2 == 0]}")

# 8. 练习任务
print("\n=== 练习任务 ===")
# TODO: 创建一个5x5的随机矩阵，找出其中的最大值和最小值及其位置
# TODO: 创建一个数组，包含1到100的所有能被3整除的数字
# TODO: 创建两个3x3矩阵，计算它们的乘积

# 在这里完成你的练习代码