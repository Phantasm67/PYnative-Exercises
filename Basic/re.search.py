sentence = 'The cat sat on the cat.'

def search(word, text):
    start = text.find(word)
    stop = len(word) + start
    if start == -1:
        return None
    else:
        return f'span=({start},{stop}), match="{word}"'