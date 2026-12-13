# Ask the user for an input
user_input = input("Enter number: ")

# TODO: Remove extra spaces
clean_user_input = user_input.strip()
# TODO: If user enters a valid number

user_input = int(user_input)
print(user_input + 1)

# TODO: Else
print("Please enter a valid number!")
