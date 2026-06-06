def main():
    my_name = "Udit"
    # f  prefixed with string, makes that string formatted string --> f-string
    print(f"My Name is, {my_name}")

    # Good Morning are 2 separate string literals, so when placed together they are concatenated
    message = 'Good ' 'Morning'
    print(message)

    # string concatenation (+)
    first_name = "Udit"
    last_name = "Tyagi"

    print(first_name +  ' ' + last_name)

    multiline_str = '''I am
    a multiline
    string'''
    
    print(multiline_str)

def printStringElement():
    my_string = 'My name is udit tyagi'
    print("Printing string using char")
    for char in my_string:
        print(char)
    
    print("Printing string using index")
    for i in range(0, len(my_string)):
        print(my_string[i])

def slicingString():
    my_string = 'Python'
    print(my_string)
    sliced_string = my_string[0:2]
    print(sliced_string)
    print(my_string)

def immutableString():
    my_string = 'Python'
    #strings are immutable, so below line will give error
    # my_string[0] = 'J'
    print(my_string)

    # If we want to modify then we can do
    my_string = 'J' + my_string[1:]
    print(my_string)

# main()
# printStringElement()
# slicingString()
# immutableString()