number = 75869
largest = 0
smallest = 9


while number > 0:
    digit = number % 10
    if digit > largest:
        largest = digit
    if digit < smallest:
        smallest = digit
    number = number // 10

print(f"Largest digit: {largest}")
print(f"Smallest digit: {smallest}")