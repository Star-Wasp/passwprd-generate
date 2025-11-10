import FreeSimpleGUI as sg
from pass_gen import generate_password
from pyperclip import copy

welcome_label = sg.Text('Welcome to Password Generator')
password_label = sg.Input("", key="password_label", readonly=True, size=(20, 1))
generate_password_button = sg.Button("Generate Password", key="generate_password_button")
copy_password_button = sg.Button("Copy Password", key="copy_password_button")

layout = [
    [welcome_label],
    [generate_password_button, password_label, copy_password_button]
]

window = sg.Window("Password Generator", layout=layout)

while True:
    event, values = window.read()
    print(event, values)
    match event:
        case "generate_password_button":
            window["password_label"].update(generate_password())
        case "copy_password_button":
            password = values["password_label"]
            if password:
                copy(password)
                sg.popup("Password copied to clipboard!")
            else:
                sg.popup("Please generate a new password!")
        case sg.WIN_CLOSED:
            break


window.close()
