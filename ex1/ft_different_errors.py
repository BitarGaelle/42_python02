#!/usr/bin/env python3
def garden_operations():
    try:
        print("Testing ValueError...")
        int("abc")
    except ValueError:
        print("Caught ValueError: invalid literal for int()\n")
    try:
        print("Testing ZeroDivisionError...")
        12/0
    except ZeroDivisionError:
        print("Caught ZeroDivisionError: division by zero\n")
    try:
        print("Testing FileNotFoundError...")
        file = "example.txt"
        f = open(file, "r")
        print(f.read())
        f.close()
    except FileNotFoundError:
        print("Caught FileNotFoundError: No such file '{file}'\n")
    try:
        print("Testing KeyError...")
        dict = {"hello": 0, "world": 1}
        dict["missing\\_plant"]
    except KeyError:
        print("Caught KeyError: 'missing\\_plant'\n")


def test_error_types():
    print("=== Garden Error Types Demo ===\n")
    garden_operations()
    try:
        int("abc")
        12/0
        file = "example.txt"
        f = open(file, "r")
        print(f.read())
        f.close()
        print("Testing KeyError...")
        dict = {"hello": 0, "world": 1}
        dict["missing\\_plant"]
    except (ValueError, ZeroDivisionError, FileNotFoundError, KeyError):
        print("Testing multiple errors together...")
        print("Caught an error, but program continues!\n")
    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
