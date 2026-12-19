# TODO: Define a Wallet class
# TODO: Give it an amount attribute that starts at initial_amount (default 0)
class Wallet:
    def __init__(self, initial_amount: int = 0):
        self.amount = initial_amount


    transport_wallet = Wallet(500)
    print("Transport Wallet:", transport_wallet.amount)

    food_wallet = Wallet()
    print("Food Wallet:", food_wallet.amount)



#transport_wallet = None  # TODO: Create a Wallet with 500

#food_wallet = None  # TODO: Create a Wallet with nothing in it
# TODO: Add 300 to the food wallet's amount
print("Food Budget:", food_wallet.amount)
