nums = [2, 10, 4, 45, 1, 29]
iterator = filter(lambda value: value >= 10, nums)

print(list(iterator)) # [10, 45, 29]