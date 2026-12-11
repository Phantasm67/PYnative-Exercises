count = 0
sentence = 'Learning Python is fun!'

for letter in sentence:
    if letter in 'aeiou':
        count += 1
print(f'Number of vowels: {count}')