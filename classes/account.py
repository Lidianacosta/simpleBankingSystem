"""Este modulo contém as contas que é possível ser criada"""

from __future__ import annotations

from typing import TYPE_CHECKING

from classes.history import History
from utils.utils import str_method

if TYPE_CHECKING:
    from classes.client import Client


class Account:
    """Classe Conta"""

    accounts: list[Account] = []

    def __init__(self, client: Client, number: int) -> None:
        self._balance: float = 0.0
        self._agency: str = "Bank System"
        self._number: int = number
        self._client: Client = client
        self.history: History = History()

    @property
    def balance(self) -> float:
        """
        Propriedade para recuperar o valor do saldo da conta.

        Returns:
            float: Saldo da conta
        """
        return self._balance

    @property
    def client(self) -> Client:
        return self._client

    @balance.setter
    def balance(self, value) -> None:
        """
        Propriedade para atualizar o valor do saldo da conta.

        Args:
            value (float): Novo saldo da conta.
        """
        self._balance = value

    @property
    def number(self) -> int:
        """
        Propriedade para recuperar o número da conta.

        Returns:
            int: número da conta.
        """
        return self._number

    @number.setter
    def number(self, value) -> None:
        """
        Propriedade para atualiza o número da conta.

        Args:
            value (int): número da conta.
        """
        self._number = value

    @property
    def agency(self) -> str:
        """
        Propriedade para recuperar a agência da conta.

        Returns:
            str: agência da conta.
        """
        return self._agency

    @agency.setter
    def agency(self, value) -> None:
        """
        Propriedade para atualizar a agência da conta.

        Args:
            value str: agência da conta.
        """
        self._agency = value

    @classmethod
    def new_account(cls, client: Client, number: int) -> Account:
        """Cria uma nova conta e adiciona-a na lista de contas.

        Args:
            client (Client): cliente a quem a conta pertence.
            number (int): número da conta a ser criada.

        Returns:
            Account: conta criada.
        """
        account = cls(client, number)
        cls.accounts.append(account)
        return account

    def withdrawal(self, value: float) -> bool:
        """
        Realiza o saque do valor se possível.

        Args:
            value (float): Valor a ser sacado.

        Returns:
            bool: True se o saque for realizado com sucesso, False se o valor
                for menor ou igual a zero ou não tiver saldo suficiente na
                conta.
        """
        if value <= 0:
            print("O valor tem que ser maior que 0.")

        elif self.balance >= value:
            self.balance -= value
            print(
                f"Saque realizado com sucesso. Saldo na conta: {self.balance}"
            )
            return True
        else:
            print("Saldo insuficiente para realizar o saque.")

        return False

    def deposit(self, value: float) -> bool:
        """
        Realiza o deposito do valor se possível.

        Args:
            value (float): valor a ser depositado.

        Returns:
            bool: True se o deposito for realizado com sucesso, False se o
                valor for menor ou igual a zero.
        """
        if value <= 0:
            print("O valor tem que ser maior que 0.")
            return False

        self.balance += value
        print(
            f"Deposito realizado com sucesso. Saldo na conta: {self.balance}"
        )
        return True

    def __str__(self) -> str:
        return str_method(self)


class CheckingAccount(Account):
    """Classe para account de uma pessoa física"""

    def __init__(self, client: Client, number: int) -> None:
        self._limit: float = 1000.00
        self._withdrawal_limit: int = 50
        super().__init__(client, number)
