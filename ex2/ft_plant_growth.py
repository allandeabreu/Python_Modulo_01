class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        self.height: float = height
        self.age_days: int = age

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 2)}cm, "
              f"{self.age_days} days old")

    def grow(self) -> None:
        growth = 0.8
        self.height += growth

    def age(self) -> None:
        age_days = 1
        self.age_days += age_days


def ft_plant_growth() -> None:
    print("=== Garden Plant Growth ===")
    rose = Plant("Rose", 25.0, 30)
    rose.show()
    height_init = rose.height
    for i in range(1, 8):
        rose.grow()
        print(f"=== Day {i} ===")
        rose.age()
        rose.show()
    growth_week = rose.height - height_init
    print(f"Growth this week: {round(growth_week, 2)}cm")


if __name__ == "__main__":
    ft_plant_growth()
