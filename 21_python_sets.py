# Elements in a set are unordered
# Elements in a set are unique. A set doesn’t allow duplicate elements.
# Elements in a set cannot be changed. For example, they can be numbers, strings, and tuples, but cannot be lists or dictionaries.
# Set store elements in arbitrary order --> so no ordering is preserved in sets 

num_set = {1, 2, 3, 5, 5}
print(num_set) # {1, 2, 3, 5} --> no duplicated 5

# empty set
# empty_set = {} --> this is not empty set--> this is empty dict
empty_set = set()
print(empty_set)

if not empty_set:
    print("Empty set is a falsy value")

# we can give any iterable to set()
msg_set = set(["hello", "world", "hello", "India"])
print(msg_set) #{'world', 'hello', 'India'}

str_set = set("Hello_world")
print(str_set) # {'_', 'o', 'e', 'l', 'd', 'w', 'r', 'H'} --> No duplicate char

# size of set
print(len(str_set)) # 8

# check if an element is there or not
print('w' in str_set) # True
print('a' in str_set) # False
print('a' not in str_set) # True

# Adding elements to set
num_set = {1, 2, 3, 4}
num_set.add(5)
print(num_set) # {1, 2, 3, 4, 5}

# Removing an element from set
num_set.remove(1)
print(num_set) # {2, 3, 4, 5}

# If we remove non-existing value from set, we will get error
# num_set.remove(10)

# Combine remove() with 'in' operator
if 10 in num_set:
    num_set.remove(10)
else:
    print("Element not present")

# set have discard method as well which will not throw error
num_set.discard(10) # no error
num_set.discard(2)
print(num_set) # {3, 4, 5}

# Returning an element from set 
# We use pop, but it will return and remove any random value from set
# Below pop is returning values in order, but its not always true with all python implementation
num_set = {2, 4, 8, 1, 5}
pop_val = num_set.pop()
print(pop_val) # 1
print(num_set.pop()) # 2
print(num_set.pop()) # 4

# Clearing set
num_set.clear()
print(num_set) # set()

#Frozen set
# frozenset return new immutable set
num_set = {2, 4, 8, 1, 5}
num_set = frozenset(num_set)
print(num_set) # frozenset({1, 2, 4, 5, 8})

# num_set.add(3) # AttributeError: 'frozenset' object has no attribute 'add'

# Looping
num_set = {2, 4, 8, 1, 5}
for item in num_set:
    print(item) # 1, 2, 4, 5, 8

for index, item in enumerate(num_set):
    print(index, item) # 0 1, 1 2, 2 4, 3 5, 4 8

# enumerate starts with 0 index, but we can also start with other index
for index, item in enumerate(num_set, 1):
    print(index, item) # 1 1, 2 2, 3 4, 4 5, 5 8