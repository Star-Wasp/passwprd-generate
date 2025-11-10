from string import ascii_lowercase, ascii_uppercase, digits, punctuation
from random import choices, sample

def generate_password():
    password = ""
    lower_case = choices(ascii_lowercase, k=5)
    upper_case = choices(ascii_uppercase, k=3)
    nums = choices(digits, k=2)
    signs = choices(punctuation, k=2)
    result = lower_case + upper_case + nums + signs
    new_password = sample(result, len(result))
    for char in new_password:
        password += char
    return password

if __name__ == '__main__':
    password = print(generate_password())
