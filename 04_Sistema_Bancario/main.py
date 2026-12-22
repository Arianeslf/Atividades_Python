from services.banco_service import BancoService
from interfaces.menu import menu_principal


def main():
    banco = BancoService()

    cliente = banco.cadastrar_cliente(
        "Mariana",
        "12345678901",
        "mariana@exemplo.com"
    )

    if cliente is not None:
        menu_principal(cliente)


if __name__ == "__main__":
    main()