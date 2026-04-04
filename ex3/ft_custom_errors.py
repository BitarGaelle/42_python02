class GardenError(Exception):
    def __init__(self, message: str = "There's a garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "There's a plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "There's a water error") -> None:
        super().__init__(message)


def ft_custom_errors() -> None:
    print("=== Custom Garden Errors Demo ===\n")

    print("Testing PlantError...")
    try:
        raise PlantError("The tomato plant is wilting!")
    except PlantError as p:
        print(f"Caught PlantError: {p}\n")

    print("Testing WaterError...")
    try:
        raise WaterError("Not enough water in the tank!")
    except WaterError as w:
        print(f"Caught WaterError: {w}\n")

    print("Testing catching all garden errors...")
    try:
        raise PlantError("The tomato plant is wilting!")
    except GardenError as g:
        print(f"Caught a garden error: {g}")

    try:
        raise WaterError("Not enough water in the tank!")
    except GardenError as g:
        print(f"Caught a garden error: {g}")
    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    ft_custom_errors()
