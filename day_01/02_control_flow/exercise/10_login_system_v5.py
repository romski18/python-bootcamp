# Expected username and password (you can change the value)
correct_username = "user"
correct_password = "pass"
admin_username = "admin"
admin_password = "admin"

# Enter username and password
username_input = input("Please provide username: ")
password_input = input("Please provide password: ")

# TODO: Notify user if credentials are valid or invalid

correct_user_credential = username_input == correct_username and password_input == correct_password
correct_admin_credential = username_input == admin_username and password_input == admin_password

correct_credentials = correct_user_credential or correct_admin_credential
if correct_credentials:
    print("Access Granted")
else:
    print("Access Denied")
