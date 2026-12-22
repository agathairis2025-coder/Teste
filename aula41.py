def meu_decorator(func):
    def wrapper():
        print('Antes da execução da minha deespedida')
        func()
        print('Depois da execução da minha despedida')

    return wrapper

@meu_decorator
def despedida(): 
    print('Tchau')

@meu_decorator
def cheguei():
    print('Oiee')

despedida()
cheguei()