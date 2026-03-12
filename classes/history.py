from __future__ import annotations

from typing import TYPE_CHECKING

from utils.utils import str_method

if TYPE_CHECKING:
    from classes.transaction import Transaction


class History:
    """Classe para armazenar o histórico de transações."""

    def __init__(self) -> None:
        self._transactions: list[Transaction] = []

    @property
    def transactions(self) -> list[Transaction]:
        """Propriedade para retornar as transações ocorridas."""
        return self._transactions

    def add_transaction(self, transaction: Transaction):
        """Adiciona transações a lista de transações."""
        self._transactions.append(transaction)

    def __str__(self) -> str:
        return str_method(self)
