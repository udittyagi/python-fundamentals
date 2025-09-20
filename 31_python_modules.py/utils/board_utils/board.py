# This control how wildcard import can access, if not __all__ then wildcard have access to all, otherwise
# wildcard imports have access to only __all__ defined objects
__all__ = [
    'get_board',
    'set_board'
]

def get_board():
    print("Getting Board")

def set_board():
    print("Setting Board")