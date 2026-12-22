from abc import ABC, abstractmethod
from models.cliente import Cliente
from models.transacao import Transacao
from enums.tipo_transacao import TipoTransacao

class Conta(ABC):
    def __init__(self, numero: int, titular: Cliente) -> None:
        self.titular = titular
        self.numero = numero 
        self._saldo = 0.0
        self.transacoes = []

    def consultar_saldo(self) -> float:
        return self._saldo
    
    @abstractmethod
    def sacar(self, valor: float):
        pass

    def depositar(self, valor: float):
        if valor <= 0:
            print("O deposito tem que ser maior que zero!")

        else:
            self._saldo += valor
            self.registrar_transacao(TipoTransacao.DEPOSITO, valor)
            print(f"Depósito de R$ {valor:.2f} realizado com sucesso!")

    def registrar_transacao(self, tipo: TipoTransacao, valor: float, descricao: str = ""):
        transacao = Transacao(tipo, valor, descricao)
        self.transacoes.append(transacao)

    def listar_transacoes(self):
        if not self.transacoes:
            print("Nenhuma transação registrada.")

        else:
            print(f"Número da conta: {self.numero}")

            for transacao in self.transacoes:
                print("=" * 40)
                print(f"Data: {transacao.data.strftime('%d/%m/%Y %H:%M:%S')}")
                print(f"Tipo: {transacao.tipo.value}")
                print(f"Valor: R$ {transacao.valor:.2f}")
                print(f"Descrição: {transacao.descricao}")

    def pode_receber_transferencia(self, valor: float) -> bool:
        return True

    def transferir(self, destino: "Conta", valor: float):
        if valor <= 0:
            print("Valor de transferência inválido!")

        elif valor > self._saldo:
            print("Saldo insuficiente!")

        elif self is destino:
            print("Não é possível transferir para a própria conta!")

        elif not destino.pode_receber_transferencia(valor):
            print("A transferência para a poupança não pode ultrapassar R$ 500.00!")

        else:
            self._saldo -= valor
            destino._saldo += valor

            self.registrar_transacao(
                TipoTransacao.TRANSFERENCIA,
                valor,
                f"Transferência enviada para a conta {destino.numero}"
            )

            destino.registrar_transacao(
                TipoTransacao.TRANSFERENCIA,
                valor,
                f"Transferência recebida da conta {self.numero}"
            )

            print(f"Transferência de R$ {valor:.2f} realizada com sucesso!")