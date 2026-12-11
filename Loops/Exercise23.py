rows = 5
for row in range(1, rows + 1):
    for each in range(row):
        print(chr(64+row),end=' ')
    print('')