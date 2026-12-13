# TODO: Fill in the details of the item you plan to buy
order = {
    "Name": "Luggage",
    "Info": "28-30 inches",
    "Price": 5000,
    "Stock": 1,
}

# TODO: Print the item details in the following format:
"""
Order:
	Name: item name
	Info: item info
	...
"""
print("Order:")
for key, value in order.items():
    print(f"\t{key}:\t{value}")