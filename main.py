from abc import ABC, abstractmethod
import math


class Polygon(ABC):
    """Base class for polygons."""

    @abstractmethod
    def area(self) -> float:
        """Return the area of the polygon."""
        pass


class Triangle(Polygon):
    def __init__(self, base: float, height: float) -> None:
        self.base = base
        self.height = height

    def area(self) -> float:
        return 0.5 * self.base * self.height


class Rectangle(Polygon):
    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height


class Square(Rectangle):
    def __init__(self, side: float) -> None:
        super().__init__(side, side)


class RegularPolygon(Polygon):
    def __init__(self, sides: int, side_length: float) -> None:
        self.sides = sides
        self.side_length = side_length

    def area(self) -> float:
        if self.sides < 3:
            raise ValueError("A regular polygon must have at least 3 sides.")
        return (
            self.sides
            * self.side_length ** 2
            / (4 * math.tan(math.pi / self.sides))
        )


def read_positive_float(prompt: str) -> float:
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                raise ValueError
            return value
        except ValueError:
            print("Please enter a positive numeric value.")


def read_positive_int(prompt: str, minimum: int = 1) -> int:
    while True:
        try:
            value = int(input(prompt))
            if value < minimum:
                raise ValueError
            return value
        except ValueError:
            print(f"Please enter an integer value of {minimum} or greater.")


def main() -> None:
    while True:
        print("\nPolygon Area Calculator")
        print("1. Triangle")
        print("2. Rectangle")
        print("3. Square")
        print("4. Regular polygon")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            base = read_positive_float("Base: ")
            height = read_positive_float("Height: ")
            polygon = Triangle(base, height)
        elif choice == "2":
            width = read_positive_float("Width: ")
            height = read_positive_float("Height: ")
            polygon = Rectangle(width, height)
        elif choice == "3":
            side = read_positive_float("Side length: ")
            polygon = Square(side)
        elif choice == "4":
            sides = read_positive_int("Number of sides: ", minimum=3)
            side_length = read_positive_float("Side length: ")
            polygon = RegularPolygon(sides, side_length)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid selection. Please choose a number from 1 to 5.")
            continue

        print(f"Area: {polygon.area():.2f}")


if __name__ == "__main__":
    main()
