from guizero import App, Text

app = App(title="Haiku", width=360, height=160)
message = Text(app, text="Loops within loops again",
    size=24,
    font="Arial",
    color="white",
    bg="navy",)
next_message = Text(app, text="A silent function returns",
    size=24,
    font="Arial",
    color="white",
    bg="red",)
next_message1 = Text(app, text="The logic is clear",
    size=24,
    font="Arial",
    color="white",
    bg="navy",)





"""Loops within loops again
A silent function returns
The logic is clear"""

# TODO: Show the message with a Text widget
# TODO: Style it with bg, color, font, and italic

app.display()
