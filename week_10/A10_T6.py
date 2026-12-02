########################################################
# Task A10_T6
# Developer: Nguyen Cat Duc Khiem
# Date: 2026-11-29
########################################################

import copy
import time
from typing import Callable
import os

def show_options() -> None:
    print("Options:\n1 - Read dataset values\n2 - Measure speeds\n3 - Save results\n0 - Exit")
    return None

def read_values(PFilename: str, PValues: list[int|float]) -> None:
    PValues.clear()
    try:
        with open(PFilename, "r", encoding="UTF-8") as source:
            for line in source:
                data = line.strip()
                if len(data) == 0:
                    continue
                PValues.append(int(data))
    except (OSError, ValueError, FileNotFoundError):
        print("Couldn't read file {}".format(PFilename))
        PValues.clear()
    return None

def bubble_sort(PValues: list[int]) -> None:
    n = len(PValues)
    for i in range(n-1):
        swapped = False
        for j in range(n-1-i):
            if PValues[j] > PValues[j+1]:
                PValues[j], PValues[j+1] = PValues[j+1], PValues[j]
                swapped = True
        if not swapped:
            break
    return None

def partition(PValues: list[int], PLow: int, PHigh: int) -> int:
    pivot = PValues[PHigh]
    i = PLow
    for j in range(PLow, PHigh):
        if PValues[j] <= pivot:
            PValues[i], PValues[j] = PValues[j], PValues[i]
            i += 1
    PValues[i], PValues[PHigh] = PValues[PHigh], PValues[i]
    return i

def quick_sort(PValues: list[int], PLow: int = 0, PHigh: int | None = None):
    # give default values for PLow and PHigh parameters because this function will be called in measure_sorting_time
    if PHigh is None:
        PHigh = len(PValues) - 1
    if PLow < PHigh:
        pivot_index = partition(PValues, PLow, PHigh)
        quick_sort(PValues, PLow, pivot_index - 1)
        quick_sort(PValues, pivot_index + 1, PHigh)
    return None

def measure_sorting_time(sorting_function: Callable, numbers: list[int]) -> int:
    start_time = time.perf_counter_ns()
    sorting_function(numbers)
    end_time = time.perf_counter_ns()
    elapsed_time = end_time - start_time
    return elapsed_time

def measure_speeds(PFilename: str, PValues: list[int], PResults: list[str]) -> None:
    builtin_time = measure_sorting_time(sorted, copy.deepcopy(PValues))
    bubble_time = measure_sorting_time(bubble_sort, copy.deepcopy(PValues))
    quick_time = measure_sorting_time(quick_sort, copy.deepcopy(PValues))

    PResults.clear()
    PResults.append("Measured speeds for dataset '{}':".format(PFilename))
    PResults.append(" - Built-in sorted {} ns".format(builtin_time))
    PResults.append(" - Bubble sort {} ns".format(bubble_time))
    PResults.append(" - Quick sort {} ns".format(quick_time))

    for line in PResults:
        print(line)
    return None

def save_results(PFilename: str, PResults: list[str]) -> None:
    with open(PFilename, "w", encoding="UTF-8") as filehandle:
        for line in PResults:
            filehandle.write(line + "\n")
    print("Results saved to {}".format(PFilename))
    return None

def main() -> None:
    print("Program starting.")
    values: list[int] = []
    results: list[str] = []
    filename = ""
    while True:
        show_options()
        choice = input("Insert choice: ")
        if choice == "1":
            filename = input("Insert dataset filename: ")
            read_values(filename, values)
            print()
        elif choice == "2":
            if len(values) == 0:
                print("No dataset in memory!")
                print()
            else:
                measure_speeds(filename, values, results)
                print()
        elif choice == "3":
            if len(results) == 0:
                print("Haven't measure speed yet!")
                print()
            else:
                result_filename = input("Insert results filename: ")
                if not result_filename.lower().endswith(".txt"):
                    print("Result filename {} must be .txt!".format(result_filename))
                    print()
                elif os.path.exists(result_filename):
                    print("Filename {} already existed!".format(result_filename))
                    print()
                else: 
                    save_results(result_filename, results)
                    print()
        elif choice == "0":
            print("Exiting...")
            break
        else:
            print("Unknown option!")
    print()
    print("Program ending.")
    return None

if __name__ == "__main__":
    main()
