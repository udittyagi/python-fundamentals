# module name is same as the file name without ".py", in this case "main" is module of this file
# import using import <module_name>
# It will import everything from <module_name> 
# To access anything from this package we will use <module_name>.<name>

import string_utils
from math_utils import add as my_add, subtract

print(string_utils.capitalize("udit"))
print(my_add(2, 3))
print(subtract(10, 5))
