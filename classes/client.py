"""Modulo que guarda as classes clientes"""

from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING

from utils.utils import str_method

if TYPE_CHECKING:
    from classes.account import Account
    from classes.transaction import Transaction


class Client:
    """Classe cliente"""

    clients: list[Client] = []

    def __init__(self, address: str) -> None:
        self._address: str = address
        self.accounts: list[Account] = []
        self.transactions: list[Transaction] = []

    def make_transaction(self, account: Account, transaction: Transaction):
        """
        Adiciona a transação às listas de transações do cliente e da conta
        e registra os dados da conta dentro da transação.
        """
        self.transactions.append(transaction)
        account.history.add_transaction(transaction)
        transaction.register_account(account)

    def add_account(self, account: Account):
        self.accounts.append(account)

    def __str__(self) -> str:
        return str_method(self)


class Individual(Client):
    def __init__(self, cpf, name, date_of_birth, address) -> None:
        self._cpf: str = cpf
        self._name: str = name
        self._date_of_birth: date = date_of_birth
        super().__init__(address=address)

    @property
    def cpf(self) -> str:
        return self._cpf

    @property
    def name(self) -> str:
        return self._name

    @property
    def date_of_birth(self) -> date:
        return self._date_of_birth
