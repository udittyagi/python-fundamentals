# In Python, there’re two main kinds of errors: syntax errors and exceptions.

# Even though when your code has valid syntax, it may cause an error during execution.
# 1. Reading a file that doesn’t exist.
# 2. Connecting to a remote server that is offline.
# 3. Bad user inputs.

def division(a, b): 
    try:
        a / b
    except:
        print("Error Occured")
    finally:
        print("Cleanup Code...")

# division(5, 0)

# Specific type error handling
def get_change_in_percent():
    try:
        # get input net sales
        print('Enter the net sales for')

        previous = float(input('- Prior period:'))
        current = float(input('- Current period:'))

        # calculate the change in percentage
        change = (current - previous) * 100 / previous
        print("Change in percentage: ", change)
    except ValueError as err1: # this error occur when we enter some string which cannot be converted to float
        print("Value Error Occured: ", err1)
    except ZeroDivisionError as err2:
        print("Zero Division Error: ", err2)
    except Exception as error:
        # It’s a good practice to catch other general errors by placing 
        # the catch Exception block at the end of the list
        print(error)
    finally:
        # Will Always run whether or not exception occurs
        print("Cleanup Code...")

# get_change_in_percent()


# -------- try...except....else--------
# The try...except...else statement works as follows:
# If an exception occurs in the try clause, Python skips the rest of the statements in the try clause and the except statement execute.
# In case no exception occurs in the try clause, the else clause will execute.
# When you include the finally clause, the else clause executes after the try clause and before the finally clause.

# Think else as --> else of except

def division2(a, b): 
    try:
        print("Try")
        a / b
    except:
        print("Except")
    else:
        print("Else")
    finally:
        print("Finally")


division2(5, 0) # Try, Except, Finally
division2(10, 5) # Try, Else, Finally