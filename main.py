import textwrap
from enum import Enum

from classes import (
    Account,
    CheckingAccount,
    Client,
    Deposit,
    Individual,
    Withdrawal,
)


class Option(Enum):
    """Enumeração de inteiros para escolha de funcionalidades do sistema"""

    DEPOSIT = 1
    WITHDRAWAL = 2
    STATEMENT = 3
    NEW_ACCOUNT = 4
    LIST_ACCOUNTS = 5
    NEW_USER = 6
    LOGOUT = 7


def menu():
    """Menu para escolha da opção"""
    menu_options = f"""\n
    ================ MENU ================
    [{Option.DEPOSIT.value}]\tDepositar
    [{Option.WITHDRAWAL.value}]\tSacar
    [{Option.STATEMENT.value}]\tExtrato
    [{Option.NEW_ACCOUNT.value}]\tNova account
    [{Option.LIST_ACCOUNTS.value}]\tListar contas
    [{Option.NEW_USER.value}]\tNovo usuário
    [{Option.LOGOUT.value}]\tSair
    => """
    return input(textwrap.dedent(menu_options))


def filter_client(cpf) -> Client | None:
    """Filtrar o cliente pelo cpf"""
    filters_client = [client for client in Client.clients if client.cpf == cpf]
    return filters_client[0] if filters_client else None


def retrieve_client_account(client: Client):
    """
    Recupera a account do cliente, selecionada a partir da account e agência

    Args:
        client (Client): cliente que terá a conta recuperada.
    """
    if not client.accounts:
        print("\n### Cliente não possui account! ###")
        return

    list_accounts()

    account_number = int(input("informe a número da conta. ex: 1111: "))

    for account in client.accounts:
        if account.number == account_number:
            return account


def deposit() -> None:
    """
    realiza o deposito em uma conta

    Args:
        clients : lista contendo os clientes do sistema.
    """
    cpf = input("Informe o CPF do cliente: ")
    client = filter_client(cpf)

    if not client:
        print("\n### Cliente não encontrado! ###")
        return

    value = float(input("Informe o valor do depósito: "))
    transaction = Deposit(value)

    account = retrieve_client_account(client)
    if not account:
        print("Conta não encontrada")
        return

    account.deposit(transaction.balance)
    client.make_transaction(account, transaction)


def withdrawal():
    """Realiza o saque de uma conta"""
    cpf = input("Informe o CPF do cliente: ")
    client = filter_client(cpf)

    if not client:
        print("\n### Cliente não encontrado! ###")
        return

    valor = float(input("Informe o valor do saque: "))
    transaction = Withdrawal(valor)

    account = retrieve_client_account(client)
    if not account:
        return

    account.withdrawal(transaction.balance)
    client.make_transaction(account, transaction)


def view_statement():
    """Visualiza o estrado de uma conta"""
    cpf = input("Informe o CPF do cliente: ")
    client = filter_client(cpf)

    if not client:
        print("\n### Cliente não encontrado! ###")
        return

    account = retrieve_client_account(client)
    if not account:
        return

    print("\n================ EXTRATO ================")
    transactions = account.history.transactions

    statement = ""
    if not transactions:
        statement = "Não foram realizadas movimentações."
    else:
        for transaction in transactions:
            statement += (
                f"\n{transaction['tipo']}:\n\tR$ {transaction['valor']:.2f}"
            )

    print(statement)
    print(f"\nSaldo:\n\tR$ {account.balance:.2f}")
    print("==========================================")


def create_client():
    """
    Cria um cliente pedindo o cpf.
    """
    cpf = input("Informe o CPF (somente número): ")
    cliente = filter_client(cpf)

    if cliente:
        print("\n### Já existe cliente com esse CPF! ###")
        return

    name = input("Informe o nome completo: ")
    date_of_birth = input("Informe a data de nascimento (dd-mm-aaaa): ")
    address = input(
        "Informe o endereço (logradouro, nro - bairro - cidade/sigla estado): "
    )

    cliente = Individual(
        name=name, date_of_birth=date_of_birth, cpf=cpf, address=address
    )

    Client.clients.append(cliente)

    print("\n=== Cliente criado com sucesso! ===")


def create_account(number: int) -> None:
    """
    Cria uma conta para um usuário que é identificado pelo CPF.

    Args:
        number (int): Numero da conta a ser criada.
    """
    cpf = input("Informe o CPF do cliente: ")
    client = filter_client(cpf)

    if not client:
        print(
            "\n### Cliente não encontrado, fluxo de criação de account "
            "encerrado! ###"
        )
        return

    account = CheckingAccount.new_account(client=client, number=number)
    client.accounts.append(account)

    print("\n=== Conta criada com sucesso! ===")


def list_accounts():
    """Lista todas as contas criadas"""
    for account in Account.accounts:
        print("=" * 100)
        print(textwrap.dedent(str(account)))


def main():
    """função que inicia a aplicação."""
    while True:
        option = int(menu())

        if option == Option.DEPOSIT.value:
            deposit()

        elif option == Option.WITHDRAWAL.value:
            withdrawal()

        elif option == Option.STATEMENT.value:
            view_statement()

        elif option == Option.NEW_USER.value:
            create_client()

        elif option == Option.NEW_ACCOUNT.value:
            account_number = len(Account.accounts) + 1
            create_account(account_number)

        elif option == Option.LIST_ACCOUNTS.value:
            list_accounts()

        elif option == Option.LOGOUT.value:
            break

        else:
            print(
                "\n### Operação inválida, por favor selecione novamente a "
                "operação desejada. ###"
            )


if __name__ == "__main__":
    main()
