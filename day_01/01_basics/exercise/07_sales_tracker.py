# Ask the cost and pax or count for three separate items
item_cost_1 = int(input( "input_item_cost_1: "))  # Let the user enter a number
item_count_1 = int(input( "input_item_count_1: ")) # Let the user enter a number

item_cost_2 = int(input( "input_item_cost_2: "))  # Let the user enter a number
item_count_2 = int(input( "input_item_count_2: "))  # Let the user enter a number

item_cost_3 = int(input( "input_item_cost_3: "))  # Let the user enter a number
item_count_3 = int(input( "input_item_count_3: "))   # Let the user enter a number

# Calculate the total
total = item_cost_1 * item_count_1 + item_cost_2 * item_count_2 + item_cost_3 * item_count_3
print(total)