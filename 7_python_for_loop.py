# Python does not have the traditional pre-increment (e.g., ++x) or post-increment (e.g., x++)

print("Simple for loop")
for index in range(5):
    print(index) # 0, 1, 2, 3, 4

print("For loop with start and end index")
for index in range(10, 15):
    print(index)  # 10, 11 , 12, 13, 14

print("For loop with start, end index and step to increment")
for index in range(10, 15, 2):
    print(index) # 10, 12, 14

# while loop
counter = 0

while counter < 10:
    print("Counter is: ", counter) # 0, 2, 4, 6, 8
    counter += 2 # there is no counter++ in python

# break --> can work in both for and while loop
for index in range(10):
    if(index > 5):
        break
    print(index) # print 0, 1, 2, 3, 4, 5 --> Will break after that

# pass statement with for loop --> for more explaination look at python_if.py
for index in range(5):
    pass
