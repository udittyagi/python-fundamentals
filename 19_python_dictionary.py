# dictionary is a {key: value} pair
# value can be any valid python type
# key can only be some immutable value such as string, number, tuple etc
empty_dict = {}

print(empty_dict)

# Empty Dict are falsy
if not empty_dict:
    print("Empty dict are falsy")

person = {
    "first_name": "Udit",
    "last_name": "Tyagi",
    "age": 29,
    "address": {
        "street": "DLF Camellias",
        "flat": "7B - 701"
    }
}

# length of person
print(len(person)) #4

# checking key in dict
print("first_name" in person) # True

# Accessing value
print(person["first_name"])
print(person["address"]["flat"])

# if a key is not present then we will get error
# print(person["occupation"])

# to mitigate this we can use get()
# get works in same way as above, but for non-available key it will give None
print(person.get("occupation")) # None

# Add new entry
person["occupation"] = "Software Developer"
print(person["occupation"])

# Modify a key
person["address"]["flat"] = '7B-702'
print(person["address"]) # {'street': 'DLF Camellias', 'flat': '7B-702'}

# Delete a key
del person["address"]
print(person.get("address")) # None

# if we try to delete any key which is not present in dict, we will get error
# del person["arbitrary_key"]

# Combine del with 'in' operator
if "arbitrary_key" in person:
    del person['arbitrary_key']
else:
    print("Key Is not present")

# looping in dictionary
# keys
print(person.keys()) # dict_keys(['first_name', 'last_name', 'age', 'occupation'])
for key in person.keys():
    print(key) # 'first_name', 'last_name', 'age', 'occupation'

# values
print(person.values()) # dict_values(['Udit', 'Tyagi', 29, 'Software Developer'])
for value in person.values():
    print(value) # 'Udit', 'Tyagi', 29, 'Software Developer'

# key, value aka items
print(person.items()) # dict_items([('first_name', 'Udit'), ('last_name', 'Tyagi'), ('age', 29), ('occupation', 'Software Developer')])
for key, value in person.items():
    print(f"{key}: {value}")

# default loop
# when we loop directly on dict, we get keys in return
for key in person:
    print(key) # 'first_name', 'last_name', 'age', 'occupation's
