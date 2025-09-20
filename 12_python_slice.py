# slice[start: end: step] --> [start, end)
colors = ['red', 'orange', 'yellow', 'green', 'blue', 'indigo', 'violet']
sliced_colors = colors[2:4] #['yellow', 'green']
print(sliced_colors)

step_sliced_colors = colors[1:6:2]
print(step_sliced_colors) # ['orange', 'green', 'indigo']

start_slice_colors = colors[4:]
print(start_slice_colors) #['blue', 'indigo', 'violet'] --> from index 4 till end

end_slice_colors = colors[:3]
print(end_slice_colors) # ['red', 'orange', 'yellow'] --> from index 0 to index 3(excluded)

#copy
new_colors = colors
print(new_colors == colors) # True

copy_colors = colors[:] # creates a shallow copy of colors
print(copy_colors == colors) # True --> bcoz == check content not reference equality

print(new_colors is colors) # True
print(copy_colors is colors) # False --> is operator checks for reference

# retrieving n last elements (last 3 elements)
print(colors[-3:]) #['blue', 'indigo', 'violet']

# reversing a list --> If we provide the -ve step then we get the reverse list
reverse_colors = colors[::-1]
print(reverse_colors) # ['violet', 'indigo', 'blue', 'green', 'yellow', 'orange', 'red']


# Substituting a part of list
colors[0:2] = ["black", "white"] # we are substituting sublist from 0 to 2 with this given list
print(colors) #['black', 'white', 'yellow', 'green', 'blue', 'indigo', 'violet']

# Partially replacing and resizing list
colors = ['red', 'orange', 'yellow', 'green', 'blue', 'indigo', 'violet']
colors[0:2] = ["black", "white", "grey"]
print(colors)

# deleting elements
colors = ['red', 'orange', 'yellow', 'green', 'blue', 'indigo', 'violet']
del colors[0:2]
print(colors) # ['yellow', 'green', 'blue', 'indigo', 'violet']