"""
Topic: Dictionaries

What I learned:
- 字典结构（key-value）
- get方法（安全取值）
"""

customer = {
    "name": "John Smith",
    "age": 30,
    "is_verified": True
}

# 安全取值
print(customer.get("birthday", "Jan 1 1980"))


# 电话数字转文字
user_input = input("Phone: ")

dig = {
    "1": "one",
    "2": "two",
    "3": "three",
    "4": "four"
}

output = ""

for ch in user_input:
    output += dig.get(ch, "!") + " "

print(output)