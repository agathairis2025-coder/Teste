class Animal:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def emitir_som(self):
        print('O animal emitiu um som genérico.')


class Cachorro(Animal):
    def emitir_som(self):
        print('O cachorro latiu!')

class Gato(Animal):
    def emitir_som(self):
        print('O gato miou!')

# Programa principal

cachorro = Cachorro("Rex", 3)
gato = Gato("Miau", 2)

cachorro.emitir_som()
gato.emitir_som()





    
