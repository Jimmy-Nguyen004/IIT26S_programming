########################################################
# Task A4_T3
# Developer: Nguyen Cat Duc Khiem
# Date: 2026-09-27
########################################################

print("Program starting.\n")

start = int(input("Insert starting value: "))
stop = int(input("Insert stopping value: "))

i = start
print("\nStarting while-loop:")
while i <= stop:
    if i < stop:
        print(i, end=" ")
    else:
        print(i)
    i += 1

print("\nProgram ending.")
