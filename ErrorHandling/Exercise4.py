items = ["apple", "banana", "cherry"]

user = int(input('Enter index number: '))

try:
    print(items[user])
except IndexError:
    number = len(items)
    print(f'Error: Index {user} is out of range. The list has {number} items (valid indices: {number - number} to {number - 1}).')
except TypeError:
    print('Error: Please enter a valid integer index')