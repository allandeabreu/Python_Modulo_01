class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        self._height: float = height
        self._age: int = age

        if self._height < 0:
            print(
                f"{self.name}: Error, height can't be negative\n"
                "Height update rejected"
            )
        if self._age < 0:
            print(
                f"{self.name}: Error, age can't be negative\n"
                "Age update rejected\n"
            )
        else:
            print(
                f"Plant created: {self.name}:"
                f"{round(self._height, 2)}cm,"
                f" {self._age} days old"
            )

    def get_height(self) -> float:
        current_height = self._height
        return current_height

    def get_age(self) -> int:
        return self._age

    def set_height(self, new_height: float) -> None:
        if new_height >= 0:
            self._height = new_height
            print(f"Height updated: {round(self._height, 2)} cm")
        else:
            print(
                f"{self.name}: Error, height can't be negative\n"
                "Height update rejected"
            )

    def set_age(self, new_age: int) -> None:
        if new_age >= 0:
            self._age = new_age
            print(f"Age updated: {self._age} days")
        else:
            print(
                f"{self.name}: Error, age can't be negative\n"
                "Age update rejected"
            )

    def show(self) -> None:
        print(
            f"Current state: {self.name}: "
            f"{round(self._height, 2)}cm, {self._age} days old"
        )


def ft_garden_security() -> None:
    print("=== Garden Security System ===")

    rose = Plant("Rose", 15.0, 10)
    print("\n")

    rose.set_height(10)
    rose.set_age(10)
    print("\n")

    rose.set_height(-10)
    rose.set_age(-1)
    print("\n")

    rose.show()


if __name__ == "__main__":
    ft_garden_security()
