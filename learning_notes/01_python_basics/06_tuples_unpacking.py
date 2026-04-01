"""
Topic: Tuples & Unpacking

What I learned:
- 元组不可变
- 解包（unpacking）
"""

# 元组
t = (10, 23, 12)

# 解包
x, y = (1, 2)
print(x, y)

# 高级解包
a, b, *rest = (1, 2, 3, 4, 5)
print(rest)