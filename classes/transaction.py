from __future__ import annotations

import json
from abc import ABC
from datetime import datetime
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from classes.account import Account


class Transaction(ABC):
    """Classe que representa transações realizadas"""

    def __init__(self, value: float) -> None:
        self._data: dict[str, Any] = {}
        self._balance: float = value
        super().__init__()

    def register_account(self, account: Account):
        """
        Guarda um resumo estruturado da conta.
        """
        account_data: dict[str, Any] = {
            "agencia": account.agency,
            "numero": account.number,
            "saldo": account.balance,
        }

        client = getattr(account, "client", None)
        if client is not None:
            client_data: dict[str, Any] = {}
            if hasattr(client, "cpf"):
                client_data["cpf"] = client.cpf
            if hasattr(client, "name"):
                client_data["nome"] = client.name
            if client_data:
                account_data["cliente"] = client_data

        self["account"] = account_data
        self["tipo"] = self.__class__.__name__
        self["valor"] = self.balance
        self["data"] = datetime.today()

    @property
    def balance(self) -> float:
        """Propriedade que retorna o saldo"""
        return self._balance

    def __getitem__(self, chave):
        return self._data[chave]

    def __setitem__(self, chave, valor):
        self._data[chave] = valor

    def __delitem__(self, chave):
        del self._data[chave]

    def __iter__(self):
        return iter(self._data)

    def __len__(self):
        return len(self._data)

    def __repr__(self):
        """Usa a mesma representação do __str__."""
        return self.__str__()

    def __str__(self) -> str:
        return json.dumps(
            self._data,
            indent=4,
            ensure_ascii=False,
            default=str,
        )


class Deposit(Transaction):
    """Classe de Deposito"""


class Withdrawal(Transaction):
    """Classe de Saque"""
