#!/usr/bin/env python3
class GardenError(Exception):
    def __init__(self, message="There's a garden error"):
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message):
        super().__init__(message)


def water_plants(plant_list):
    print("Opening watering system")
    try:
        for plant in plant_list:
            if plant is None:
                raise WaterError("Cannot water None - invalid plant!")
            print(f"Watering {plant}")
    except WaterError as w:
        print(f"Error: {w}")
    finally:
        print("Closing watering system (cleanup)")


def test_watering_system():
    plant_list1 = ["tomato", "lettuce", "carrots"]
    plant_list2 = ["tomato", None, "carrots"]
    print("=== Garden Watering System ===\n")
    try:
        print("Testing normal watering...")
        water_plants(plant_list1)
        print("Watering completed successfully!")
        print("\nTesting with error...")
        water_plants(plant_list2)
    except GardenError:
        pass
    finally:
        print("\nCleanup always happens, even with errors!")


if __name__ == "__main__":
    test_watering_system()
