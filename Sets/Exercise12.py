base = {1, 2}
from_list = [3, 4]
from_tuple = (5, 6)
from_set = {7, 8}

base.update(from_list, from_set, from_tuple)

print(f'Updated set: {base}')