# Using *args as the variadic parameter for defining variadic function
# This is same as the tuple unpacking
# except *args is not a list, its a tuple
# args can be another name such as *other or any other name as well
# However convention is to use *args
def add1(a, b, *args):
    print(type(args)) # <class 'tuple'> -- IMPORTANT
    total = a + b
    for val in args:
        total += val
    return total

print(add1(1, 2, 3, 4)) # 10


# If you use the *args argument, you cannot add more positional arguments.
# However, you can use keyword arguments.

def add(x, y, *args, z):
    print(args)
    return x + y + sum(args) + z


# add(10, 20, 30, 40, 50) # add() missing 1 required keyword-only argument: 'z'

# To fix it add keyword argument z
print(add(10, 20, 30, 40, z=50)) # 150

# Unpacking Arguments
def subtract(a, b):
    return a - b

nums_1 = (20, 10)
nums_2 = [100, 50]

print(subtract(*nums_1)) # 10
print(subtract(*nums_2)) # 50
