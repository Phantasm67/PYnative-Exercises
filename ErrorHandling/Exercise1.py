user_input = input('Enter a number: ')

try:
    value = int(user_input)
except ValueError:
    print('Error: That was not a valid integer. Please enter a number.')
else:
    print(f'Value entered is: {value}')