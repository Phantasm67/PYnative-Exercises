numbers = [12, 75, 150, 180, 145, 525, 50]

for each in numbers:
    if each > 500:
        break
    elif each > 150:
        continue
    elif each % 5 == 0:
        print(each)


