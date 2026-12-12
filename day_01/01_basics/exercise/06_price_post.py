# Price notification template
price_notification = "The price of {} is ${}."

# TODO: Post: Latte ($3.5)
message = price_notification.format("Latte", "3.5")
print(message)

# TODO: Post: Espresso ($2.75)
message = price_notification.format("Espresso", "2.75")
print(message)

# TODO: Post: Cappuccino ($4.0)
message = price_notification.format("Cappuccino", "4.0")
print(message)