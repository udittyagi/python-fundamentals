age = input("Enter your age: ")

your_age = int(age)

if your_age < 5:
    ticket_price = 5
elif your_age < 15:
    ticket_price = 10
else:
    ticket_price = 20

print("Your ticket price is: ", ticket_price)

# ternary operator

your_type = 'adult' if your_age > 18 else 'child'
print("You are :", your_type)


if your_age > 18:
    print("Start Job...")
else:
    # If we keep this else block empty then we will get error
    # hence we use pass, which is nothing but just a placeholder for code that we will right in future
    pass