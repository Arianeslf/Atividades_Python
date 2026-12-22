class Cliente:
    def __init__(self, nome: str, cpf: str, email: str) -> None:
        self.nome = nome
        self.cpf = cpf
        self.email = email
        self.contas = []

    def listar_contas(self):
        if not self.contas:
            print("Nenhuma conta cadastrada.")
        else:
            for conta in self.contas:
                print(f"Número da conta: {conta.numero}")

