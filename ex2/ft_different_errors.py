def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        try:
            int("abc")
        except ValueError as v:
            print(f"Caught ValueError: {v}")
    elif operation_number == 1:
        try:
            12/0
        except ZeroDivisionError as z:
            print(f"Caught ZeroDivisionError: {z}")
    elif operation_number == 2:
        try:
            f = open("example.txt", "r")
            print(f.read())
            f.close()
        except FileNotFoundError as fi:
            print(f"Caught FileNotFoundError: {fi}")
    elif operation_number == 3:
        try:
            "25" + 25
        except TypeError as t:
            print(f"Caught TypeError: {t}")
    elif operation_number == 4:
        try:
            int("abc")
            12/0
            file = "example.txt"
            f = open(file, "r")
            print(f.read())
            f.close()
            "25"+25
        except (ValueError, ZeroDivisionError, FileNotFoundError, TypeError):
            print("Operation completed successfully\n")


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")
    print("Testing operation 0...")
    garden_operations(0)

    print("Testing operation 1...")
    garden_operations(1)

    print("Testing operation 2...")
    garden_operations(2)

    print("Testing operation 3...")
    garden_operations(3)

    print("Testing operation 4...")
    garden_operations(4)
    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
