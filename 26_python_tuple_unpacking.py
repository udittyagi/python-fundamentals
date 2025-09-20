# IMPORTANT  --- Python defines a tuple using commas (,), not parentheses ()
number = 1, 2
print(type(number)) # <class 'tuple'>

number = (3, 4)
print(type(number)) # <class 'tuple'>

number = tuple([1, 2])
print(type(number)) # <class 'tuple'>

# tuple with one variable
number = (1, )
print(type(number)) # <class 'tuple'>

# tuple unpacking
a, b = 10, 20
print(a) # 10
print(b) # 20

# numbers of variable on left side should be equal to the values in tuple
# a, b = 10, 20, 30, 40 # This will throw error

a, b, *other = (10, 20, 30, 40)
print(a) # 10
print(b) # 20
print(other) # [30, 40]
print(type(other)) # <class 'list'> --> Look at this (IMPORTANT)

# Swapping the value
x = 10
y = 20

x, y = y, x
print(x) # 20
print(y) # 10

# Using * on right hand side
odd = (1, 3, 5, 7, 9)
even = (2, 4, 6, 8, 10)

numbers = (*odd, *even)
print(numbers) # (1, 3, 5, 7, 9, 2, 4, 6, 8, 10)