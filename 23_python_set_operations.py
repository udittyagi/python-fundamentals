# -------------Union operation---------------

# union method
print("-------UNION--------")

s1 = {"green", "orange", "yellow"}
s2 = {"blue", "red", "yellow"}
s3 = {"white", "black", "green"}

s4 = s1.union(s2, s2, s3)
print(s4) # {'black', 'green', 'white', 'orange', 'red', 'yellow', 'blue'}

# | operator
s4 = s1 | s2 | s3
print(s4) # {'orange', 'blue', 'yellow', 'white', 'black', 'green', 'red'}

# difference between union and '|'
s5 = ["mahroon", "pink", "yellow"]
s4 = s1.union(s1, s2, s3, s5) #. It can take any iterables like strings, lists, and dictionaries.
print(s4) # {'blue', 'yellow', 'green', 'black', 'orange', 'mahroon', 'pink', 'red', 'white'}

# | operator can only take set
# s4 = s1 | s2 | s3 | s5
# print(s4) # TypeError: unsupported operand type(s) for |: 'set' and 'list'


# ---------Intersection----------
print("-------INTERSECTION--------")

s1 = {"green", "orange", "yellow", "red"}
s2 = {"blue", "red", "yellow"}
s3 = ["yellow", "black", "white"]

s4 = s1.intersection(s2, s3) # It can take any iterables like strings, lists, and dictionaries.
print(s4) # {'yellow'}

s4 = s1 & s2 # It accespts only sets as the operands
print(s4) # {'yellow', 'red}


#-----------Difference-----------
# The difference between the two sets results in a new set 
# that has elements from the first set which aren’t present in the second set.
print("-------DIFFERENCE--------")

s1 = {"green", "orange", "yellow", "black"}
s2 = {"blue", "white", "yellow"}
s3 = ["mehroon", "pink", "blue", "green"]


s4 = s1.difference(s2, s3) # It can take any iterables like strings, lists, and dictionaries.
print(s4) # {'black', 'orange'}

s4 = s1 - s2 # It accespts only sets as the operands
print(s4) # {'orange', 'green', 'black'}

# ---------Symmetric Difference------------
# The symmetric difference between two sets is a set of elements 
# that are in either set, but not in their intersection.
print("-------SYMMETRIC_DIFFERENCE--------")
s1 = {"green", "orange", "yellow", "black"}
s2 = {"blue", "white", "yellow"}
s3 = s1.symmetric_difference(s2) # It can take any iterables like strings, lists, and dictionaries.
print(s3) # {'blue', 'green', 'black', 'orange', 'white'} --> Yellow is removed

s3 = s1 ^ s2 # It accespts only sets as the operands
print(s3) # {'white', 'orange', 'black', 'green', 'blue'}


# ---------subset----------
print("-----SUBSETS--------")
numbers = {1, 2, 3, 4, 5}
scores = {1, 2, 3}

print(scores.issubset(numbers)) # True
print(scores <= numbers) # True
print(scores < numbers) # True

numbers = {1, 2, 3, 4, 5}
scores = {1, 2, 3, 4, 5}

print(scores.issubset(numbers)) # True
print(scores <= numbers) # True --> <= checks whether score is a subset of number or not
print(scores < numbers) # IMPORTANT False --> < check whether scores is a proper subset of number or not

numbers = {1, 2, 3, 4, 5}
scores = {1, 2, 3, 6}

print(scores.issubset(numbers)) # False
print(scores <= numbers) # False

# ---------superset----------
print("-----SUPERSETS--------")

numbers = {1, 2, 3, 4, 5}
scores = {1, 2, 3}

print(numbers.issuperset(scores)) # True
print(numbers >= scores) # True
print(numbers > scores) # True

# ---------disjointSets----------
print("-----DISJOINT_SETS--------")

numbers = {4, 5, 6}
scores = {1, 2, 3}

print(numbers.isdisjoint(scores)) # True

