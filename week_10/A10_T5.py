########################################################
# Task A10_T5
# Developer: Nguyen Cat Duc Khiem
# Date: 2026-11-29
########################################################

def factorial(PNum: int) -> int:
    if PNum <= 1:
        return 1
    elif PNum < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    return PNum * factorial(PNum - 1)

def main() -> None:
    print("Program starting.")
    while True:
        try:
            num = int(input("Insert factorial: "))
            result = factorial(num)
            break
        except ValueError:
            print("Unknown!")
    content = "1"
    for i in range(2, num + 1):
        content = content + "*" + str(i)
    print("Factorial {}!".format(num))
    print("{} = {}".format(content, result))
    print("Program ending.")
    return None

if __name__ == "__main__":
    main()
