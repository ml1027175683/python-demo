"""
练习3: 函数和类

目标：
1. 掌握函数的定义和使用
2. 理解参数传递和返回值
3. 学会创建和使用类
4. 理解面向对象编程的基本概念

任务：
1. 编写各种类型的函数
2. 创建类并使用其属性和方法
3. 理解封装、继承等OOP概念
"""

# 1. 基本函数定义
def greet(name):
    """简单的问候函数"""
    return f"你好, {name}!"

print(greet("张三"))

def count1(count):
    while count<20:
        print(count)
        count+=1
    return  count

print(f"开始计数:{count1(10)}")

# 2. 带默认参数的函数
def calculate_area(length, width=1):
    """计算矩形面积，默认宽度为1"""
    return length * width

print(f"面积1: {calculate_area(5, 3)}")
print(f"面积2: {calculate_area(5)}")  # 使用默认宽度

# 3. 可变参数函数
def sum_numbers(*args):
    """计算任意数量数字的和"""
    total = 0
    for num in args:
        total += num
    return total

print(f"数字和: {sum_numbers(1, 2, 3, 4, 5)}")

# 4. 关键字参数
def create_profile(name, age, **kwargs):
    """创建用户档案"""
    profile = {"name": name, "age": age}
    profile.update(kwargs)
    return profile

user = create_profile("李四", 30, city="北京", job="工程师")
print(f"用户档案: {user}")

# 5. 类的定义和使用
class Student:
    """学生类"""
    
    # 类变量
    school = "AI学习学校"
    
    def __init__(self, name, age, scores=None):
        """初始化学生对象"""
        self.name = name
        self.age = age
        self.scores = scores if scores else []
    
    def add_score(self, subject, score):
        """添加成绩"""
        self.scores.append((subject, score))
    
    def get_average_score(self):
        """计算平均分"""
        if not self.scores:
            return 0
        total = sum(score for _, score in self.scores)
        return total / len(self.scores)
    
    def display_info(self):
        """显示学生信息"""
        print(f"姓名: {self.name}")
        print(f"年龄: {self.age}")
        print(f"学校: {self.school}")
        print("成绩:")
        for subject, score in self.scores:
            print(f"  {subject}: {score}")
        print(f"平均分: {self.get_average_score():.2f}")

# 使用Student类
student1 = Student("王五", 20)
student1.add_score("数学", 90)
student1.add_score("英语", 85)
student1.add_score("编程", 95)
student1.display_info()

# 6. 继承示例
class GraduateStudent(Student):
    """研究生类，继承自学生类"""
    
    def __init__(self, name, age, research_topic, scores=None):
        super().__init__(name, age, scores)
        self.research_topic = research_topic
    
    def display_info(self):
        """重写父类方法"""
        super().display_info()
        print(f"研究方向: {self.research_topic}")

# 使用GraduateStudent类
grad_student = GraduateStudent("赵六", 25, "机器学习")
grad_student.add_score("算法", 92)
grad_student.add_score("论文", 88)
grad_student.display_info()

# 7. 练习任务
print("\n=== 练习任务 ===")
# TODO: 创建一个计算器类，支持加减乘除运算


# TODO: 创建一个银行账户类，支持存款、取款和查询余额功能
# TODO: 编写一个函数，接受一个列表和一个函数作为参数，返回对列表中每个元素应用该函数后的结果列表

# 在这里完成你的练习代码