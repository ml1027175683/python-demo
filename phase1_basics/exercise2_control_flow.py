"""
练习2: 控制流

目标：
1. 掌握条件语句的使用
2. 熟练使用循环结构
3. 理解break和continue的用途

任务：
1. 编写条件判断程序
2. 使用for和while循环解决问题
3. 结合条件和循环处理复杂逻辑
"""
import datetime

# 1. 条件语句
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"分数: {score}, 等级: {grade}")
score=70
if score>=90:
    ddgrade="优秀"
elif score>=80:
    ddgrade="良好"
else:
    ddgrat="cc"

print(f"分数:{score} ,等级: {ddgrat}")



# 2. for循环
print("\n打印1到10的数字:")
for i in range(1, 11):
    print(i, end=" ")
print()

for i in range(1, 11):
    if i==10:
        print(i,end=" ")
    else:
        print(i,end="-")
print()

# 遍历列表
fruits = ["苹果", "香蕉", "橙子", "葡萄"]
print("水果列表:")
for fruit in fruits:
    print(f"- {fruit}")

datas =[1,2,"红色","蓝色"]
for data in  datas:
    print(f"- {data}")


# 3. while循环
print("\n倒计时:")
countdown = 5
while countdown > 0:
    print(countdown)
    countdown -= 1
print("发射!")


# 4. 嵌套循环和条件
print("\n乘法表:")
for i in range(1, 10):
    for j in range(1, i+1):
        print(f"{j}×{i}={i*j}", end="\t")
    print()

# 5. break和continue
print("\n查找第一个能被7整除的数:")
numbers = [12, 25, 33, 42, 51, 56, 63, 72]
for num in numbers:
    if num % 7 == 0:
        print(f"找到第一个能被7整除的数: {num}")
        break
    print(f"{num}不能被7整除")

# 6. 练习任务
print("\n=== 练习任务 ===")
# TODO: 编写一个程序，接收用户输入的数字，判断是奇数还是偶数
number = 55
if number % 2 == 0:
    print(f"{number}是偶数")
elif number % 2 == 1:
    print(f"{number}是奇数")

# TODO: 打印斐波那契数列的前20项
fib_sequence = [0, 1]
for i in range(2, 20):
    fib_sequence.append(fib_sequence[i-1] + fib_sequence[i-2])
    print(fib_sequence[i])

# TODO: 编写一个简单的猜数字游戏
secret_number = 42
while True:
    guess = int(input("请输入数字: "))
    if guess == secret_number:
        print("恭喜，猜对了！")
        break
    if guess < secret_number:
        print("猜的数字小了")
    elif guess > secret_number:
        print("猜的数字大了")


# 在这里完成你的练习代码