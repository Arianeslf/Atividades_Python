def historico():

    pontuacoes = []

    for i in range(1, 6):

        while True:
            pontuacao = input(f"Digite a pontuação da partida {i}: ").strip()

            if pontuacao == "":
                print("A pontuação não pode estar vazia!")

            else:
                try:
                    pontuacao = int(pontuacao)

                    if pontuacao < 0:
                        print("A pontuação não pode ser negativa!")
                    else:
                        pontuacoes.append(pontuacao)
                        break

                except ValueError:
                    print("Digite um número inteiro válido!")


    print("=" * 40)
    print("HISTÓRICO DE PONTUAÇÕES".center(40))
    print("=" * 40)

    print(f"Todas as pontuações: {pontuacoes}")
    print(f"Três primeiras partidas: {pontuacoes[:3]}")
    print(f"Duas últimas partidas: {pontuacoes[-2:]}")
    print(f"Ordem inversa: {pontuacoes[::-1]}")

    print("=" * 40)
    print("RESULTADOS".center(40))
    print("=" * 40)

    print(f"Maior pontuação: {max(pontuacoes)}")
    print(f"Menor pontuação: {min(pontuacoes)}")


historico()