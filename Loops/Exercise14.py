number = -76542
revnum = 0
negative = number < 0
number = abs(number)

while number != 0:
    revnum = revnum * 10 + number % 10
    number //= 10

if negative:
    revnum = -revnum

print(revnum)