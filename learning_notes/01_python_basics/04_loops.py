"""
Topic: Loops (while & for)

What I learned:
- while循环（适合不确定次数）
- for循环（遍历）
"""

# while 示例（简单版）
i = 0
while i < 3:
    print(i)
    i += 1


# for循环 + 累加
prices = [10, 20, 30]
total = 0

for price in prices:
    total += price

print(f"Total: {total}")


# 嵌套循环（打印矩阵）
for i in range(3):
    for j in range(1, 4):
        print(j, end=" ")
    print()