word = 'pynative'
listed = list(word)
print(f'Original String is {word}')
print('Printing only even index chars')

for letter in listed:
    if listed.index(letter) % 2 == 0:
        print(letter)