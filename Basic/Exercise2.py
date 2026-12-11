numbers = 10
previous = 0
for number in range(numbers):
    print(f'Current Number {number} Previous Number {previous} Sum: {number + previous}')
    previous = number