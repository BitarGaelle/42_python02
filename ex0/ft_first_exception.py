def input_temperature(temp_str: str) -> str:
    try:
        temp_int = int(temp_str)
        return f"Temperature is now {temp_int}°C"
    except ValueError as v:
        return f"Caught input_temperature error: {v}"


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===\n")
    print("Input data is '25'")
    print(input_temperature("25"))
    print("\nInput data is 'abc'")
    print(input_temperature("abc"))
    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
