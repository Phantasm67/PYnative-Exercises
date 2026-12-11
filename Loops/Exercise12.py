sentence = "Loops are Fun!"
vowels = 0
consonants = 0

for char in sentence.lower():
    if char.isalpha():
        if char in "aioue":
            vowels += 1
        else:
            consonants += 1

print(f"Vowels {vowels}")
print(f"Consonants {consonants}")