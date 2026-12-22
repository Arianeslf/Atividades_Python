from enum import Enum


class TipoTransacao(Enum):
    DEPOSITO = "Depósito"
    SAQUE = "Saque"
    TRANSFERENCIA = "Transferência"