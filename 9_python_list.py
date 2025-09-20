colors = []

#Empty Lists are falsy
if not colors:
    print("Empty List are falsy")

colors = ["red", "green", "blue"]
print(colors)

# check value is present in list or not
print("green" in colors) # True
print("salmon" in colors) # False

# list of list
coordinates = [[0, 0], [98, 30], [40, 50]]
print(coordinates[1])
# Modifying list
coordinates[1][0] = 10
print(coordinates)

# append --> add element to the end of list
numbers = [1, 2, 3, 4]
numbers.append(6)
print(numbers) # 1, 2, 3, 4, 6

# insert --> add element at a given position
numbers.insert(4, 5)
print(numbers) # 1, 2, 3, 4, 5, 6

# pop --> Remove element from end
pop_num = numbers.pop()
print(pop_num) # 6
print(numbers) # 1, 2, 3, 4, 5

# del operator --> remove element at a given index
del numbers[1] # removes the 2nd element
print(numbers) # 1, 3, 4, 5

#remove --> removes the given value (first match only)
numbers.remove(3)
print(numbers) # 1, 4, 5

# loop
for item in numbers:
    print(item) # 1, 4, 5

print(type(numbers)) # <class 'list'>

# loop with index
for index, item in enumerate(numbers):
    print((index, item)) # (0, 1), (1, 4), (2, 5)

# index in a list
nums = [5, 4, 6, 7]
print(nums.index(4)) # 1

# print (nums.index(2)) --> this will give error --> 2 is not in the list

# better approach is to combine "in" operator with index method
if(2 in nums):
    print(nums.index(2))
else:
    print('2 is not in the list')