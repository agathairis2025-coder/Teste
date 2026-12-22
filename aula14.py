def anos_ate_passar(preco_hoje, valor_alvo):
    anos = 0

    while preco_hoje <= valor_alvo:
        valor_alvo = preco_hoje * 1.1
        anos = anos + 1
    # Escreva sua lógica aqui e devolva o número de anos com return
    return -1


# Teste a sua função com outros valores:
print(anos_ate_passar(100, 150))