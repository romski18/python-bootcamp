from guizero import App, Box, PushButton, Text, TextBox

CORRECT_PASSWORD = "pass"


def check_password():
    if password_box.value == CORRECT_PASSWORD:
        result.value = "Access Granted ❤"
        result.set_text_color(result,"green")
    else:
        result.value = "Access Denied ❌"
        result.set_text_color(result, "red")


    # TODO: Compare password_box.value with CORRECT_PASSWORD
    # TODO: Show "Access granted" in green or "Try again" in red in the result Text
    pass

app = App(title="Password Checker", width=300, height=160)

Text(app, text="Enter your password")
password_box = TextBox(app, hide_text=True)
# TODO: Add a Submit button that runs check_password
PushButton(app, text="Check password", command=check_password)
# TODO: Style the window with bg, color, font, and size
result = Text(app, text="")

app.display()
