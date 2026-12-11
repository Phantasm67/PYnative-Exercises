def safe_sqrt(value):
    try:
        converted = float(value)
        sqrt = converted ** 0.5
    except ValueError:
        return f"Error: '{value}' is not a valid number."
    else:
        return f"Success: the squart root of {converted} is {sqrt}"

print(safe_sqrt("abc"))


