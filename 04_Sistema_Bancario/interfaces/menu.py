from math import isfinite


def escolher_conta(cliente):
    while True:
        print("\n1 - Conta Corrente")
        print("2 - Conta Poupança")
        print("0 - Voltar")

        opcao = input("Escolha uma conta: ")

        if opcao == "1":
            return cliente.contas[0]

        elif opcao == "2":
            return cliente.contas[1]

        elif opcao == "0":
            return None

        else:
            print("Opção inválida!")


def ler_valor():
    while True:
        try:
            valor = float(input("Digite o valor: R$ ").replace(",", "."))

            if not isfinite(valor):
                print("Valor inválido!")
            elif valor != round(valor, 2):
                print("Digite até duas casas decimais!")
            else:
                return valor

        except ValueError:
            print("Digite um número válido!")


def menu_transferencia(cliente):
    corrente = cliente.contas[0]
    poupanca = cliente.contas[1]

    while True:
        print("\n========== TRANSFERÊNCIA ==========")
        print("1 - Conta Corrente -> Conta Poupança")
        print("2 - Conta Poupança -> Conta Corrente")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            valor = ler_valor()
            corrente.transferir(poupanca, valor)

        elif opcao == "2":
            valor = ler_valor()
            poupanca.transferir(corrente, valor)

        elif opcao == "0":
            break

        else:
            print("Opção inválida!")


def menu_principal(cliente):
    while True:
        print("\n========== SISTEMA BANCÁRIO ==========")
        print(f"Cliente: {cliente.nome}")
        print("1 - Depositar")
        print("2 - Sacar")
        print("3 - Transferir")
        print("4 - Consultar transações")
        print("5 - Consultar saldo")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "0":
            print("Encerrando sistema bancário!")
            break

        elif opcao == "3":
            menu_transferencia(cliente)

        elif opcao in ["1", "2", "4", "5"]:
            conta = escolher_conta(cliente)

            if conta is None:
                continue

            if opcao == "1":
                valor = ler_valor()
                conta.depositar(valor)

            elif opcao == "2":
                valor = ler_valor()
                conta.sacar(valor)

            elif opcao == "4":
                conta.listar_transacoes()

            elif opcao == "5":
                print(f"Saldo atual: R$ {conta.consultar_saldo():.2f}")

        else:
            print("Opção inválida!")