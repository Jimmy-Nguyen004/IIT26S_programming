########################################################
# Task A5_T3
# Developer: Nguyen Cat Duc Khiem
# Date: 2026-09-28
########################################################

def ask_name():
    PName = input("Insert name: ")
    return PName

def greet_user(PName):
    print(f"Hello {PName}!")
    return None

def main():
    print("Program starting.")
    name = ask_name()
    greet_user(name)
    print("Program ending.")
    return None

main()
