number = 121
print(f'Original number: {number}')

temp = number
num = len(str(number))
newnum = ''

for each in range(num):
    digit = temp % 10
    temp = temp // 10
    newnum += str(digit)

if int(newnum) == number:
    print('Yes. The Given number is a palindrome number')
else:
    print('Given number is not a palindrome number')
