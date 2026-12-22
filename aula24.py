#Receba um número e determine se ele é um palídromo (lê-se igual de frente para trás).

#Receber numero

n = int(input())

#Inverter numero

ni = str(n)
#Criar Regra com if
#Mostrar na tela

if ni == ni[::-1]:
    print("É Palídromo")
else:
    print("Não é Palídromo")
