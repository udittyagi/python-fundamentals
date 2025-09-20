# 1. In Python, a function can have a parameter preceded by two stars (**). For example: **kwargs
# 2. When a function has the **kwargs parameter, it can accept a variable number of keyword arguments as a dictionary.
# 3. Inside the function, we can use the kwargs argument as a dictionary.

def connect(**kwargs):
    print(type(kwargs))
    print(kwargs)

connect() # Print1 -- <class 'dict'>,  Print 2 -- {}
connect(server='localhost', port=3306, user='root', password='Py1hon!Xt') # {'server': 'localhost', 'port': 3306, 'user': 'root', 'password': 'Py1hon!Xt'}


#If you want to pass a dictionary to the function, you need to add two stars (**) to the argument like this:
config = {'server': 'localhost',
        'port': 3306,
        'user': 'root',
        'password': 'Py1thon!Xt12'}

connect(**config)

# -------- Using both *args and **kwargs arguments  ------------------
# Always place the **kwargs parameter at the end of the parameter list, or you’ll get an error.
def fn(*args, **kwargs):
    print(args)
    print(kwargs)

fn(1, 2, x=10, y=20) # (1, 2) --- {'x': 10, 'y': 20}
fn(x=10, y=20) # () ---- {'x': 10, 'y': 20}
fn(1, 2) # (1, 2) --- {}