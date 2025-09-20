from functools import partial

def multiply(a, b):
    print(a, b)
    return a * b

# Here double is fixing some arguments of multiply and providing other on runtime
# The double function freezes the second argument of the multiply function, 
# which results in a new function with a simpler signature.
# In Python, the double function is called a partial function.

def double(a):
    return multiply(a, 2)

print(double(3)) # 6

# Partial function from functools
double_new = partial(multiply, 2) # argument 2 will be assigned to a
print(double_new(4)) # 8 --> argument 4 will be assigned to b

# We can assign the keyword arguments as
# IMPORTANT
# If you bind the first parameters positionally, the remaining ones can still be positional.
# If you bind parameters by keyword, Python may force the rest to be passed by keyword too
double_other = partial(multiply, a = 2)
print(double_other(b = 5))

double_other = partial(multiply, b = 2)
print(double_other(6))

# functools.partial lets you pre-fill some arguments of a function and return a new function.