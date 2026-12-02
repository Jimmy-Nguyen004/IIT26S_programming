########################################################
# Task A3_T3
# Developer: Nguyen Cat Duc Khiem
# Date: 2026-09-26
########################################################

print("Program starting.")
print("This is a program with simple menu, where you can choose which operation the program performs.")
name = input("Before the menu, please insert your name: ")
print()

print("Options:")
print("1 - Print welcome message")
print("0 - Exit")
choice = int(input("Your choice: "))

if choice == 1:
    print(f"Welcome {name}!")
elif choice == 0:
    print("Exiting...")
else:
    print("Unknown option.")
print()

print("Program ending.")
