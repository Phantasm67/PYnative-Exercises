list1 = [10, 20, 25, 30, 35]
list2 = [40, 45, 60, 75, 90]


def merge_list(listn1, listn2):
    list3 = []

    for each in list1:
        if each % 2 != 0:
            list3.append(each)

    for num in list2:
        if num % 2 == 0:
            list3.append(num)
    return list3

print(merge_list(list1, list2))