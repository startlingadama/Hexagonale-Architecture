from abc import ABC, abstractmethod
from typing import List
from app.domain.entities.financial import Transaction, Account

class TransactionRepositoryPort(ABC):
    @abstractmethod
    async def save(self, transaction: Transaction) -> Transaction:
        pass

    @abstractmethod
    async def get_by_account_id(self, account_id: str) -> List[Transaction]:
        pass

class AIAssistantPort(ABC):
    @abstractmethod
    async def generate_financial_insights(self, account: Account) -> str:
        pass
