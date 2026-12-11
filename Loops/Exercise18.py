n = 6
Bool = True

while Bool:
    print(int(n), end =', ')
    if n == 1:
        Bool = False
        continue
    elif n % 2 == 0:
        n /= 2
    elif n % 2 != 0:
        n = n * 3 + 1

