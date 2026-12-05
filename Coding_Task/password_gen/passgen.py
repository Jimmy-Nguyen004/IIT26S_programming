import getpass
import secrets
import string

UPPER = string.ascii_uppercase
LOWER = string.ascii_lowercase
DIGITS = string.digits
SYMBOLS = "!@#$%^&*-_+=/|?<>[]{}~`:;'\",."
ALPHABET = UPPER + LOWER + DIGITS + SYMBOLS

MIN_LENGTH = 12
MAX_LENGTH = 129

COMMON_PASSWORDS = {
    "password123!",
    "password1234",
    "qwerty123456",
    "qwerty123!",
    "welcome123!",
    "admin123456!",
    "iloveyou123!",
    "letmein12345",
    "123456789abc",
}

def ask_int(prompt, minimum=None, maximum=None):
    while True:
        text = input(prompt).strip()
        try:
            number = int(text)
        except ValueError:
            print("Please enter a whole number.")
            continue
        if minimum is not None and number < minimum:
            print(f"Choose at least {minimum}.")
            continue
        if maximum is not None and number > maximum:
            print(f"Choose at most {maximum}.")
            continue
        return number

def ask_yes_no(prompt):
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        elif answer in ("n", "no"):
            return False
        print("Please enter Y/N.")

def ask_password():
    while True:
        password = getpass.getpass("Insert your password (hidden while typing): ")
        if password:
            return password
        print("Password cannot be empty.")

def password_generator(length):
    chars = [
        secrets.choice(UPPER),
        secrets.choice(LOWER),
        secrets.choice(DIGITS),
        secrets.choice(SYMBOLS),
    ]
    chars += [secrets.choice(ALPHABET) for _ in range(length - 4)]
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)

def missing_parts(password):
    tips = []
    if len(password) < MIN_LENGTH:
        tips.append(f"use at least {MIN_LENGTH} characters")
    if not any(c.isupper() for c in password):
        tips.append("add an uppercase letter")
    if not any(c.islower() for c in password):
        tips.append("add a lowercase letter")
    if not any(c.isdigit() for c in password):
        tips.append("add a number")
    if not any(not c.isalnum() for c in password):
        tips.append("add a symbol (e.g. ! @ # $)")
    return tips

def is_common(password):
    return password.lower() in COMMON_PASSWORDS

def password_strength(password):
    if is_common(password):
        return "weak"
    score = 5 - len(missing_parts(password))
    if score <= 2:
        return "weak"
    if score <= 4:
        return "mid"
    return "strong"

def caesar_cipher(password, shift):
    result = ""
    for char in password:
        if char in UPPER:
            result += UPPER[(UPPER.index(char) + shift) % 26]
        elif char in LOWER:
            result += LOWER[(LOWER.index(char) + shift) % 26]
        else:
            result += char
    return result

def caesar_decipher(encrypted, shift):
    return caesar_cipher(encrypted, -shift)
