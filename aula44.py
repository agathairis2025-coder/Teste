def ler_numero(mensagem):
    while True:
        try:
            return float(input(mensagem).replace(",","."))
        except ValueError:
            print("Entrada inválida. Digite um número.")

def main():
    numero1 = ler_numero("Digite o primeiro número: ")
    numero2 = ler_numero("Digite o segundo número: ")

    nomes_opcoes = [
        "Soma",
        "Subtração",
        "Multiplicação",
        "Divisão",
        "Digitar números novos"
    ]

    menu = [
        f"{i} - {nome}"
        for i, nome in enumerate(nomes_opcoes, start = 1)
    ]

    soma = lambda a, b: a + b
    subtracao = lambda a, b: a - b 
    multiplicacao = lambda a, b: a * b
    divisao = lambda a, b: a / b

    funcoes = {
        1: soma,
        2: subtracao,
        3: multiplicacao,
        4: divisao
    }

    while True:
        print("\n Operações disponíveis: ")
        for linha in menu:
            print(linha)

        # Pede uma opção válida de 1 a 5
        while True:
            try:
                escolha = int(input("Escolha uma opção (1-5): "))
                if 1 <= escolha <= len(nomes_opcoes):
                    break
                print("Opção inválida. Escolha de 1 a 5.")

            except ValueError:
                print("Digite o número da opção.")

        # Opção 5: recebe números novos e volta ao menu

        if escolha == 5:
            numero1 = ler_numero("Digite o primeiro número: ")
            numero2 = ler_numero("Digite o segundo número: ")
            continue

        # Na divisão, pede outro divisor se o segundo número for zero

        if escolha == 4 and numero2 == 0:
            print("Divisão por zero não é permitida.")
            while numero2 == 0:
                numero2 = ler_numero("Digite um divisor diferente de zero: ")

        resultado = funcoes[escolha](numero1, numero2)
        print(f"Resultado: {resultado}")

        while True:
            continuar = input(
                "Deseja realizar outra operção? (s/n): "
            ).strip().lower()

            if continuar in ("s", "sim"):
                break

            elif continuar in ("n", "não", "nao"):
                print("Programa encerrado.")
                return

            else:
                print("Responda com 's' ou 'n'.")


main()