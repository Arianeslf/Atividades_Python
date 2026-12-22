from datetime import datetime
from enums.tipo_transacao import TipoTransacao

class Transacao:
    def __init__(self, tipo: TipoTransacao, valor: float, descricao: str = ""):
        self.tipo = tipo
        self.valor = valor
        self.descricao = descricao
        self.data = datetime.now()
        