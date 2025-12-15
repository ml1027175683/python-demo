"""
练习1: Python变量和数据类型

目标：
1. 熟悉Python的基本数据类型
2. 学会变量赋值和基本操作
3. 理解不同类型数据的使用场景

任务：
1. 创建不同类型的变量并执行基本操作
2. 练习字符串操作
3. 理解列表和字典的使用
"""
import logging

# 1. 基本数据类型
# 整数
age = 25
print(f"年龄: {age}，类型: {type(age)}")

age= 28
print(f"年龄: {age}. 类型: {type(age)}")



# 浮点数
height = 1.75
print(f"身高: {height}，类型: {type(height)}")

height= 1.85

# 字符串
name = "张三"
print(f"姓名: {name}，类型: {type(name)}")

# 布尔值
is_student = True
print(f"是否为学生: {is_student}，类型: {type(is_student)}")

# 2. 字符串操作
full_name = "张" + "三"
print(f"完整姓名: {full_name}")

print(f"名字: {type(full_name)}")
# 字符串格式化
introduction = f"我叫{name}，今年{age}岁"
print(introduction)

# 3. 列表操作
hobbies = ["读书", "游泳", "编程"]
print(f"爱好列表: {hobbies}")
print(f"第一个爱好: {hobbies[0]}")

# 添加新爱好
hobbies.append("音乐")
print(f"更新后的爱好: {hobbies}")

# 4. 字典操作
person_info = {
    "name": "张三",
    "age": 25,
    "height": 1.75,
    "hobbies": hobbies
}
print(f"个人信息: {person_info}")
print(f"姓名: {person_info['name']}")
person_info["age"] = 28
print(f"更新后的个人信息: {person_info}")

# 5. 练习任务
# TODO: 创建一个表示学生的字典，包含姓名、年龄、成绩列表等信息
# TODO: 计算该学生的平均成绩
# TODO: 将学生信息格式化输出

print("\n=== 练习任务 ===")
# 在这里完成你的练习代码
student = {
    # 添加学生信息
    "name": "张三",
    "age": 25,
    "sex":1,
    "scores": [90, 85.5, 95]
}
print(f"学生信息: {student}")

# 计算平均成绩的代码
average_score = sum(student["scores"]) / len(student["scores"])
print(f"平均成绩: {average_score}")
print(f"平均成绩: {average_score:2f}")
## 四舍五入保留2位小数
print(f"平均成绩: {average_score:.2f}")

# 格式化输出学生信息
print(f"学生信息: 姓名{student['name']}，年龄{student['age']}，性别{student['sex']}，成绩{student['scores']}")

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    logging.info("开始执行任务")
    # 创建一个表示学生的字典
    student = {
        "name": "张三",
        "age": 25,
        "sex": 1,
        "scores": [90, 85.5, 95]
    }
    # 计算平均成绩
    average_score = sum(student["scores"]) / len(student["scores"])
    # 格式化输出学生信息