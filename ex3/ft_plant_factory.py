class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        self.height: float = height
        self.age_days: int = age

    def show(self) -> None:
        print(f"Created: {self.name}: "
              f"{(round(self.height, 2))}cm, "
              f"{self.age_days} days old")

    def grow(self) -> None:
        growth = 0.8
        self.height += growth

    def age(self) -> None:
        age_days = 1
        self.age_days += age_days


def ft_plant_factory() -> None:
    print("=== Plant Factory Output ===")

    rose = Plant("Rose", 25.0, 30)
    rose.show()

    oak = Plant("Oak", 200.0, 365)
    oak.show()

    cactus = Plant("Cactus", 5.0, 90)
    cactus.show()

    sunflower = Plant("Sunflower", 80.0, 45)
    sunflower.show()

    fern = Plant("Fern", 15.0, 120)
    fern.show()


if __name__ == "__main__":
    ft_plant_factory()
