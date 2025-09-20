# For large applications we need to group our modules into packages
# packages is nothing but just some folders which contains your modules
# To instruct Python to treat a folder containing files as a package, we need to create a __init__.py file in the folder.
# But from python 3.3 Python treat a folder as a package without the __init__.py

# Importing packages --> import package.module

# To use any object from a package inside a module
# package.module.function

# By convention, when we import a package, Python will execute the __init__.py in that package.
# Therefore, you can place the code in the __init__.py file to initialize package-level data.

print("Initialising Utils package....")

# To directly import objects from this package we need to import them in __init__.py file
# so to directly import subtract from math module, we need to import it in here

# Note: . in .math_utils, its relative import
# with this . we will get error when we directly import subtract from utils package
# Not: But we cant run the __init__.py now, as we will get module not found error
# Bcoz when we run it directly it will see that math_utils is not part of any directory(package)
from .math_utils import subtract

from .board_utils.board import *

# we can also define objects here, and they can also be imported in other packages
MY_PI_VALUE = 3.14

# now if we import utils as
# from utils import * -- then we will have access to these objects
__all__ = [
    'get_board',
    'set_board'
]