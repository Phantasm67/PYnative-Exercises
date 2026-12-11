def add_values(a, b):
    try:
        total = a + b
        return total
    except TypeError:
        return f'Error: incompatible types for addition.'

print(add_values('10', 20))