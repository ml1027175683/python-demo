"""
练习2: Pandas基础

目标：
1. 熟悉Pandas的Series和DataFrame
2. 掌握数据读取和基本操作
3. 学会数据筛选和基本统计分析

任务：
1. 创建和操作Series及DataFrame
2. 读取和保存数据
3. 执行数据筛选和基本分析
"""

import pandas as pd
import numpy as np




# 1. 创建Series
# 从列表创建
series1 = pd.Series([1, 3, 5, 7, 9])
print("从列表创建的Series:")
print(series1)

# 带自定义索引的Series
series2 = pd.Series([1, 3, 5, 7, 9], index=['a', 'b', 'c', 'd', 'e'])
print("\n带自定义索引的Series:")
print(series2)
print(f"索引为'b'的值: {series2['b']}")


# 从字典创建
data_dict = {'苹果': 5, '香蕉': 3, '橙子': 8}
series3 = pd.Series(data_dict)
print("\n从字典创建的Series:")
print(series3)

# 2. 创建DataFrame
# 从字典创建
data = {
    '姓名': ['张三', '李四', '王五', '赵六'],
    '年龄': [25, 30, 35, 28],
    '城市': ['北京', '上海', '广州', '深圳'],
    '薪资': [8000, 12000, 15000, 10000]
}
df = pd.DataFrame(data)
print("\n从字典创建的DataFrame:")
print(df)

# 3. DataFrame基本信息
print(f"\nDataFrame形状: {df.shape}")
print(f"列名: {df.columns.tolist()}")
print(f"索引: {df.index.tolist()}")
print("\n数据类型:")
print(df.dtypes)
print("\n基本统计信息:")
print(df.describe())
# 4. 数据选取和筛选
print("\n选取'姓名'列:")
print(df['姓名'])

print("\n选取'姓名'和'薪资'列:")
print(df[['姓名', '薪资']])

print("\n选取第一行:")
print(df.iloc[0])

print("\n选取前两行:")
print(df.iloc[0:2])

print("\n选取年龄大于28的员工:")
print(df[df['年龄'] > 28])

print("\n选取北京和上海的员工:")
print(df[df['城市'].isin(['北京', '上海'])])

# 5. 数据操作
# 添加新列
df['奖金'] = df['薪资'] * 0.1
print("\n添加奖金列后:")
print(df)

# 修改数据
df.loc[df['城市'] == '北京', '薪资'] = 9000
print("\n修改北京员工薪资后:")
print(df)

# 6. 数据读取和保存
# 创建示例数据并保存为CSV
sample_data = {
    '产品': ['A', 'B', 'C', 'D', 'E'],
    '销量': [100, 150, 80, 200, 120],
    '价格': [10.5, 15.0, 8.0, 12.5, 9.5]
}
sample_df = pd.DataFrame(sample_data)
sample_df.to_csv('products.csv', index=False)
print("\n示例数据已保存到products.csv")

# 读取CSV文件
try:
    loaded_df = pd.read_csv('products.csv')
    print("\n从CSV文件读取的数据:")
    print(loaded_df)
except FileNotFoundError:
    print("products.csv文件不存在")

# 7. 数据分组和聚合
print("\n按价格分组统计销量:")
loaded_df['价格区间'] = pd.cut(loaded_df['价格'], bins=[0, 10, 15, 20,25], labels=['低价', '中价', '高价', '高高价'])
grouped = loaded_df.groupby('价格区间')['销量'].mean()
print(grouped)

# 8. 缺失值处理
# 创建包含缺失值的数据
data_with_nan = {
    '姓名': ['张三', '李四', '王五', '赵六'],
    '年龄': [25, np.nan, 35, 28],
    '城市': ['北京', '上海', None, '深圳']
}
df_nan = pd.DataFrame(data_with_nan)
print("\n包含缺失值的DataFrame:")
print(df_nan)
print("\n检查缺失值:")
print(df_nan.isnull())

# 删除包含缺失值的行
print("\n删除缺失值后:")
print(df_nan.dropna())

# 填充缺失值
df_filled = df_nan.fillna({'年龄': df_nan['年龄'].mean(), '城市': '未知'})
print("\n填充缺失值后:")
print(df_filled)

# 9. 练习任务
print("\n=== 练习任务 ===")
# TODO: 创建一个学生成绩DataFrame，包含姓名、数学、英语、编程三科成绩，计算每个学生的平均分并排序
# TODO: 读取products.csv文件，找出销量最高的产品
# TODO: 创建一个包含日期的数据集，按月份进行分组统计

# 在这里完成你的练习代码