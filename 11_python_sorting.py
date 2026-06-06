# sort method modifies the list in place
nums = [10, 9, 67, 45]
nums.sort() # sort nums list in-place

print(nums) # 9, 10, 45, 67

#Reverse sorting
nums.sort(reverse=True)
print(nums) # [67, 45, 10, 9]

# sorting based on key
# (company_name, year, revenue) --> sort this based on revenue
companies = [('Google', 2019, 134.81), 
             ('Apple', 2019, 260.2), 
             ('Facebook', 2019, 70.7)]

def sort_key(company):
    return company[2] #picking the revenue for sorting

companies.sort(key=sort_key)
print(companies)

companies.sort(key=sort_key, reverse=True)
print(companies)

# key based sorting using lambda
companies = [('Google', 2019, 134.81), 
             ('Apple', 2019, 260.2), 
             ('Facebook', 2019, 70.7)]

companies.sort(key=lambda company: company[2])
print(companies)

# sorted() does not change the list, it returns new list
guests = ['James', 'Mary', 'John', 'Patricia', 'Robert', 'Jennifer']
sorted_guests = sorted(guests)
reverse_sorted_guests = sorted(guests, reverse=True)

print(guests) # ['James', 'Mary', 'John', 'Patricia', 'Robert', 'Jennifer']
print(sorted_guests) # ['James', 'Jennifer', 'John', 'Mary', 'Patricia', 'Robert']
print(reverse_sorted_guests) # ['Robert', 'Patricia', 'Mary', 'John', 'Jennifer', 'James']

companies = [('Google', 2019, 134.81), 
             ('Apple', 2019, 260.2), 
             ('Facebook', 2019, 70.7)]
sorted_companies = sorted(companies, key=lambda company: company[2])
print(sorted_companies)