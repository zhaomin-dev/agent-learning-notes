"""
Topic: Type Conversion & Strings

What I learned:
- 类型转换（str, int, float, bool）
- 字符串基础用法（索引、切片、格式化）
"""

# 类型转换
weight_lbs = input("Weight (lbs): ")
weight_kg = float(weight_lbs) * 0.45
print(weight_kg)

# 字符串索引与切片
course = "Python for beginners"

print(course[0])     # 第一个字符
print(course[-1])    # 最后一个字符
print(course[0:3])   # 前3个字符
print(course[1:])    # 从第二个到最后
print(course[:5])    # 前5个字符

# 格式化字符串（推荐写法）
first = "John"
last = "Smith"

msg = f"{first} [{last}] is a coder"
print(msg)
