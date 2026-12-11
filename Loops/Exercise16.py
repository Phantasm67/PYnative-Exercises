number = 1212
revnum = 0
newnum = abs(number)

while newnum != 0:
    revnum = revnum * 10 + newnum % 10
    newnum = newnum // 10

if number < 0:
    revnum = -revnum

if revnum == number:
    print('Yes')
else:
    print('No')