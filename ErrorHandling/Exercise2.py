def safe_divide(a, b):
    try:
        divided = a/b
        return divided
    except ZeroDivisionError:
        return None

print(safe_divide(10, 2))