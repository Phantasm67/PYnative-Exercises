nums = [45, 2, 89, 12, 7]

largest = nums[0]
smallest = nums[0]

for num in nums:
    if num > largest:
        largest = num
    elif num < smallest:
        smallest = num

print(f'Largest: {largest} Smallest {smallest}')