def exponent(base, exp):
    num = 1
    for each in range(exp):
        num *= base
    return str(base) + ' raised to the power of ' + str(exp) + ': ' + str(num)


print(exponent(2, 5))