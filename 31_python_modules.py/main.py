# If we directly want to import using module inside a package
# use <package>.<module>

from utils.string_utils import capitalize
import utils.math_utils

print(capitalize("udit"))

print(utils.math_utils.add(3, 2))

# directly importing objects from utils, which are defined in utils __init__.py file
from utils import subtract, MY_PI_VALUE

print(subtract(20, 10))
print(MY_PI_VALUE)

# In this chat utils we are importing from parent package -- general module
from utils.chat_utils.chat import chat_utils
chat_utils()

# this will import only things defined in __all__ in utils __init__.py file
from utils import *
get_board()

# This will print all the accessible objects available in this file eiter from python or imports
print(dir())
