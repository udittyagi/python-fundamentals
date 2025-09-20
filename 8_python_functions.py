def greeting1(name, message):
    return f'{message}, {name}'

print(greeting1("Udit", "Hello"))
# print(greeting1("Udit")) --> This will give error --> missing 1 required positional argument

# Default values of parameters
def greeting2(name, message = "Hii"):
    return f'{message}, {name}'

print(greeting2("Udit"))

# This function will give error bcoz non default parameters should come before default parameters
# def greeting3(name = "Udit", message):
#     return f'{message}, {name}'


# Now how can I pass value only to message
def greeting4(name = "Udit", message = "Hii"):
    return f'{message}, {name}'

print(greeting4(message="Hello")) # Hello, Udit


# keyword arguments
# Sometime the list of arguments is very large, so sending positional arguments is not a good choice as
# it might create confusion, so python have keywords arguments
# it is possible to leave a trailing comma afte the last argument
# When you use the keyword arguments, its their names that matter, not their positions.
# Note that you can call a function by mixing positional and keyword arguments.
def get_net_price(price, discount):
    return price * (1-discount)

net_price = get_net_price(
    discount=0.1,
    price=100,
)

# formatting net_price upto 2 decimal precision
print(f'{net_price: .2f}') # 90.00

# Once you use a keyword argument, you need to use keyword arguments for the remaining parameters.

def get_net_price2(price, tax_rate=0.07, discount=0.05):
    discounted_price = price * (1 - discount)  
    net_price = discounted_price * (1 + tax_rate)  
    return net_price

# This will throw error
# net_price = get_net_price2(
#     100, 
#     tax_rate=0.08, 
#     0.06
# )

net_price = get_net_price2(
    100, 
    tax_rate=0.08, 
    discount=0.06
)

print(f'{net_price: .2f}')


# recursive function
def sum(n):
    if n <= 0:
        return 0
    return n + sum(n - 1)

print(sum(100))

# lambda function 
get_message = lambda: "Hello World" # From JS point --> () => "Hello World"
print(get_message())

sum = lambda x, y : x + y # From JS point --> (x, y) => x + y
print(sum(4, 5))

# functions can be passed down as arguments
def get_full_name(first_name, last_name, formatter):
    return formatter(first_name, last_name)

def first_last(first_name, last_name):
    return f'{first_name} {last_name}'

def last_first(first_name, last_name):
    return f'{last_name} {first_name}'

print(
    get_full_name(
        'Udit',
        'Tyagi',
        first_last
    )
)

print(
    get_full_name(
        'Udit',
        'Tyagi',
        last_first
    )
)

# calling above method using lambda
print(
    get_full_name(
        'Udit',
        'Tyagi',
        lambda first_name, last_name: f'{first_name} {last_name}'
    )
)


# IMPORTANT
callables = []
for i in (1, 2, 3):
    callables.append(lambda: i)

for f in callables:
    print(f()) # it will print 3, 3, 3 --> but expected was 1, 2, 3

callables = []
for i in (1, 2, 3):
    callables.append(lambda a = i: a)

for f in callables:
    print(f()) # it will print 1, 2, 3 as expected



# DocString to document functions
def add(a, b):
    """ Add two arguments
    Arguments:
        a: an integer
        b: an integer
    Returns:
        The sum of the two arguments
    """
    return a + b

help(add) # this will print the doc string of add function