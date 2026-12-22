from models.conta import Conta
from enums.tipo_transacao import TipoTransacao


class ContaPoupanca(Conta):

    def sacar(self, valor: float):
        if valor <= 0:
            print("Saque inválido!")

        elif valor > self._saldo:
            print("Saldo insuficiente!")

        else:
            self._saldo -= valor

            self.registrar_transacao(TipoTransacao.SAQUE, valor)

            print(f"Saque de R$ {valor:.2f} realizado com sucesso!")

    def pode_receber_transferencia(self, valor: float) -> bool:
        return valor <= 500