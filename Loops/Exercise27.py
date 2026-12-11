original = [1, 2, 3, 4]
total = 0
new = []

for number in original:
    total += number
    new.append(total)

print(f'Cumulative Sum: {new}')