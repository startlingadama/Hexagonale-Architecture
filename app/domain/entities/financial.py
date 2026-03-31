from dataclasses import dataclass
from datetime import datetime
from typing import List
import uuid

@dataclass
class Transaction:
    amount: float
    type: str  # e.g., 'CREDIT', 'DEBIT'
    date: datetime
    description: str
    id: str = None

    def __post_init__(self):
        if self.id is None:
            self.id = str(uuid.uuid4())
        if self.amount <= 0:
            raise ValueError("Transaction amount must be positive")
        if self.type not in ['CREDIT', 'DEBIT']:
            raise ValueError("Type must be CREDIT or DEBIT")

@dataclass
class Account:
    name: str
    balance: float
    transactions: List[Transaction]
    id: str = None

    def __post_init__(self):
        if self.id is None:
            self.id = str(uuid.uuid4())

    def add_transaction(self, transaction: Transaction):
        self.transactions.append(transaction)
        if transaction.type == 'CREDIT':
            self.balance += transaction.amount
        elif transaction.type == 'DEBIT':
            self.balance -= transaction.amount
