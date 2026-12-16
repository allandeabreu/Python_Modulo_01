class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        self._height: float = 0.0
        self._age: int = 0
        if height >= 0:
            self._height = height
        else:
            print(f"{self.name}: Error, height can't be negative")
        if age >= 0:
            self._age = age
        else:
            print(f"{self.name}: Error, age can't be negative")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, new_height: float) -> None:
        if new_height >= 0:
            self._height = new_height + 0.0
            print(f"Height updated: {new_height}cm")
        else:
            print(f"{self.name}: Error, height can't be negative\n"
                  "Height update rejected")

    def set_age(self, new_age: int) -> None:
        if new_age >= 0:
            self._age = new_age
            print(f"Age updated: {new_age} days")
        else:
            print(f"{self.name}: Error, age can't be negative\n"
                  "Age update rejected")

    def show(self) -> None:
        print(f"{self.name}: {round(self._height, 2)}cm, "
              f"{self._age} days old")


def ft_garden_security() -> None:
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    print("Plant created: ", end="")
    rose.show()
    print()
    rose.set_height(25)
    rose.set_age(30)
    print()
    rose.set_height(-10)
    rose.set_age(-1)
    print()
    print("Current state: ", end="")
    rose.show()


if __name__ == "__main__":
    ft_garden_security()
