# Dado um array de inteiros array, um inteiro sortudo e um inteiro que tem uma frequência no array igual ao seu valor 

array = [1,2,3,3,4,5,6,7,1,2]

#1. Criar um dicionarii para adiconar todos os valores, descobrindo, assim, as chaves e valores
# A chave é o próprio número e o valor é a frequência ( ou seja, a quantidade de vezes que esse número apareceu no array)

meu_dicionario = {}

for i in array:
    if i not in meu_dicionario:
        meu_dicionario[i] = 1
    else:
        meu_dicionario[i] +=1

print(meu_dicionario)

#2. Fazer um loop dentro do meu dicionario e descobrir que é a chave que é igual ao valor

for chave, valor in meu_dicionario.items():
    if chave == valor:
        print(chave)