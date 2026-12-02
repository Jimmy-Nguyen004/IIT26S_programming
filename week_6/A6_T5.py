########################################################
# Task A6_T5
# Developer: Nguyen Cat Duc Khiem
# Date: 2026-10-05
########################################################

SEPARATOR = ","
#read values function
def read_values(filename: str) -> str:
    values = ""
    with open(f'week_6/files/{filename}', "r", encoding="UTF-8") as source:
        for line in source:
            value = line.strip()
            if value == "":
                continue
            if values == "":
                values = value
            else:
                values += SEPARATOR + value
        return values

#analysing values function
def analyse_values(values: str) -> str:
    numbers = values.split(SEPARATOR) if values != 0 else []
    count = 0
    sum = 0
    greater = 0
    for number in numbers:
        value = int(number)
        count += 1
        sum += value
        if value > greater:
            greater = value
    average = sum / count if count > 0 else 0

    result = str(count) + ";"
    result += str(sum) + ";"
    result += str(greater) + ";"
    result += str(average)
    return result

#displaying function
def displaying_values(filename: str, result: str) -> None:
    print("#### Number analysis - START ####")
    print(f'File {filename} results:')
    print("Count;Sum;Greatest;Average")
    print(result)
    print()
    print("#### Number analysis - END ####")
    return None

#main function
def main():
    print("Program starting.")
    filename = input("Insert filename: ")
    values = read_values(filename)
    result = analyse_values(values)
    displaying_values(filename, result)
    print("Program ending.")
main()
