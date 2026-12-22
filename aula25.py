# Dado um endereço IP válido (IPv4), retorne uma versão ajustada desse endereço IP.
# Um endereço IP ajustado substitui cada ponto "." por "[.]".

# 1. Receber a string com nosso endereço IP

endereco_ip = input()

# 2. Fazer a operação para substituir os pontos por parenteses e ponto

novo_endereco_ip = ""

for i in endereco_ip:
    if i == ".":
        novo_endereco_ip += "[.]"
    else:
        novo_endereco_ip += i

print(novo_endereco_ip)