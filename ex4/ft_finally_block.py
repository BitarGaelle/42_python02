class GardenError(Exception):
    def __init__(self, message="There's a garden error"):
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message):
        super().__init__(message)


def water_plant(plant_name: str) -> None:
    try:
        if plant_name != plant_name.capitalize():
            raise PlantError(f"Invalid plant name to water: '{plant_name}'")
        print(f"Watering {plant_name}: [OK]")
    except PlantError as w:
        print(f"Caught PlantError: {w}")
        print(".. ending tests and returning to main")


def test_watering_system() -> None:
    print("=== Garden Watering System ===\n")
    print("Testing valid plants...")
    print("Opening watering system")
    try:
        water_plant("Tomato")
        water_plant("Lettuce")
        water_plant("Carrots")
    except PlantError:
        pass
    finally:
        print("Closing watering system")

    print("\nTesting invalid plants...")
    print("Opening watering system")
    try:
        water_plant("Tomato")
        water_plant("lettuce")
    except PlantError:
        pass
    finally:
        print("Closing watering system")

    print("\nCleanup always happens, even with errors!")


if __name__ == "__main__":
    test_watering_system()
