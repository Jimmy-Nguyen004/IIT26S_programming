import passgen


def generate_password():
    length = passgen.ask_int(
        f"How many characters do you want ({passgen.MIN_LENGTH}-{passgen.MAX_LENGTH})? ",
        passgen.MIN_LENGTH,
        passgen.MAX_LENGTH,
    )
    return passgen.password_generator(length)


def check_own_password():
    while True:
        password = passgen.ask_password()
        strength = passgen.password_strength(password)
        print("Password strength:", strength)

        if passgen.is_common(password):
            print("This is a very common password and easy to guess.")
        for tip in passgen.missing_parts(password):
            print(" -", tip)

        if strength == "strong":
            return password

        print("Your password is not strong enough. What do you want to do?")
        print("  1) Try another password")
        print("  2) Generate a strong password for me")
        print("  3) Keep this password anyway")
        choice = passgen.ask_int("Choose 1-3: ", 1, 3)
        if choice == 2:
            return generate_password()
        if choice == 3:
            return password


def offer_cipher(password):
    if not passgen.ask_yes_no("Do you want to encrypt it with the Caesar cipher? Y/N: "):
        return password
    shift = passgen.ask_int("Enter the shift number: ")
    print(f"Remember the shift ({shift}) - you need it to decrypt the password.")
    return passgen.caesar_cipher(password, shift)


def decrypt_password():
    encrypted = input("Enter the encrypted password: ")
    shift = passgen.ask_int("Enter the shift number that was used: ")
    print("Original password:", passgen.caesar_decipher(encrypted, shift))


def main():
    try:
        while True:
            print()
            print("Password Generator")
            print("  1) Check my password")
            print("  2) Generate a password")
            print("  3) Decrypt a Caesar-encrypted password")
            print("  4) Quit")
            choice = passgen.ask_int("Choose 1-4: ", 1, 4)

            if choice == 1:
                password = check_own_password()
            elif choice == 2:
                password = generate_password()
            elif choice == 3:
                decrypt_password()
                continue
            else:
                print("Goodbye!")
                break

            final = offer_cipher(password)
            print("Your final password is:", final)
    except (KeyboardInterrupt, EOFError):
        print("\nCancelled. Goodbye!")


if __name__ == "__main__":
    main()