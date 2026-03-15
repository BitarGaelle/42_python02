#!/usr/bin/env python3
class GardenError(Exception):
    def __init__(self, message):
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message):
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message):
        super().__init__(message)


class SunlightError(GardenError):
    def __init__(self, message):
        super().__init__(message)


class Plant:
    def __init__(self, plant_name: str, water_level: int, sunlight_hours: int):
        self.plant_name = plant_name
        self.water_level = water_level
        self.sunlight_hours = sunlight_hours


class GardenManager:
    def __init__(self):
        self.plants = []

    def add_plants(self, plant: Plant):
        try:
            if plant.plant_name == "":
                raise PlantError("Plant name cannot be empty!")
            self.plants.append(plant)
            print(f"Added {plant.plant_name} successfully")
        except PlantError as e:
            print(f"Error adding plant: {e}")

    def water_plants(self):
        print("Opening watering system")
        try:
            for plant in self.plants:
                print(f"Watering {plant.plant_name} - success")
        except WaterError as e:
            print(f"Error: {e}")
        finally:
            print("Closing watering system (cleanup)")

    def plant_health(self):
        for plant in self.plants:
            try:
                if plant.water_level < 1:
                    raise WaterError(f"Water level {plant.water_level} \
is too low (min 1)")
                elif plant.water_level > 10:
                    raise WaterError(f"Water level {plant.water_level} \
is too high (max 10)")
                if plant.sunlight_hours < 2:
                    raise SunlightError(f"Sunlight hours \
{plant.sunlight_hours} is too low (min 2)")
                elif plant.sunlight_hours > 12:
                    raise SunlightError(f"Sunlight hours \
{plant.sunlight_hours} is too high (max 12)")
                print(f"{plant.plant_name}: healthy (water: \
{plant.water_level}, sun: {plant.sunlight_hours})")
            except (WaterError, SunlightError) as e:
                print(f"Error checking {plant.plant_name}: {e}")


def test_garden_management():
    print("=== Garden Management System ===")
    plants = [
        Plant("tomato", 5, 8),
        Plant("lettuce", 15, 7),
        Plant("", 2, 1)
    ]
    water_tank = 5
    try:
        gm = GardenManager()

        print("\nAdding plants to garden...")
        for i in plants:
            gm.add_plants(i)

        print("\nWatering plants...")
        gm.water_plants()

        print("\nChecking plant health...")
        gm.plant_health()

        print("\nTesting error recovery...")
        total_water = 0
        for plant in plants:
            if plant.plant_name == "":
                continue
            total_water += plant.water_level
        if water_tank < total_water:
            raise GardenError("Not enough water in tank")
    except GardenError as g:
        print(f"Caught GardenError: {g}")
        print("System recovered and continuing...")
    finally:
        print("\nGarden management system test complete!")


if __name__ == "__main__":
    test_garden_management()
