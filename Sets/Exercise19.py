s = {100, 200, 300}
print(f'Popped: {s.pop()}')

s = set()
try:
    s.pop()
except KeyError as e:
    print("Error:", e)