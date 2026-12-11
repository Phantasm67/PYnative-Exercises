num = 8208
stored = num
numstring = str(num)
total = 0

while num != 0:
    total = total + (num % 10) ** len(numstring)
    num = num // 10

print('Calculated')
if total == stored:
    print('Yes')
elif total != stored:
    print('No')