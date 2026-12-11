number1 = input('Enter one number: ')
number2 = input('Enter a second number: ')

if int(number1) + int(number2) <= 1000:
    print(f'{number1} * {number2} = {int(number1)*int(number2)}')
else:
    print(f'{number1} + {number2} = {int(number1)+int(number2)}')