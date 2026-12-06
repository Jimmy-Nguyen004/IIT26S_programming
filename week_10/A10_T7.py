########################################################
# Task A10_T7
# Developer: Nguyen Cat Duc Khiem
# Date: 2026-12-02
########################################################

"""
Ready minefield below
[
  [9, 3, 9, 3, 1, 0], # row 1
  [1, 3, 9, 9, 1, 0], # row 2
  [1, 2, 3, 2, 1, 0], # row 3
  [1, 9, 1, 0, 1, 1], # row 4
  [2, 3, 2, 1, 1, 9], # row 5
  [9, 2, 9, 1, 1, 1], # row 6
  [1, 2, 1, 1, 0, 0]  # row 7
]

Numbers:
0 - zero nearby mines
1 - one nearby mine
2 - two nearby mines
3 - three nearby mines
4 - four nearby mines
5 - five nearby mines
6 - six nearby mines
7 - seven nearby mines
8 - eight nearby mines
9 - mine
"""
import random
random.seed(1234)

MINE = 9


def lay_mines(
        PMineField: list[list[int]], 
        PMines: int):
    """
    The "PMineField" is pre-initialized 2d matrix with zeros.
    [
        [0, 0, 0, 0, 0, 0], # row 1
        [0, 0, 0, 0, 0, 0], # row 2
        [0, 0, 0, 0, 0, 0], # row 3
        [0, 0, 0, 0, 0, 0], # row 4
        [0, 0, 0, 0, 0, 0], # row 5
        [0, 0, 0, 0, 0, 0], # row 6
        [0, 0, 0, 0, 0, 0]  # row 7
    ]
    Randomly places mines to the PMineField.
    [
        [9, 0, 9, 0, 0, 0], # row 1
        [0, 0, 9, 9, 0, 0], # row 2
        [0, 0, 0, 0, 0, 0], # row 3
        [0, 9, 0, 0, 0, 0], # row 4
        [0, 0, 0, 0, 0, 9], # row 5
        [9, 0, 9, 0, 0, 0], # row 6
        [0, 0, 0, 0, 0, 0]  # row 7
    ]
    """
    rows = len(PMineField)
    if rows == 0:
        return None
    cols = len(PMineField[0])
    # Never try to lay more mines than there are cells
    mines = min(PMines, rows * cols)
    laid = 0
    while laid < mines:
        row = random.randint(0, rows - 1)
        col = random.randint(0, cols - 1)
        if PMineField[row][col] != MINE:
            PMineField[row][col] = MINE
            laid += 1
    return None


def count_nearby_mines(
        PMineField: list[list[int]], 
        PRow: int, 
        PCol: int) -> int:
    """Counts mines in the (up to) 8 cells around the given cell."""
    rows = len(PMineField)
    cols = len(PMineField[0])
    count = 0
    for row_off_set in (-1, 0, 1):
        for col_off_set in (-1, 0, 1):
            if row_off_set == 0 and col_off_set == 0:
                continue
            row = PRow + row_off_set
            col = PCol + col_off_set
            if 0 <= row < rows and 0 <= col < cols:
                if PMineField[row][col] == MINE:
                    count += 1
    return count


def calculate_nearby(PMineField: list[list[int]]) -> None:
    """
    Expects 2d-matrix with mines laid:
    [
        [9, 0, 9, 0, 0, 0], # row 1
        [0, 0, 9, 9, 0, 0], # row 2
        [0, 0, 0, 0, 0, 0], # row 3
        [0, 9, 0, 0, 0, 0], # row 4
        [0, 0, 0, 0, 0, 9], # row 5
        [9, 0, 9, 0, 0, 0], # row 6
        [0, 0, 0, 0, 0, 0]  # row 7
    ]

    Calculates nearby mines:
    [
        [9, 3, 9, 3, 1, 0], # row 1
        [1, 3, 9, 9, 1, 0], # row 2
        [1, 2, 3, 2, 1, 0], # row 3
        [1, 9, 1, 0, 1, 1], # row 4
        [2, 3, 2, 1, 1, 9], # row 5
        [9, 2, 9, 1, 1, 1], # row 6
        [1, 2, 1, 1, 0, 0]  # row 7
    ]
    """
    if len(PMineField) == 0:
        return None
    for row in range(len(PMineField)):
        for col in range(len(PMineField[row])):
            if PMineField[row][col] != MINE:
                PMineField[row][col] = count_nearby_mines(PMineField, row, col)
    return None


def generate_mine_field(
        PMineField: list[list[int]],
        PRows: int,
        PCols: int,
        PMines: int) -> None:
    """
    Takes empty "PMineField" list and amount of rows, columns and mines as parameters.
    1. Clear 2D-Matrix
    2. Initializes "PMineField" list with zeros using PRows and then PCols
        for i in range(PRows): # ...
            PMineField.append([])
            for _ in range(PCols):
                PMineField[i].append(0)
    3. Lay mines
    4. Calculate nearby
    """
    # 1. Clear (keep the same list object so the caller sees the changes)
    PMineField.clear()
    # 2. Initialize with zeros
    for i in range(PRows):
        PMineField.append([])
        for _ in range(PCols):
            PMineField[i].append(0)
    # 3. Lay mines
    lay_mines(PMineField, PMines)
    # 4. Calculate nearby
    calculate_nearby(PMineField)
    return None


def show_options() -> None:
    print("Options:\n1 - Generate minesweeper board\n2 - Show generated board\n3 - Save generated board\n0 - Exit")
    return None


def ask_choice() -> str:
    choice = input("Your choice: ")
    return choice


def show_board(PMineField: list[list[int]]) -> None:
    for row in PMineField:
        print(row)
    return None


def save_board(PMineField: list[list[int]]) -> None:
    filename = input("Insert filename: ")
    try:
        with open(filename, "w", encoding="UTF-8") as file:
            for row in PMineField:
                line = ",".join(str(value) for value in row)
                file.write(line + "\n")
    except Exception:
        print(f"Couldn't save file \"{filename}\".")
    return None


def main() -> None:
    print("Program starting.")
    minefield: list[list[int]] = []
    while True:
        show_options()
        choice = ask_choice()
        if choice == "1":
            rows = int(input("Insert rows: "))
            cols = int(input("Insert columns: "))
            mines = int(input("Insert mines: "))
            generate_mine_field(minefield, rows, cols, mines)
        elif choice == "2":
            show_board(minefield)
        elif choice == "3":
            save_board(minefield)
        elif choice == "0":
            print("Exiting program.")
            print()
            break
        else:
            print("Unknown option!")
        print()
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()