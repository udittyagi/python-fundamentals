from functools import reduce
# reduce function is not the builtin function 
# reduce is present in functool module


nums = [100, 200, 300, 400, 500]
val = reduce(lambda acc, curr: acc + curr, nums) # 1500
print(val)

# we can provide the initial value to accumulator
# if no initial value is provided, the first element of the iterable is used as the initial accumulator, 
# and the function is applied starting with the first two elements
val = reduce(lambda acc, curr: acc + curr, nums, 10)
print(val) #1510

# accessing index in reducer function
def combine_with_index(accumulator, item_with_index):
    index, value = item_with_index
    return f"{accumulator}Item {index}: {value}\n"

val = reduce(combine_with_index, enumerate(nums), "")
print(val)