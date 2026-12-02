########################################################
# Task A4_T2
# Developer: Nguyen Cat Duc Khiem
# Date: 2026-09-27
########################################################

print("Program starting.\n")

start = int(input("Insert starting value: "))
stop = int(input("Insert stopping value: "))

print("\nStarting for-loop:")
for i in range(start, stop + 1):
    if i < stop:
        print(i, end=" ")
    if i == stop:
        print(i)

print("\nProgram ending.")
