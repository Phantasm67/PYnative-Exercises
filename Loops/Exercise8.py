list1 = [10, 20, 10, 30, 10, 40, 50]
target = 10

appearances = 0

for each in list1:
    if each == target:
        appearances += 1

print(f"{target} appears {appearances} times")