def input_temperature(temp_str: str) -> str:
    try:
        temp_int = int(temp_str)
        if temp_int >= 0 and temp_int <= 40:
            return f"Temperature is now {temp_int}°C"
        elif temp_int > 40:
            raise Exception(f"{temp_int}°C is too hot for plants \
 (max 40°C)")
        elif temp_int < 0:
            raise Exception(f"{temp_int}°C is too cold for plants \
 (min 0°C)")
    except Exception as v:
        return f"Caught input_temperature error: {v}"


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===")
    print("\nInput data is '25'")
    print(input_temperature("25"))
    print("\nInput data is 'abc'")
    print(input_temperature("abc"))
    print("\nInput data is '100'")
    print(input_temperature("100"))
    print("\nInput data is '-50'")
    print(input_temperature("-50"))
    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
