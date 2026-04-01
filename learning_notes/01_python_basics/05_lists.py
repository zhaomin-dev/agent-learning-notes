"""
Topic: Lists

What I learned:
- 列表基本操作（增删改查）
- 遍历列表
"""

numbers = [45, 90, -1, 58, 75, 5, 9, 8, 700]

# 找最大值
max_value = numbers[0]

for num in numbers:
    if num > max_value:
        max_value = num

print(f"Max value: {max_value}")


# 去重练习
numbers = [2, 2, 4, 6, 3, 4, 6, 1]
uniques = []

for number in numbers:
    if number not in uniques:
        uniques.append(number)

print(uniques)