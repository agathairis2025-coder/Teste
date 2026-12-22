# - Aprovado, reprovado ou em recuperação

# Receba a média de um aluno e diga se ele foi aprovado (média >= 7).

# Em recuperação (5 >=) ou

# Reprovado (média < 5).

#1. Receber a nota do aluno
nota = float(input("Nota do aluno: " ))

print(nota)

#2. Fazer a operação e já mostrar o resultado para o aluno.

if nota >= 7:
    print("Aprovado")

elif nota >= 5:
    print("Em Recuperação")

else:
    print("Reprovado")