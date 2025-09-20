def func1():
    print("This is func 1")

def func2():
    print("This is func 2")

func1()
# __name__
# It tells you whether the script is run directly of via import
# so if we run python pricing.py then we will get __name__ as "__main__"
# If we are running the script thorugh import then we get module name
# for it check running this file and then running product1.py file

# Python assign the '__main__' to the __name__ variable when you run the script directly 
# and the module name if you import the script as a module.
print("__name__ : ", __name__)