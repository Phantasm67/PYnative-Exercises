set_a = {1, 2, 3}
set_b = {1, 2, 3, 4, 5}

result_a = set_a.issubset(set_b)
result_b = set_b.issuperset(set_a)

print(f'Is set_a a subset of set_b? {result_a}')
print(f'Is set_b a superset of set_a? {result_b}')