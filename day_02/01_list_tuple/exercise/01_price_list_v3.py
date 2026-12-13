prices = [10_000, 20, 3_000, 3, -200, 1_000]

# TODO: Print the first, third, and last item
print("Current Price:", prices[0])
print("Current Price:", prices[2])
print("Current Price:", prices[-1])

# TODO: Change the first, third, and last values to half the price

# TODO: Print the first, third, and last item again to see new price
for price in [0, 2, -1]:
    prices [price] /= 2
    print("New Price:", prices[price])

# TODO: Remove the negative price in the list

remove_item = prices.pop(-2)
print(remove_item)
print(prices)

