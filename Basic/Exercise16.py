number = 125

reverse = str(number)[::-1]

if number == int(reverse):
    print(f'Number {number} is a palindrome number')
else:
    print(f'Number {number} is not a palindrome number')