capitals = {"France": "Paris", "Japan": "Tokyo", "Brazil": "Brasilia"}

try:
    key = input('Enter country name: ')
    print(f'The capital of {key} is {capitals[key]}')
except KeyError:
    print(f"Error: '{key}' was not found in the dictionary.")
