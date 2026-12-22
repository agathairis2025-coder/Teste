# - Soma de 1 a N: Receba um número N e exiba a soma de todos os números de até N.

# Receba um número n
n_qualquer = int(input())

# Entender a lógica da soma

soma = 0

for i in range(1, n_qualquer + 1):
    soma += i

print(soma)
# Exibe a soma de todos os numeros de 1 à n

