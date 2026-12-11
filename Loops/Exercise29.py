list_a = [1, 2, 3, 4, 5]
list_b = [4, 5, 6, 7, 8]
list_c = []
index = 0

for num1 in list_a:
    for num2 in list_b:
        if num1 == num2:
            list_c.append(num1)

print(f"Common elements: {list_c}")
