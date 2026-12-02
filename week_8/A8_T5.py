########################################################
# Task A8_T5
# Developer: Nguyen Cat Duc Khiem
# Date: 2026-11-21
########################################################

import template as temp
import A8_T5_lib as lib

def show_main_options() -> None:
    print("Options:\n1 - Login\n2 - Register\n0 - Exit")
    return None

def show_user_options() -> None:
    print("User menu:\n1 - View profile\n2 - Change password\n0 - Log out")

def user_menu(PUser: list[str]) -> None:
    while True:
        show_user_options()
        choice = temp.ask_choice()
        if choice == 1:
            print("Profile ID {} - {}".format(PUser[0], PUser[1]))
        elif choice == 2:
            print("Feature not implemented.")
        elif choice == 0:
            print("Logging out...")
            print()
            break
        else:
            print("Unknown option!")
        print()
    return None

def main() -> None:
    print("Program starting.")
    while True:
        show_main_options()
        choice = temp.ask_choice()
        if choice == 1:
            username = input("Insert username: ")
            password = input("Insert password: ")
            user = lib.login_user(username, password)
            if len(user) == 0:
                print("Authentication failed!")
            else:
                print("Authentication successful!")
                print()
                user_menu(user)
                continue

        elif choice == 2:
            username = input("Insert username: ")
            if lib.exist_user(username):
                print("Username already taken!")
            else:
                password = input("Insert password: ")
                lib.register_user(username, password)
                print("User registration completed!")

        elif choice == 0:
            print("Exiting program.")
            print()
            break

        else:
            print("Unknown option!")
        print()
    return None

if __name__ == "__main__":
    main()
