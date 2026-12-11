list_a = [1, 2, 2, 3, 4, 4, 4, 5]
unique_list = []

for num1 in list_a:
    if num1 not in unique_list:
        unique_list.append(num1)

print(unique_list)