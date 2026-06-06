# boolean --> bool
is_active = True
is_admin = False

print(is_active, is_admin)

# When we apply relational operator, python return boolean reault

x = 10
y = 20

print(x < y) # True

x = 'a'
y = 'b'

print(x < y) # True

# To find out if a value is True or False, you use the bool() function
num = 100
print(bool(num)) # True

str = 'udit'
print(bool(str)) # True

num = 0.0
print(bool(num)) # False

str = ''
print(bool(str)) # False

# Python also have concept of truthy and falsy
# falsy
# 0
# 0.0
# False
# '' --> Empty string
# [] --> Empty List 
# {} --> Empty Dictionary
# () --> Empty Tuple

x = {}
if x:
    print('Truthy')
else:
    print("Falsy")