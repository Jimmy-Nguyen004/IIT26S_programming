########################################################
# Task A3_T1
# Developer: Nguyen Cat Duc Khiem
# Date: 2026-09-26
########################################################

print("Program starting.")
 
print("Insert two integers.")
first = int(input("Insert first integer: "))
second = int(input("Insert second integer: "))
 
print("Comparing inserted integers.")
if first > second:
    print("First integer is greater.")
elif first < second:
    print("Second integer is greater.")
else:
    print("Integers are the same.")
print()
 
print("Adding integers together")
print(f"{first} + {second} = {first + second}")
print()
 
print("Checking the parity of the sum...")
if (first + second) % 2 == 0:
    print("Sum is even.")
else:
    print("Sum is odd.")
 
print("Program ending.")
