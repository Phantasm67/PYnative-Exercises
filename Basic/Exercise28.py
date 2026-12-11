numbers = [12, 7, 34, 21, 5, 10, 8, 3, 19, 2]

even = []
odd = []

for each in numbers:
    if each % 2 == 0:
        even.append(each)
    else:
        odd.append(each)

print(f'Even numbers: {even}')
print(f'Odd numbers: {odd}')
