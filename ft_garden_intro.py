class Plant:#define a classe, o modelo das plantas
    def __init__(self, name:str, height:int, age:int ) -> None: #e iniciamos cada objeto criado. 
        self.name: str = name#self: representa a propria planta que está sendo inicializada
        self.height: int = height
        self.age: int = age


def ft_garden_intro() -> None:
        plant: Plant = Plant("Rose", 25, 30)#cria uma plant e passa para o _init_ os parametros que ele vai utilizar
        print("==Welcome to My Garden==\n"#para que eu consiga usar no print, tive de usar a sintaxe correta
        f"Plant:{plant.name}\n"
        f"Height:{plant.height} cm\n"
        f"Age:{plant.age} days\n"
        "==End of Program==")

# def main() -> None:
#     ft_garden_intro()
    
if __name__ == "__main__":#esse if final chama a função somente quando o arquivo é executado diretamente
    ft_garden_intro()