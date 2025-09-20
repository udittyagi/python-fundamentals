# We can double the given list either using simple for loop
# or using map, but there is one more concise way i.e. list comprehension

# --> [output_expression for element in list]
# --> [output_expression for element in list if condition]

nums = [2, 3, 5, 9]

double_nums = [ num * 2 for num in nums]
print(double_nums) #[4, 6, 10, 18]

# filtering can also be done
# extract mountains with height > 8600
mountains = [
    ['Makalu', 8485],
    ['Lhotse', 8516],
    ['Kanchendzonga', 8586],
    ['K2', 8611],
    ['Everest', 8848]
]

big_mountains = [item for item in mountains if item[1] > 8600]
print(big_mountains) # [['K2', 8611], ['Everest', 8848]]


# Python list comprehensions allow you to create a new list from an existing one.
# Use list comprehensions instead of map() or filter() to make your code more concise and readable.