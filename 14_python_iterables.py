# An iterable is an object that includes zero, one, or many elements
# An iterable has the ability to return its elements one at a time.
# Because of this feature, you can use a for loop to iterate over an iterable.

# range function is an iterable
for index in range(5):
    print(index)

# string is an iterable
msg = "Hello"
for char in msg:
    print(char)

# list is an iterable
nums = [5, 4, 3, 6]
for item in nums:
    print(item)

# tuple is an iterable
colors = ('green', 'blue', 'yellow')
for color in colors:
    print(color)

# to iterate through the iterables an iterator is used
# we can obtain iterator to an iterable using iter()
# and to obtain a value from an iterator we use next()
# next will throgh error when there are no members left to iterate

nums = [1, 2, 3, 4]
iterator = iter(nums)
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
# print(next(iterator)) --> This will throw exception as we have exhausted the iterator

# if iterator is exhausted and we give a default value then exception is not thrown but the default value is returned
print(next(iterator, -1)) 
