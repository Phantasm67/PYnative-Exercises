text = "hello world from python"

new = text.split(' ')
capitalized = []

for each in new:
    capitalized.append(each.capitalize())

sentence = ' '.join(capitalized)

print(sentence)