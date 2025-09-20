# A tuple is an immutable list
colors = ('red', 'green', 'blue')
print(colors)

#accessing element
print(colors[1]) # green

# colors[0] = 'maroon'  --> This will throw error

# tuple with 1 element --> we have to add 1 trailing comma
colors = ('green')
print(type(colors)) # <class 'str'>

colors = ('green', )
print(type(colors)) # <class 'tuple'>

# loop
nums = (2, 4, 6, 8)
for item in nums:
    print(item) #2, 4, 6, 8

