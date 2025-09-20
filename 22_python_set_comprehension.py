# Create a new set based on an existing one.
# {expression for element in set if condition}

tags = {'Django', 'Pandas', 'Numpy'}

lowercase_tags = set()
for tag in tags:
    lowercase_tags.add(tag.lower())

print(lowercase_tags) #{'pandas', 'numpy', 'django'}

# Another way is to use map
uppercase_tags = set(map(lambda tag: tag.upper(), tags))
print(uppercase_tags) # {'DJANGO', 'PANDAS', 'NUMPY'}

# using comprehension
lowercase_tags = { tag.lower() for tag in tags } 
print(lowercase_tags) # {'django', 'numpy', 'pandas'}

nums_set = {10, 20, 30, 100, 200, 300}
three_digit_num = { num for num in nums_set if num >= 100 }
print(three_digit_num) # {200, 100, 300}