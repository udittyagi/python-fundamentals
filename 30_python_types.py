# Function annotations are used to give type hints in python
# we use mypy to do type checking
# pip3 install mypy
# def func(arg: arg_type, optarg: arg_type = default) -> return_type:

import math
def circumference(radius: float) -> float:
    return 2 * math.pi * radius

radius: float = 5
print(circumference(radius))

# Get all functions annotations
print(circumference.__annotations__) # {'radius': <class 'float'>, 'return': <class 'float'>}
print(__annotations__) # {'radius': <class 'float'>}

# Composite type
names: list = ["Udit", "Harsh", "Benny"]
version: tuple = (1, 2, 9)
options: dict = { "centered": False, "capitalize": True }

# The above composite type does not tell the full story
# what is the type of names[0], version[1] or options['capitalize']
# Instead we should use types defined in typing modules, this helps in
# defining type of each elements in composite types
from typing import List, Tuple, Dict
names_2: List[str] = ["Udit", "Harsh", "Benny"]
version_2: Tuple[int, int, int] = (1, 2, 9)
options_2: Dict[str, bool] = { "centered": False, "capitalize": True }

# Counter, Deque, FrozenSet, NamedTuple, and Set are other types present in typing module

# Union Type
from typing import Union
def add(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    return a + b
add(2, 3) # 5
add(2.5, 2.5) # 5.0

# Type aliases
# Python allows you to assign an alias to a type and use the alias for type hintings

# number = Union[int, float]

# we can also use | operator for union type

number = int | float # similar to above number type alias


def add2(a: number, b: number) -> number:
    return a + b
add2(2.5, 2.5)

# If you type hints in a variable as a list but later assign a dictionary to it, you’ll get an error
ratings: list = [1, 2, 3]
# ratings = {1: 'Bad', 2: 'average', 3: 'Good'} # This will get error

# Sequence and Mapping type
# Sequence -- For list, tuple, and any other sequence data type.
# Mapping -- For dictionary (dict), set, frozenset, and any other mapping data type.
from typing import Sequence, Mapping
def addInSeq(list: Sequence[int]) -> int:
    sum = 0
    for val in list:
        sum += val
    return sum

addInSeq([1, 2, 3, 4])
addInSeq((10, 20, 30))

# type inference
# if we assign this num a value of string mypy will give error, as it inferred the type of num as int
num = 123
# num = "string"

# None Type
# If a function doesn’t explicitly return a value, you can use None to type hint the return value
def print_func() -> None:
    print("Hello World")

print_func()

# Literal Type --> accepts a specific list of literal values
from typing import Literal

def set_mode(mode: Literal['read', 'write']) -> str:
    return f'Selected Mode is {mode}'
set_mode('read')

# set_mode("update") # This will give error, as only 'read' and 'write' literals are allowed

# Final Variables
from typing import Final

my_name: Final[str] = 'Udit'
# my_name = 'Udit Tyagi' # We can not reassign a value to the final variable