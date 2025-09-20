# for...else
# Python will execute the else block only if the for loop iterates all items in the iterables without hitting a break statement.
# If Python encounters a break statement, it’ll skip the else block entirely.
# If the iterables has no items, Python executes the else block immediately

def forElseComplete():
    nums = [10, 20, 30, 40, 50]
    for num in nums:
        if(num > 60):
            break
        print(num)
    else:
        print("Loop Completed") # This will print as no break will occur in above for loop

forElseComplete()

def forElseIncomplete():
    nums = [10, 20, 30, 40, 50, 70]
    for num in nums:
        if(num > 60):
            break
        print(num)
    else:
        print("Loop Completed") # This will not print

forElseIncomplete()

# Example
# Same output for both the functions
people = [{'name': 'John', 'age': 25},
        {'name': 'Jane', 'age': 22},
        {'name': 'Peter', 'age': 30},
        {'name': 'Jenifer', 'age': 28}]

def find_person_simple(people, name):
    found = False
    for person in people:
        if person['name'] == name:
            found = True
            break

    if not found:
        print("Person Not Found now Do some action")

name = 'Maria'

find_person_simple(people=people, name=name)

def find_person(people, name):
    for person in people:
        if person['name'] == name:
            break
    else:
        print("Person Not Found now Do some action")

name = 'Maria'

find_person(people=people, name=name)
find_person(people=[], name="maria") # for empty list else block will always run


# ----------while...else--------------
# When the while condition becomes False and the loop runs normally, 
# the else clause will execute. 
# However, if the loop is terminated prematurely by either a break 
# or return statement, the else clause won’t execute at all.

# Try the Python while else statement whenever you need to have a flag in a while loop.

people = [{'name': 'John', 'age': 25},
        {'name': 'Jane', 'age': 22},
        {'name': 'Peter', 'age': 30},
        {'name': 'Jenifer', 'age': 28}]

def find_person_while(people, name):
    total_people = len(people)
    index = 0
    while index < total_people:
        if people[index]['name'] == name:
            return True
        index += 1
    else:
        print("Cannot Found Person")
    return False

print(find_person_while(people=people, name="maria")) # False