from models.cliente import Cliente
from models.conta_corrente import ContaCorrente
from models.conta_poupanca import ContaPoupanca


class BancoService:

    def __init__(self):
        self.clientes = []
        self.proximo_numero = 1001

    def buscar_cliente(self, cpf: str):
        for cliente in self.clientes:
            if cliente.cpf == cpf:
                return cliente

        return None

    def cadastrar_cliente(self, nome: str, cpf: str, email: str):
        if self.buscar_cliente(cpf) is not None:
            print("CPF já cadastrado!")
            return None

        cliente = Cliente(nome, cpf, email)

        corrente = ContaCorrente(self.proximo_numero, cliente)
        self.proximo_numero += 1

        poupanca = ContaPoupanca(self.proximo_numero, cliente)
        self.proximo_numero += 1

        cliente.contas.append(corrente)
        cliente.contas.append(poupanca)

        self.clientes.append(cliente)

        return cliente