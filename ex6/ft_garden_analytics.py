class Plant:
    def __init__(self, name: str, height: float, age: int ) -> None:
        self.name: str = name
        self._height: float = height
        self._age: int = age
        self._stats = Plant.Stats()

    @staticmethod
    def check_years_old(days: int) -> bool:
        return days > 365+

    @classmethod
    def without_name(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    def grow(self) -> None:
        self._height += 1
        self._stats.record_grow()

    def age(self) -> None:
        self._age += 1
        self._stats.record_age()

    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._age} days old")
        self._stats.record_show()

    def show_stats(self) -> None:
        self._stats_show_stats()

    class Stats:
        def __init__(self) -> None:
            self._grow_calls: int = 0
            self._age_calls: int = 0
            self._show_calls: int = 0

        def record_grow(self) -> None:
            self._grow_calls += 1

        def record_age(self) -> None:
            self._age_calls += 1

        def record_show(self) -> None:
            self._show_calls += 1

        def show_stats(self) -> None:
            print(
            f"Stats: {self._grow_calls} grow,"
            f"{self._age_calls} age, {self._show_calls} show"
        )

class Flower(Plant):
    def __init__(
        self, name: str, height: float, age: int, color: str
    ) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.has_bloomed = False

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if not self.has_bloomed:
            print(f"{self.name} has not bloomed yet")
        else:
            print(f"{self.name} is blooming beautifully!")

    def bloom(self) -> None:
        self.has_bloomed = True


class Seed(Flower):
    def __init__(
        self, name: str, height: float, age: int, color: str
    ) -> None:
        super().__init__(name, height, age, color)
        self.seed_count: int = 0

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.seed_count}")

    def bloom(self) -> None:
        super().bloom()
        self.seed_count = 42


class Tree(Plant):
    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter: float = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}")

    def produce_shade(self) -> None:
        print(
        f"Tree {self.name} now produces a shade of {self._height}cm long and {self.trunk_diameter} wide."
    )
        self._stats.record_shade()

    class Stats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade_calls: int = 0

        def record_shade(self) -> None:
            self._shade_calls += 1

        def show_stats(self) -> None:
            super().show_stats()
            print(f"{self._shade_calls} shade")

def ft_garden_analytics():
    print(
    f"=== Garden statistics ===\n"
    f"=== Check year-old"
    )

    check_years_old()

    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print(f"[statistics for {rose.name}]")
    rose.show_stats()

    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print(f"[statistics for {oak.name}]")
    oak.show_stats()
    oak.produce_shade()



if __name__ == "__main__":
    ft_garden_analytics()
