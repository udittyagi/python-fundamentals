age = input("what is your age \n")
age = int(age)

# String cannot be devided, it will give error
# // means we get the integer part in result
# % is used for remainder
decades = age // 10
years = age % 10

# We can only concatenate string with string, if we try to use
# other data types, then we will get error.
print("Your are " + str(decades) + " decade(s) and " + str(years) + " year(s) older.")