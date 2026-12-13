# TODO: Fill in the details of the items you plan to buy
wishlist = [
    {
        "Name": "Luggage",
        "Info": "28-30 inches",
        "Price": 5000,
        "Stock": 1,
    },
    {
        "Name": "Jacket",
        "Info": "Fleece",
        "Price": 5000,
        "Stock": 5,
    }
]

# TODO: Print the item details in the following format (for each item):
"""
Order:
	Name: item name
	Info: item info
	...
"""
def print_order(order):
    print("Order:") #dicts header
    for key, value in order.items(): #call each dicts
        print(f"\t{key}:\t{value}")

def print_orders(orders):
    for order in orders:
        print_order(order)

print_orders(wishlist) #final output
