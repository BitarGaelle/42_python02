#!/usr/bin/env python3
def check_temperature(temp_str: str):
    try:
        temp_int = int(temp_str)
        if temp_int < 0:
            print(f"Error: {temp_int}°C is too cold for plants \
(min 0°C)\n")
        elif temp_int > 40:
            print(f"Error: {temp_int}°C is too hot for plants \
(min 40°C)\n")
        else:
            print(f"Temperature {temp_int}°C is perfect for plants!\n")
    except ValueError:
        print(f"Error: '{temp_str}' is not a valid number\n")


def test_temperature_input():
    print("=== Garden Temperature Checker ===\n")
    temp_str = input("Testing Temperature:")
    check_temperature(temp_str)
    temp_str = input("Testing Temperature:")
    check_temperature(temp_str)
    temp_str = input("Testing Temperature:")
    check_temperature(temp_str)
    temp_str = input("Testing Temperature:")
    check_temperature(temp_str)
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature_input()
