# Receba uma lista de palavras e ordene-as em ordem alfabética.

#1.Criar array vazio para receber a lista de palavras

meu_array = []

#2. Definir quantidade de palavras

#Serão 5 palavras

#3. Criar a lógica para receber essas palavras e adicionar dentro do array

for i in range(1, 6):
    palavra = input()
    print("Adicionada")
    meu_array.append(palavra)

#4.Ordenar a lista

meu_array.sort()

#5.Printar na Tela

print(meu_array )