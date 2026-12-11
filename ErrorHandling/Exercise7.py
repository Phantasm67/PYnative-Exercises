def parse_and_divide(value, divisor):
    try:
        floater = float(value)
        divided = floater/divisor
        return divided
    except ValueError:
        return f"Error: '{value}' cannot be converted to a number."

    except ZeroDivisionError:
        return f"Error: Cannot divide by zero."

print(parse_and_divide('10',2))