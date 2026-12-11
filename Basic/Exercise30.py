text = "apple banana apple cherry banana apple"
dictionary = {}
new_list = text.split(' ')

for each in new_list:
    if each in dictionary:
        dictionary[each] = dictionary[each] + 1
    if each not in dictionary:
        dictionary[each] = 1

print(dictionary)