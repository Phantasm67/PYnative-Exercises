input_string = "Python3"

for each in input_string:
    if each.isdigit():
        contains = True
    else:
        contains = False

print(f'The string "{input_string}" contains digits: {contains}')

