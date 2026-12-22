from models.conta import Conta
from enums.tipo_transacao import TipoTransacao


class ContaCorrente(Conta):

    def sacar(self, valor: float):
        taxa = round(valor * 0.10, 2)
        total = round(valor + taxa, 2)

        if valor <= 0:
            print("Saque Invalido!")

        elif total > self._saldo:
            print("Saldo insuficiente")

        else:
            self._saldo -= total
            self.registrar_transacao(
                TipoTransacao.SAQUE,
                valor,
                f"Taxa de R$ {taxa:.2f}"
            )
            print(f"Saque de R$ {valor:.2f} realizado com sucesso!")
            print(f"Taxa cobrada: R$ {taxa:.2f}")
