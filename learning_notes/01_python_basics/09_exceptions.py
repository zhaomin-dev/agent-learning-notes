"""
Topic: Exception Handling

What I learned:
- try / except 防止程序崩溃
"""

try:
    age = int(input("Age: "))
    income = 20000
    risk = income / age

    print(f"Your age is {age}")

except ValueError:
    print("请输入数字")

except ZeroDivisionError:
    print("年龄不能为0")