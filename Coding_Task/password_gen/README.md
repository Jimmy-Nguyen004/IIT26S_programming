
# Password Generator

This project is a simple password generator made with Python.

## Features
- Allows the user to insert their own password.
- Checks password strength.
- Generates a new password if the entered password is not strong enough.
- Generates passwords with uppercase letters, lowercase letters, numbers and special characters.
- Allows the user to encrypt the password using Caesar Cipher.

## Files
- `main.py`: Runs the program.
- `passgen.py`: Contains the password generator, password strength checker and Caesar Cipher functions.

## How to Run
1. Make sure Python is installed.
2. Keep `main.py` and `passgen.py` in the same folder.
3. Run the following command:
bash
python main.py

# Improvements
Compared to the original version
 
# passgen.py
Fixed
  - The digit 0 was missing from the characters, so it never appeared in
    passwords. Characters are now built with the `string` module, which
    includes all digits.
  - Typing text instead of a number no longer crashes the program
    (new `ask_int()` function that asks again).
  - The length rule now has a minimum of 12 and a maximum of 128
    (`MIN_LENGTH` and `MAX_LENGTH`).
  - "Yes", "YES", "y" and "n" are now accepted, not only an exact "yes"
    (new ask_yes_no() function).
  - An empty password is no longer accepted.
  - Fixed spelling in function names: `password_strenght` -> `password_strength`,
    `caeser_sipher` -> `caesar_cipher`, `insert_pass` -> `ask_password`.
 
  New
  - Uses the `secrets` module instead of `random`. The `random` module is
    predictable and not meant for passwords.
  - The password is hidden while typing (`getpass`).
  - `missing_parts()` returns tips for what the password is missing,
    such as `"add a number"`.
  - `is_common()` checks a list of well-known passwords. These are rated weak
    even if they follow all the rules (e.g. `"Password123!"`).
  - `caesar_decipher()` turns an encrypted password back into the original.
 
  Improved
  - The hand-typed character list was replaced by `UPPER`, `LOWER`, `DIGITS` and
    `SYMBOLS`, so there are no fragile slices like `alphabet[52:61]`.
  - The four for/break loops in the strength check are replaced by `any()`.
  - Functions no longer mix questions and logic: `password_generator(length)`
    and `caesar_cipher(password, shift)` receive their values as arguments,
    and printing is done in `main.py`.
  - `check_password()` was removed; `main.py` compares the strength directly.

## main.py
  New
  - A menu: 1) Check my password, 2) Generate a password,
    3) Decrypt a Caesar-encrypted password, 4) Quit.
    It repeats until the user chooses Quit.
  - Shows the strength of the entered password (weak / medium / strong)
    and tips for what is missing.
  - Warns when the password is a very common one.
  - If the password is weak, the user chooses: try another password,
    generate a strong one, or keep it anyway. (Before, a new password
    was always generated.)
  - Generate a password directly, without typing one first.
  - Decrypt option: enter the encrypted password and the shift number
    to get the original back.
  - Reminds the user to remember the shift number after encrypting.
  - Ctrl+C (keyboard interrupt) exits with `"Cancelled. Goodbye!"` instead of an error message.
 
  Improved
  - The program is split into small functions: `generate_password()`,
    `check_own_password()`, `offer_cipher()` and `decrypt_password()`.
  - Added `if __name__ == "__main__":` so importing `main.py` does not start
    the program.