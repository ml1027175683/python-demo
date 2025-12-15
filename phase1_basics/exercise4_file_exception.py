"""
练习4: 文件操作和异常处理

目标：
1. 学会读写文件
2. 理解异常处理机制
3. 掌握上下文管理器的使用

任务：
1. 读取和写入不同类型的文件
2. 处理可能出现的异常
3. 使用with语句安全地操作文件
"""

# 1. 写入文件
data_to_write = """第一行数据
第二行数据
第三行数据
"""

# 写入文本文件
with open("sample.txt", "w", encoding="utf-8") as f:
    f.write(data_to_write)

print("数据已写入sample.txt文件")

# 2. 读取文件
try:
    with open("sample.txt", "r", encoding="utf-8") as f:
        content = f.read()
        print("文件内容:")
        print(content)
except FileNotFoundError:
    print("文件未找到")
except Exception as e:
    print(f"读取文件时发生错误: {e}")

# 3. 逐行读取文件
try:
    with open("sample.txt", "r", encoding="utf-8") as f:
        print("逐行读取文件:")
        for line_num, line in enumerate(f, 1):
            print(f"第{line_num}行: {line.strip()}")
except FileNotFoundError:
    print("文件未找到")

# 4. 处理JSON文件
import json

# 创建一些数据
students_data = [
    {"name": "张三", "age": 20, "scores": [85, 90, 78]},
    {"name": "李四", "age": 21, "scores": [92, 88, 95]},
    {"name": "王五", "age": 19, "scores": [78, 85, 80]}
]

# 写入JSON文件
with open("students.json", "w", encoding="utf-8") as f:
    json.dump(students_data, f, ensure_ascii=False, indent=2)

print("学生数据已写入students.json文件")

# 读取JSON文件
try:
    with open("students.json", "r", encoding="utf-8") as f:
        loaded_students = json.load(f)
        print("从JSON文件加载的学生数据:")
        for student in loaded_students:
            avg_score = sum(student["scores"]) / len(student["scores"])
            print(f"姓名: {student['name']}, 平均分: {avg_score:.2f}")
except FileNotFoundError:
    print("JSON文件未找到")
except json.JSONDecodeError:
    print("JSON文件格式错误")

# 5. 异常处理练习
def divide_numbers(a, b):
    """安全除法函数"""
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        print("错误: 不能除以零")
        return None
    except TypeError:
        print("错误: 参数必须是数字")
        return None
    except Exception as e:
        print(f"未知错误: {e}")
        return None

print(f"10 / 2 = {divide_numbers(10, 2)}")
print(f"10 / 0 = {divide_numbers(10, 0)}")
print(f"'10' / 2 = {divide_numbers('10', 2)}")

# 6. 自定义异常
class InvalidAgeError(Exception):
    """自定义年龄无效异常"""
    pass

def set_age(age):
    """设置年龄"""
    if not isinstance(age, int):
        raise TypeError("年龄必须是整数")
    if age < 0 or age > 150:
        raise InvalidAgeError("年龄必须在0-150之间")
    return f"年龄设置为: {age}"

# 测试自定义异常
test_ages = [25, -5, 200, "三十"]
for age in test_ages:
    try:
        result = set_age(age)
        print(result)
    except (TypeError, InvalidAgeError) as e:
        print(f"设置年龄{age}时出错: {e}")

# 7. 练习任务
print("\n=== 练习任务 ===")
# TODO: 创建一个程序，读取一个文本文件，统计其中每个单词出现的次数
# TODO: 编写一个日志记录函数，可以将信息写入日志文件
# TODO: 创建一个配置文件读取器，可以从JSON文件中读取配置信息

# 在这里完成你的练习代码