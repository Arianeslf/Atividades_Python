def rpg():

    inventario = {}

    for i in range(3):

        item = input("Digite o nome do item: ").strip().title()

        while item == "":
            print("O nome do item não pode estar vazio!")
            item = input("Digite o nome do item: ").strip().title()

        while True:
            try:
                quantidade = int(input("Digite a quantidade: "))

                if quantidade <= 0:
                    print("A quantidade deve ser maior que zero!")
                else:
                    break

            except ValueError:
                print("Digite um número inteiro válido!")

        if item in inventario:
            inventario[item] += quantidade
            print(f"Quantidade de {item} atualizada!")
        else:
            inventario[item] = quantidade
            print(f"{item} adicionado ao inventário!")

        print("-" * 40)


    print("=" * 40)
    print("INVENTÁRIO".center(40))
    print("=" * 40)

    for chave, valor in inventario.items():
        print(f"{chave}: {valor}")


    print("=" * 40)
    print("CONSULTA".center(40))
    print("=" * 40)

    while True:
        escolha = input("Qual item deseja consultar? (Digite Sair para encerrar): ").strip().title()

        match escolha:
            case "Sair":
                print("Encerrando inventário!")
                break

            case _ if escolha in inventario:
                print(f"Você escolheu {escolha}")
                print(f"Quantidade disponível: {inventario[escolha]}")

            case _:
                print("Esse item não existe no inventário!")


rpg()