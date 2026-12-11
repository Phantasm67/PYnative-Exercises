numbers_x = [10, 20, 30, 40, 10]
numbers_y = [75, 65, 35, 75, 30]

def list_comparison(chosen):
    print("Given list: ", chosen)
    if chosen[0] == chosen[-1]:
        return True
    else:
        return False

print("result is", list_comparison(numbers_x))
print("result is", list_comparison(numbers_y))