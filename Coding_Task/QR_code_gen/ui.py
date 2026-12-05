try:
    import QRGEN
except ImportError:
    print("Error: missing library. Install it with (powershell): pip install qrcode[pil]")
    raise SystemExit(1)


def ask_yes_no(prompt):
    # Keeps asking until the user enters Y or N. Returns True for Y.
    while True:
        answer = input(prompt).strip().upper()
        if answer == "Y":
            return True
        if answer == "N":
            return False
        print("Invalid choice. Please enter Y or N.")


def user_input():
    # Asks the user if they want to generate a QR code and calls QRGEN
    if not ask_yes_no("Would you like to make a QR code to a site? Y/N: "):
        print("Okay, no QR code generated. Goodbye!")
        return None

    while True:
        website = input("Enter the website URL: ").strip()
        try:
            output_file = QRGEN.generate_qr_code(website)
        except ValueError as error:
            print("Error:", error)
            continue
        except OSError as error:
            print("Error: could not save the image:", error)
            return None
        print("Saved scannable PNG image to", output_file)
        return None


def main():
    try:
        user_input()
    except (KeyboardInterrupt, EOFError):
        print("\nCancelled. Goodbye!")
    return None


if __name__ == "__main__":
    main()
