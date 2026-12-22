produtos = {}

def exibir_menu():
    print("\n--- MENU DE ESTOQUE ---")
    print("1. Adicionar produto")
    print("2. Listar produtos")
    print("3. Remover produto")
    print("4. Atualizar quantidade")
    print("5. Sair")

def adicionar_produto():
    nome = input("Nome do produto: ").strip()

    if not nome:
        print("O nome do produto não pode ficar vazio.")
        return

    try:
        quantidade = int(input("Quantidade: "))
        preço = float(input("Preço: ").replace(",", "."))
    
    except ValueError:
        print("Quantidade ou preço inválido. Tente novamente.")
        return
    produtos[nome] = {
        "quantidade": quantidade,
        "preço": preço
        }
    
    print(f"Produto '{nome}' adicionado com sucesso.")

def listar_produtos():
    if not produtos:
        print("Não há produtos cadastrados.")
        return

    # Ordena os nomes sem diferenciar letras maiúsculas e minúsculas
    nomes_ordenados = sorted(produtos.keys(), key=lambda nome: nome.lower())

    for nome in nomes_ordenados:
        dados = produtos[nome]
        print(
            f"{nome}: {dados ['quantidade']} unidades - "
            f"R$ {dados['preço']:.2f}"
        )

def remover_produto():
    nome = input("Nome do produto que deseja remover: ").strip()
    if nome in produtos:
        del produtos[nome]
        print(f"Produto '{nome}' removido.")
    else:
        print(f"Erro: o produto '{nome}' não existe.")

def atualizar_quantidade():
    nome = input("Nome do produto que deseja atualizar: ").strip()

    if nome not in produtos:
        print(f"Error: o produto '{nome}' não existe.")
        return

    try:
        nova_quantidade = int(input("Nova Quantidade: "))
    except ValueError:
        print("Quantidade inválida. ")
        return

    produtos[nome]["quantidade"] = nova_quantidade
    print(f"Quantidade de '{nome}' atualizada.")

while True:
    exibir_menu()
    escolha = input("Escolha uma opção: ").strip()

    if escolha == "1":
        adicionar_produto()

    elif escolha == "2":
        listar_produtos()

    elif escolha == "3":
        remover_produto()

    elif escolha == "4":
        atualizar_quantidade()

    elif escolha == "5":
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida. Escolha um número de 1 a 5.")