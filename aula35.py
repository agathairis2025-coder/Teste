class MoldePokemon:
    def __init__(self, nome, altura, peso, hp, ataque, tipo):
        self.nome = nome
        self.altura = altura
        self.peso = peso
        self.hp = hp
        self.ataque = ataque
        self.tipo = tipo

    def mostrar_nome_pokemon(self):
        print(f"O nome do meu pokemon é: {self.nome}")

    def mostrar_altura_pokemon(self):
        print(f"A altura do meu Pokemon é: {self.altura}")

    def mostrar_peso_pokemon(self):
        print(f"Mostrar o peso do meu Pokemon: {self.peso}")


pikachu = MoldePokemon("Pikachu", 50, 26, 400, "Choque do Trovão", "Eletrico")
charizard = MoldePokemon("Charizard", 60, 30, 660, "Pula de Fogo", "Fogo")
miau = MoldePokemon("Miau", 90, 30, 8000, "Miado Supremo", "Forest")

pikachu.mostrar_nome_pokemon()
pikachu.mostrar_altura_pokemon()
pikachu.mostrar_peso_pokemon()