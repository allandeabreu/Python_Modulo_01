class Plant:
    name: str
    height: int
    age: int

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")

def ft_plant_growth() -> None:

    rose = Plant()
    rose.name = "Rose"
    rose.age = 30
    rose.height = 25
    height_i = rose.height
    rose.show()



print()

if __name__== "__main__":
    ft_plant_growth()