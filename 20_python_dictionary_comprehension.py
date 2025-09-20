# A dictionary comprehension allows you to run a for loop 
# on a dictionary and do something on each item like 
# transforming or filtering and returns a new dictionary.

# {key:value for (key,value) in dict.items() if condition}

# Increase the price of stocks by 2%
stocks = {
    'AAPL': 121,
    'AMZN': 3380,
    'MSFT': 219,
    'BIIB': 280,
    'QDEL': 266,
    'LVGO': 144
}

new_stocks = {key: value * 1.02 for key, value in stocks.items()}

print(new_stocks)

# filter stocks which are greater than 200
stocks = {
    'AAPL': 121,
    'AMZN': 3380,
    'MSFT': 219,
    'BIIB': 280,
    'QDEL': 266,
    'LVGO': 144
}

new_stocks = { key: value for (key, value) in stocks.items() if value > 200}
print(new_stocks)
