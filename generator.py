import secrets
import string

# generate_password() the (while true) part was written with AI assistance (Claude), disclosed per course policy.

LETTERS = string.ascii_letters
DIGITS = string.digits
SYMBOLS = "!@#$%^&*-_=+?"


def generate_password(length: int = 16) -> str:
    """Return a random password with at least one letter, digit, and symbol."""
    if length < 8:
        raise ValueError("Password length must be at least 8.")

    all_characters = LETTERS + DIGITS + SYMBOLS

    while True:
        password = ""
        for i in range(length):
            password += secrets.choice(all_characters)

        has_letter = any(character in LETTERS for character in password)
        has_digit = any(character in DIGITS for character in password)
        has_symbol = any(character in SYMBOLS for character in password)

        if has_letter and has_digit and has_symbol:
            return password
