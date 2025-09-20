colors = ["red", "green", "blue"]
red, green, blue = colors
print(red, green, blue)

# It will give error, bcoz in unpacking we need same number of variables as the length of list
# red, green = colors

# If we only wants to unpack some items, we can put rest elements into some *<VAR_NAME> variable
colors = ['red', 'orange', 'yellow', 'green', 'blue', 'indigo', 'violet']
red, green, *other = colors
print(red, green) # red, green
print(other) # ['yellow', 'green', 'blue', 'indigo', 'violet'] --> other is a list containing remaining elements

# * on the right hand side
odd = [1, 3, 5, 7, 9]
even = [2, 4, 6, 8, 10]
number = [*odd, *even]
print(number) # [1, 3, 5, 7, 9, 2, 4, 6, 8, 10]
