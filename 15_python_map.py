# map function is same as javascript map
# map function returns an iterator
# map function can take any iterable, not just list or tuple

nums = [2, 3, 8, 9]

iterator = map(lambda value: value * 2, nums)
print(list(iterator))

carts = [['SmartPhone', 400],
['Tablet', 450],
['Laptop', 700]]

TAX_VAL = 0.1
iterator = map(lambda item: [item[0], item[1], item[1] * TAX_VAL], carts)
print(list(iterator))
